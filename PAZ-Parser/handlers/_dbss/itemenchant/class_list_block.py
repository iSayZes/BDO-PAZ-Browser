"""An itemenchant.dbss block of client 1832 or later, read front to back to its last byte.

Counted lists and texts move everything after them (itemenchant_dbss.md, Block).
`header_bases` gives the positions the header fields count from, since servant
gear stores a few more bytes in the middle of the header. `read_block_strings`
goes on through the Class Skill Block, two skill keys and the mesh key lists or
the arrays that older clients store in their place, to the name and the icon.
`back_parts` reads the texts and lists after the icon.

`itemenchantbackendtest.dbss` stores each block up to the end of the Message Tail
(`front_end`), and `itemenchantbackend.dbss` the rest of it.

The header offsets are those of client 3435. A `BlockShape` (`class_list_shapes.py`)
says what another client stores in another size. The walk must end exactly at the
block's indexed size: that is how the layouts are told apart (`layouts.py`).
"""

from __future__ import annotations

import struct
from typing import NamedTuple

from _common.prefixed_string import read_prefixed_at
from .class_list_shapes import BlockShape


# u32 count, then that many bytes; 0 in all blocks but servant gear. Older clients
# store one byte in its place, after a u32 that the newer ones store before it too.
_UNKNOWN_5D = 0x5D
_COUNTED_5D_SIZE = 4
_SINGLE_5D_SIZE = 1

# The sizes the header offsets below and in `parser.py` count with.
_SLOT_COUNT = 46
_EVENT_PARAM_COUNT = 3
_EVENT_PARAM_SIZE = 8
_CHARACTER_ID_SIZE = 2

# The last header byte: whether the Class Skill Block follows. The client writes 0
# and nothing else without one.
HAS_CLASS_SKILLS = 0xCB
_FLAG_SIZE = 1
# skill_key_1 and skill_key_2, before the two lists.
_SKILL_KEYS_SIZE = 8

# The walk runs once per block of a 194 MB file, so it reads with the struct
# directly instead of the bounds-checked `_common.binary.u32`.
_U32 = struct.Struct("<I").unpack_from
_U64 = struct.Struct("<Q").unpack_from

# What a read past the file raises. A layout that does not fit can also take a u64
# count from the wrong place that is too large for a position.
_PAST_THE_FILE = (struct.error, IndexError, OverflowError)

_COUNT_SIZE = 4
_COUNT64_SIZE = 8
# special_event_type and two more bytes, before the u32 list.
_GAP_SIZE = 4
_VALUE_SIZE = 4
_SHORT_VALUE_SIZE = 2
_ENCHANT_KEY_SIZE = 4
_JEWEL_NEED_ITEM_SIZE = 16
_POPUP_ITEM_SIZE = 12
_WIDE_POPUP_ITEM_SIZE = 16
# After the popup result items, up to the count of the characters.
_POPUP_PART_SIZE = 8


class HeaderBases(NamedTuple):
    """The positions the header fields count from; each part starts after a field whose size varies."""

    # After `extended_slots`.
    slots: int
    # After `sub_types`.
    levels: int
    # After the contents event parameters.
    flags: int
    # After `is_enchantable`.
    guild: int
    # After `character_id`.
    last: int


class BlockStrings(NamedTuple):
    # The enchantstaticstatus.dbss key; 0 when the item has no enhancement data.
    enchant_key: int
    name_kr: str
    # As stored, relative to `ui_texture/icon/`.
    icon: str
    # Where the icon text ends; the fields after the icon count from here.
    icon_end: int


class BackParts(NamedTuple):
    """Where the walk after the Message Tail found the parts with named fields (`back_fields.py`)."""

    # `item_access_level`, after the slot list.
    price: int
    # After the entries of each list: the jewel items, the characters and the u32 list.
    jewel: int
    window: int
    fairy: int
    # After the first list behind the texts.
    restore: int
    # The one ASCII text.
    acquire_action: str


def header_bases(data: bytes, start: int, shape: BlockShape) -> HeaderBases:
    slots = start + shape.slot_count - _SLOT_COUNT
    if shape.has_counted_5d:
        levels = slots + _U32(data, slots + _UNKNOWN_5D)[0]
    else:
        levels = slots + _SINGLE_5D_SIZE - _COUNTED_5D_SIZE
    flags = levels + _EVENT_PARAM_COUNT * (shape.event_param.size - _EVENT_PARAM_SIZE)
    guild = flags + shape.has_byte_after_a5
    return HeaderBases(slots, levels, flags, guild, guild + shape.character_id.size - _CHARACTER_ID_SIZE)


def class_skills_at(data: bytes, start: int, shape: BlockShape) -> int | None:
    """Where the Class Skill Block starts, None in a block without one."""
    flag_at = header_bases(data, start, shape).last + HAS_CLASS_SKILLS
    return flag_at + _FLAG_SIZE if data[flag_at] else None


def _skip_list(data: bytes, pos: int, entry_size: int) -> int:
    """Where the field after the u32-counted list at `pos` starts."""
    return pos + _COUNT_SIZE + entry_size * _U32(data, pos)[0]


