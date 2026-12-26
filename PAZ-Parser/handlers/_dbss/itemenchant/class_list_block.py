"""The variable-length parts of an itemenchant.dbss block of client 1790 or later, read front to back.

Two counted parts move everything after them (itemenchant_dbss.md,
Block):

- `unknown_5d`, a u32 count and that many bytes inside the header. Every header
  field after it moves by the count, so `header_shift` returns it; the parser
  adds it to the offsets of those fields.
- The Class Skill Block after `has_class_skills`, the last header byte: two
  skill keys and two lists of mesh key entries, stored only when the byte is set.

Then come 4 bytes, a list of u32, `enchant_key`, the Korean name and the icon
path.

After the icon come 18 bytes, three UTF-16 strings and the Message Tail.
`itemenchantbackendtest.dbss` stores each block up to Message Tail `+0x2B`
(`front_end`), and `itemenchantbackend.dbss` the rest of it.

The offsets are those of client 3537. A `BlockShape` says how far client 3561
moves them: it has one more equipment slot, so `extended_slots` is a byte
longer, and a u32 `character_id`. Client 3381 stores the mesh keys as u16, so
its list entries are 3 bytes.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from typing import NamedTuple

from _common.prefixed_string import read_prefixed_at


# u32 count, then that many bytes; 0 in all blocks but servant gear.
_UNKNOWN_5D = 0x5D

# The last header byte in a block whose `unknown_5d` is empty: whether the
# Class Skill Block follows. The client writes 0 and nothing else without one.
HAS_CLASS_SKILLS = 0xCB
_FLAG_SIZE = 1
# skill_key_1 and skill_key_2, before the two lists.
_SKILL_KEYS_SIZE = 8

# The walk runs once per block of a 194 MB file, so it reads with the struct
# directly instead of the bounds-checked `_common.binary.u32`.
_U32 = struct.Struct("<I").unpack_from

_COUNT_SIZE = 4
# special_event_type and two more bytes, before the u32 list.
_GAP_SIZE = 4
_VALUE_SIZE = 4
_ENCHANT_KEY_SIZE = 4
# Three UTF-16 strings follow at this offset from the end of the icon.
_MESSAGES = 0x12
_MESSAGE_COUNT = 3
# The Message Tail bytes `itemenchantbackendtest.dbss` keeps, up to
# `life_restrict_type`; `itemenchantbackend.dbss` holds the rest.
_FRONT_MESSAGE_TAIL = 0x2B


@dataclass(frozen=True)
class BlockShape:
    """What a block layout stores in another size than client 3537."""

    # Bytes of `extended_slots`, one per slot. The same number is the "no slot" value.
    slot_count: int
    character_id: struct.Struct
    # The entries of the two lists of the Class Skill Block: a class type (u8) and an
    # item mesh key in the first, a servant kind (u8) and its mesh key in the second.
    mesh_entry: struct.Struct = struct.Struct("<BI")

    @property
    def slot_shift(self) -> int:
        """How far the fields after `extended_slots` sit from their client 3537 offset."""
        return self.slot_count - _SLOT_COUNT

    @property
    def character_shift(self) -> int:
        """How much further the fields after `character_id` sit."""
        return self.character_id.size - _CHARACTER_ID_SIZE


_SLOT_COUNT = 46
_CHARACTER_ID_SIZE = 2
SHAPE_3381 = BlockShape(_SLOT_COUNT, struct.Struct("<H"), mesh_entry=struct.Struct("<BH"))
SHAPE_3387 = BlockShape(_SLOT_COUNT, struct.Struct("<H"))
SHAPE_3561 = BlockShape(47, struct.Struct("<I"))


class BlockStrings(NamedTuple):
    # The enchantstaticstatus.dbss key; 0 when the item has no enhancement data.
    enchant_key: int
    name_kr: str
    # As stored, relative to `ui_texture/icon/`.
    icon: str
    # Where the icon text ends; the fields after the icon count from here.
    icon_end: int


def header_shift(data: bytes, start: int, shape: BlockShape) -> int:
    """How far the header fields from `unknown_5d` up to `character_id` sit from their client 3537 offset."""
    return shape.slot_shift + _U32(data, start + _UNKNOWN_5D + shape.slot_shift)[0]


def _skip_list(data: bytes, pos: int, entry_size: int) -> int:
    """Where the field after the u32-counted list at `pos` starts."""
    return pos + _COUNT_SIZE + entry_size * _U32(data, pos)[0]


def read_block_strings(data: bytes, start: int, end: int, shape: BlockShape) -> BlockStrings:
    """Walk the block `[start, end)` from its `has_class_skills` byte to the end of its icon.

    The block must lie inside `data`. Raises ValueError when a count runs the
    walk past the block, since the name and icon would then be read from the
    wrong place.
    """
    try:
        flag_at = start + HAS_CLASS_SKILLS + header_shift(data, start, shape) + shape.character_shift
        pos = flag_at + _FLAG_SIZE
        if data[flag_at]:
            pos = _skip_list(data, pos + _SKILL_KEYS_SIZE, shape.mesh_entry.size)
            pos = _skip_list(data, pos, shape.mesh_entry.size)
        pos = _skip_list(data, pos + _GAP_SIZE, _VALUE_SIZE)
    except (struct.error, IndexError) as error:
        raise ValueError(f"block at 0x{start:X}: the lists run past the file") from error
    if pos + _ENCHANT_KEY_SIZE > end:
        raise ValueError(f"block at 0x{start:X}: the lists run past its end")

    enchant_key = _U32(data, pos)[0]
    name_kr, pos = read_prefixed_at(data, pos + _ENCHANT_KEY_SIZE, end, wide=True)
    icon, icon_end = read_prefixed_at(data, pos, end, wide=False)
    return BlockStrings(enchant_key, name_kr, icon, icon_end)


def messages_end(data: bytes, icon_end: int, end: int) -> int:
    """Where the three strings that follow the icon end; the Message Tail starts here.

    Raises ValueError when a string runs past `end`, since the fields after
    them would then be read from the wrong place.
    """
    pos = icon_end + _MESSAGES
    for _ in range(_MESSAGE_COUNT):
        _, pos = read_prefixed_at(data, pos, end, wide=True)
    return pos


def front_end(data: bytes, start: int, end: int, shape: BlockShape) -> int:
    """Where the part of the block at `start` that `itemenchantbackendtest.dbss` stores ends.

    `end` bounds the walk: the block end, or the file end when only the front
    part is stored. Raises ValueError when the walk runs past it.
    """
    strings = read_block_strings(data, start, end, shape)
    front = messages_end(data, strings.icon_end, end) + _FRONT_MESSAGE_TAIL
    if front > end:
        raise ValueError(f"block at 0x{start:X}: the Message Tail runs past its end")
    return front