def _skip_list64(data: bytes, pos: int, entry_size: int) -> int:
    """Where the field after the u64-counted list at `pos` starts."""
    return pos + _COUNT64_SIZE + entry_size * _U64(data, pos)[0]


def _class_skills_end(data: bytes, class_skills: int, shape: BlockShape) -> int:
    if shape.class_arrays is not None:
        return class_skills + shape.class_arrays.class_skills_size
    pos = _skip_list(data, class_skills + _SKILL_KEYS_SIZE, shape.mesh_entry.size)
    return _skip_list(data, pos, shape.mesh_entry.size)


def read_block_strings(data: bytes, start: int, end: int, shape: BlockShape) -> BlockStrings:
    """Walk the block `[start, end)` from its `has_class_skills` byte to the end of its icon.

    The block must lie inside `data`. Raises ValueError when a count runs the
    walk past the block, since the name and icon would then be read from the
    wrong place.
    """
    try:
        class_skills = class_skills_at(data, start, shape)
        if class_skills is None:
            pos = header_bases(data, start, shape).last + HAS_CLASS_SKILLS + _FLAG_SIZE
        else:
            pos = _class_skills_end(data, class_skills, shape)
        pos = _skip_list(data, pos + _GAP_SIZE, _VALUE_SIZE)
        if shape.has_second_value_list:
            pos = _skip_list64(data, pos, _SHORT_VALUE_SIZE)
    except _PAST_THE_FILE as error:
        raise ValueError(f"block at 0x{start:X}: the lists run past the file") from error
    if pos + _ENCHANT_KEY_SIZE > end:
        raise ValueError(f"block at 0x{start:X}: the lists run past its end")

    enchant_key = _U32(data, pos)[0]
    name_kr, pos = read_prefixed_at(data, pos + _ENCHANT_KEY_SIZE, end, wide=True)
    icon, icon_end = read_prefixed_at(data, pos, end, wide=False)
    return BlockStrings(enchant_key, name_kr, icon, icon_end)


def messages_end(data: bytes, icon_end: int, end: int, shape: BlockShape) -> int:
    """Where the texts that follow the icon end; the Message Tail starts here.

    Raises ValueError when a text runs past `end`, since the fields after
    them would then be read from the wrong place.
    """
    pos = icon_end + shape.icon_tail
    for _ in range(shape.texts.message_count):
        _, pos = read_prefixed_at(data, pos, end, wide=True)
    return pos


def front_end(data: bytes, start: int, end: int, shape: BlockShape) -> int:
    """Where the part of the block at `start` that `itemenchantbackendtest.dbss` stores ends.

    `end` bounds the walk: the block end, or the file end when only the front
    part is stored. Raises ValueError when the walk runs past it.
    """
    strings = read_block_strings(data, start, end, shape)
    front = messages_end(data, strings.icon_end, end, shape) + shape.message_tail
    if front > end:
        raise ValueError(f"block at 0x{start:X}: the Message Tail runs past its end")
    return front


def back_parts(data: bytes, icon_end: int, end: int, shape: BlockShape) -> BackParts:
    """Walk everything after the icon of a block to its last byte.

    Raises ValueError when a list or text runs past `end`, or the walk does not
    end there: the block then has another layout.
    """
    action = ""
    try:
        pos = messages_end(data, icon_end, end, shape) + shape.message_tail
        price = pos + shape.slot_count + shape.slot_gap
        jewel = _skip_list64(data, price + shape.price_part, _JEWEL_NEED_ITEM_SIZE)
        pos = jewel + shape.jewel_part
        if shape.has_wide_popup_items:
            pos = _skip_list64(data, pos, _WIDE_POPUP_ITEM_SIZE)
        else:
            pos = _skip_list(data, pos, _POPUP_ITEM_SIZE)
        pos += _POPUP_PART_SIZE
        window = _skip_list64(data, pos, shape.character_entry)
        fairy = _skip_list(data, window + shape.window_part, _VALUE_SIZE)
        pos = fairy + shape.fairy_part
        for is_wide in shape.texts.late:
            text, pos = read_prefixed_at(data, pos, end, wide=is_wide)
            action = action if is_wide else text
        restore = _skip_list(data, pos, _VALUE_SIZE)
        pos = _skip_list(data, restore + shape.restore_part, _SHORT_VALUE_SIZE) + shape.end_part
    except _PAST_THE_FILE as error:
        raise ValueError(f"block that ends at 0x{end:X}: the lists after the icon run past the file") from error
    if pos != end:
        raise ValueError(f"the walk ends at 0x{pos:X}, and the block at 0x{end:X}")
    return BackParts(price, jewel, window, fairy, restore, action)


def check_block(data: bytes, start: int, end: int, shape: BlockShape) -> None:
    """Walk the block `[start, end)` to its last byte. Raises ValueError when it has another layout."""
    back_parts(data, read_block_strings(data, start, end, shape).icon_end, end, shape)
