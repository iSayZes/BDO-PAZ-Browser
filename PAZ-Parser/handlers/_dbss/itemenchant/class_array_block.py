"""An itemenchant.dbss block of a client up to 1826, read front to back to its last byte.

These blocks store the skill and mesh keys as arrays with one entry per class
type; newer ones store them as counted lists (`class_list_block.py`). Five or
six counted lists move everything after them, so each fixed part is read at the
position the walk reached (itemenchant_dbss.md, Block). The offsets are those
of client 1784, and an `ArrayShape` (`class_array_shapes.py`) says what an older
client stores in another size. The walk must end exactly at the block's indexed
size: that is how the layouts are told apart (`layouts.py`).

`read_block` returns the fields the parser needs with the meaning the newer
blocks give them: equip slot `32` becomes their "none" value, and the fields
these clients do not store are None or the value the newer blocks store on such
items. The "none" value of the contents event grows with the client, so it
stays as stored here.
"""

from __future__ import annotations

import struct
from typing import NamedTuple

from _common.record_reader import RecordReader
from .back_fields import BACK_FIELD_NAMES
from .class_array_shapes import ArrayShape
from .life_slots import NO_LIFE_EQUIP_TYPE, NO_LIFE_RESTRICT_TYPE
from .slot_labels import NO_SLOT
from .stored_values import (
    durability_value,
    expiration_value,
    family_inventory_value,
    max_level_value,
    trade_type_value,
)


_U8 = struct.Struct("<B")
_U16 = struct.Struct("<H")
_U32 = struct.Struct("<I")
_U64 = struct.Struct("<Q")
_I16 = struct.Struct("<h")
_I32 = struct.Struct("<i")
_I64 = struct.Struct("<q")

# The header. Everything after `awaken_equip_type` (`+0x51`) sits a byte earlier on
# clients before 1183, which do not store it.
_AWAKEN_EQUIP_TYPE_SIZE = 1
_GRADE = 0x06
_EQUIP_TYPE = 0x07
_EQUIP_SLOT = 0x0E
_WEIGHT = 0x53
_STACKABLE = 0x57
_DO_APPLY_DIRECTLY = 0x58
_EXPIRATION_MINUTES = 0x59
_VESTED_TYPE = 0x5D
_FAMILY_BOUND = 0x5E
_FOR_TRADE = 0x60
_TRADE_TYPE = 0x61
# The end of `trade_type` and the byte after it: the class and servant masks follow.
_MASKS = 0x63
_MASKS_STRUCT = struct.Struct("<QI")
# One flag byte per class type, on the clients that store no masks.
_CLASS_FLAGS = 32
_ALL_CLASSES = 0xFFFF_FFFF_FFFF_FFFF

# After the masks, up to the first list count.
_LIMITS_SIZE = 0x7A
_REQUIRED_LEVEL = 0x00
_MAX_LEVEL = 0x04
_IS_REMOVABLE = 0x0D
_BUY_PRICE = 0x0F
_SELL_PRICE = 0x17
_ITEM_ACCESS_LEVEL = 0x0E
_REPAIR_PRICE = 0x37
_REPAIR_TIME = 0x3F
_ITEM_MARKET = 0x67
_ITEM_MARKET_STRUCT = struct.Struct("<iiqH")
# The two lists of one byte per slot before `awaken_equip_type`, and their size on client 1784.
_SLOT_LIST_COUNT = 2
_SLOT_COUNT = 32

# The 16-byte entries of the first two lists.
_LIST_ENTRY_SIZE = 16

# After the first list, up to the second list count: the contents event and
# the placed character.
_EVENT_PART_SIZE = 0x47
_JEWEL = 0x00
_JEWEL_STRUCT = struct.Struct("<BBi")
_CONTENTS_EVENT_TYPE = 0x0A
_CONTENTS_EVENT_PARAM1 = 0x0C
_CONTENTS_EVENT_PARAM2 = 0x10
# `collect_tool_type` and `collect_time`.
_COLLECT = 0x19
_COLLECT_STRUCT = struct.Struct("<Bq")
_NEED_CONTRIBUTE = 0x29
_IS_CASH = 0x2D
_GUILD_STOCK_LEVEL = 0x32
_DYEABLE = 0x33
_TARGET_TYPE = 0x36
_CHARACTER_ID = 0x38
_REPAIR_ENDURANCE_COUNT = 0x42
# The i32 after `contents_event_param2` and the byte after `is_cash`, which older clients do not store.
_EVENT_PARAM3_SIZE = 4
_IS_ENCHANTABLE_SIZE = 1

# Between the second list and the u64 count of the third, a list of u32.
_GAP_AFTER_SECOND_LIST = 8
_VALUE_SIZE = 4

# After the third list, up to has_class_skills: durability and the Central
# Market category.
_MARKET_PART_SIZE = 0x46
_ENCHANT_DIFFICULTY = 0x10
_PERSONAL_TRADE = 0x22
_EXPIRATION_PERIOD = 0x24
_EXPIRATION_PERIOD_STRUCT = struct.Struct("<Biq")
_MAX_DURABILITY = 0x31
_CONNECT_UI = 0x34
_MARKET_CATEGORY = 0x38
_MARKET_SUB_CATEGORY = 0x39
_MARKET_FILTER_1 = 0x3A
_MARKET_FILTER_2 = 0x3B
_ITEM_PROPERTIES = 0x40
# On clients up to 1109 a flag of its own comes first, and the item's enchant
# record when it is set: this many bytes, a u32-counted list of u32 and the rest.
_ENCHANT_SIZE = 0x15B
_ENCHANT_END_SIZE = 0x1D
# The Class Skill Block follows, stored only when has_class_skills is set: one
# skill key per class type, then the mesh keys per class type and servant kind.
# special_event_type, before the u32 count of the fourth list.
_SPECIAL_EVENT_TYPE_SIZE = 2
_SPECIAL_EVENT_GAP_SIZE = 2

# After the fourth list, a u16 and then the u32 count of the fifth (u32
# entries); after that, the u64 count of the sixth (u16 entries).
_GAP_AFTER_FOURTH_LIST = 2
_SIXTH_ENTRY_SIZE = 2

# After the sixth list, up to the Korean name.
_KEY_PART_SIZE = 0x1B
_ENCHANT_KEY = 0x09
_FAIRY_FEED_KEY = 0x19

# The eight texts, inline or as u32 indexes into the string table of the file.
_TEXT_COUNT = 8
_NAME_KR_AT, _ICON_AT, _SECOND_STRING_AT = 0, 2, 5
_ASCII_TEXTS = (_ICON_AT, _SECOND_STRING_AT)
_TEXT_REFS_STRUCT = struct.Struct(f"<{_TEXT_COUNT}I")

# After the texts: `marketable`, then the u32 count of a list and the Tail part.
_MARKETABLE_SIZE = 1
# After the Tail part, the u32 count of a u16 list, then one u8.
_END_ENTRY_SIZE = 2
_END_SIZE = 1


class ArrayBlock(NamedTuple):
    # The enchantstaticstatus.dbss key; 0 when the item has no enhancement data.
    enchant_key: int
    name_kr: str
    # As stored, relative to `ui_texture/icon/`.
    icon: str
    second_string: str
    # The low 16 bits of each distinct item mesh key a class type wears.
    mesh_keys: frozenset[int]
    # The parser's header and after-icon fields, with the names and meanings of
    # the newer blocks (`parser._header_fields`, `parser._after_icon_fields`).
    header: dict
    after_icon: dict
    # The fields the newer blocks store after their Message Tail (`back_fields.py`).
    back: dict


class _Parts(NamedTuple):
    """Where the walk found each part."""

    start: int
    # What the fields from `item_material` on count from.
    header: int
    masks: int
    limits: int
    event: int
    market: int
    # None in a block without a Class Skill Block.
    class_skills: int | None
    key_part: int
    marketable: int
    tail: int


def _skip_list(reader: RecordReader, count: struct.Struct, entry_size: int) -> None:
    (entries,) = reader.unpack(count)
    reader.skip(entries * entry_size)


def _flags_mask(flags: bytes) -> int:
    """The mask with bit n set where flag byte n is set."""
    return sum(1 << bit for bit, flag in enumerate(flags) if flag)


def _masks(data: bytes, masks: int, shape: ArrayShape) -> tuple[int, int]:
    """`class_mask` and `servant_kinds`, packed from their flag bytes on clients up to 1261."""
    if not shape.servant_flags:
        return _MASKS_STRUCT.unpack_from(data, masks)
    servants = masks + _CLASS_FLAGS
    class_flags = data[masks:servants]
    class_mask = _ALL_CLASSES if all(class_flags) else _flags_mask(class_flags)
    return class_mask, _flags_mask(data[servants:servants + shape.servant_flags])


def array_skill_keys(data: bytes, class_skills: int | None, shape: ArrayShape) -> list[int]:
    """Each distinct skill key once, the first keys before the second ones: a skill sits at every class of the item."""
    if class_skills is None:
        return []
    keys_struct = struct.Struct(f"<{shape.class_count}I")
    keys = keys_struct.unpack_from(data, class_skills)
    if shape.has_second_skill_keys:
        keys += keys_struct.unpack_from(data, class_skills + shape.second_skill_keys_at)
    return list(dict.fromkeys(key for key in keys if key))


def array_mesh_keys(data: bytes, class_skills: int | None, shape: ArrayShape) -> frozenset[int]:
    if class_skills is None:
        return frozenset()
    keys = struct.unpack_from(f"<{shape.class_count}H", data, class_skills + shape.class_mesh_keys_at)
    return frozenset(key for key in keys if key)


def _event_bases(event: int, shape: ArrayShape) -> tuple[int, int]:
    """What the fields after `contents_event_param3` and after `is_enchantable` count from."""
    after_params = event if shape.has_event_param3 else event - _EVENT_PARAM3_SIZE
    return after_params, after_params if shape.has_is_enchantable else after_params - _IS_ENCHANTABLE_SIZE


def _header(data: bytes, parts: _Parts, shape: ArrayShape) -> dict:
    """The header fields, from the positions where the walk found each part."""
    start, header, limits, event, market = parts.start, parts.header, parts.limits, parts.event, parts.market
    after_params, after_a5 = _event_bases(event, shape)
    equip_slot = data[start + _EQUIP_SLOT]
    class_mask, servant_kinds = _masks(data, parts.masks, shape)
    return {
        "grade": data[start + _GRADE],
        "equip_type": data[start + _EQUIP_TYPE],
        "equip_slot": NO_SLOT if equip_slot == shape.slot_count else equip_slot,
        "stackable": bool(data[header + _STACKABLE]),
        "do_apply_directly": bool(data[header + _DO_APPLY_DIRECTLY]),
        "expiration_minutes": expiration_value(_U32.unpack_from(data, header + _EXPIRATION_MINUTES)[0]),
        "vested_type": data[header + _VESTED_TYPE],
        "family_bound": bool(data[header + _FAMILY_BOUND]),
        "for_trade": bool(data[header + _FOR_TRADE]),
        "trade_type": trade_type_value(data[header + _FOR_TRADE], data[header + _TRADE_TYPE]),
        "personal_trade": bool(data[market + _PERSONAL_TRADE]),
        "weight": _I32.unpack_from(data, header + _WEIGHT)[0],
        "buy_price": _I64.unpack_from(data, limits + _BUY_PRICE)[0],
        "sell_price": _I64.unpack_from(data, limits + _SELL_PRICE)[0],
        "repair_price": _I64.unpack_from(data, limits + _REPAIR_PRICE)[0],
        "is_cash": bool(data[after_params + _IS_CASH]),
        "guild_stock_level": data[after_a5 + _GUILD_STOCK_LEVEL],
        "class_mask": class_mask,
        "servant_kinds": servant_kinds,
        "required_level": _U32.unpack_from(data, limits + _REQUIRED_LEVEL)[0],
        "contents_event_type": _U16.unpack_from(data, event + _CONTENTS_EVENT_TYPE)[0],
        "contents_event_param1": _I32.unpack_from(data, event + _CONTENTS_EVENT_PARAM1)[0],
        "contents_event_param2": _I32.unpack_from(data, event + _CONTENTS_EVENT_PARAM2)[0],
        "dyeable": bool(data[after_a5 + _DYEABLE]),
        "character_id": _U16.unpack_from(data, after_a5 + _CHARACTER_ID)[0],
        "max_level": max_level_value(_U32.unpack_from(data, limits + _MAX_LEVEL)[0]),
        "repair_endurance_count": data[after_a5 + _REPAIR_ENDURANCE_COUNT] or None,
        # Clients up to 1211 store 0 on items without durability.
        "max_durability": durability_value(_U16.unpack_from(data, market + _MAX_DURABILITY)[0]) or None,
        "market_category": data[market + _MARKET_CATEGORY],
        "market_sub_category": data[market + _MARKET_SUB_CATEGORY],
        "skill_keys": array_skill_keys(data, parts.class_skills, shape),
    }


def _after_icon(data: bytes, parts: _Parts, shape: ArrayShape) -> dict:
    family_inventory_at = shape.family_inventory_at
    return {
        "marketable": bool(data[parts.marketable]),
        "family_inventory": (
            family_inventory_at is not None
            and family_inventory_value(data[parts.tail + family_inventory_at])
        ),
        # Before the texts here, after the icon in the newer blocks.
        "is_removable": bool(data[parts.limits + _IS_REMOVABLE]),
        # Not stored here (itemenchant_dbss.md, Class Array Field Matches).
        "enhancement_type": None,
        # Nor these: client 1784 has no `item_type` 20 (Life Skill gear) items, the
        # only ones with other values.
        "life_equip_type": NO_LIFE_EQUIP_TYPE,
        "life_restrict_type": NO_LIFE_RESTRICT_TYPE,
    }


def _restore_type(data: bytes, tail: int, shape: ArrayShape) -> int | None:
    """The byte after `family_inventory`. None on clients that store neither."""
    return None if shape.family_inventory_at is None else data[tail + shape.family_inventory_at + 1]


def _back(data: bytes, parts: _Parts, shape: ArrayShape) -> dict:
    """The fields the newer blocks store after their Message Tail, in their order."""
    limits, event, market = parts.limits, parts.event, parts.market
    after_params, after_a5 = _event_bases(event, shape)
    return dict(zip(BACK_FIELD_NAMES, (
        data[limits + _ITEM_ACCESS_LEVEL],
        *_I64.unpack_from(data, limits + _REPAIR_TIME),
        *_ITEM_MARKET_STRUCT.unpack_from(data, limits + _ITEM_MARKET),
        *_JEWEL_STRUCT.unpack_from(data, event + _JEWEL),
        *_COLLECT_STRUCT.unpack_from(data, after_params + _COLLECT),
        *_I16.unpack_from(data, after_params + _NEED_CONTRIBUTE),
        data[after_a5 + _TARGET_TYPE],
        data[market + _ENCHANT_DIFFICULTY],
        *_EXPIRATION_PERIOD_STRUCT.unpack_from(data, market + _EXPIRATION_PERIOD),
        *_I32.unpack_from(data, market + _CONNECT_UI),
        data[market + _MARKET_FILTER_1],
        data[market + _MARKET_FILTER_2],
        data[market + _ITEM_PROPERTIES],
        *_U16.unpack_from(data, parts.key_part + _FAIRY_FEED_KEY),
        _restore_type(data, parts.tail, shape),
    ), strict=True))


def _class_part(reader: RecordReader, shape: ArrayShape) -> int | None:
    """Move past the class parts, and return where the skill keys start, None when there are none."""
    if shape.has_inline_enchant:
        (has_enchant,) = reader.unpack(_U8)
        if has_enchant:
            reader.skip(_ENCHANT_SIZE)
            _skip_list(reader, _U32, _VALUE_SIZE)
            reader.skip(_ENCHANT_END_SIZE)
    (has_class_skills,) = reader.unpack(_U8)
    if not has_class_skills:
        return None
    class_skills = reader.pos
    reader.skip(shape.class_skills_size)
    return class_skills


def _texts(reader: RecordReader, shape: ArrayShape, strings: tuple[str, ...]) -> list[str]:
    """The Korean name, the use condition script, the icon, the Korean description and four more texts.

    The four are the newer blocks' first message (such as a pet script), second
    string, second message (the box prompt) and Exchange Info.
    """
    if shape.has_inline_texts:
        return [reader.text(wide=position not in _ASCII_TEXTS) for position in range(_TEXT_COUNT)]
    refs = reader.unpack(_TEXT_REFS_STRUCT)
    if max(refs) >= len(strings):
        raise ValueError(f"string {max(refs):,} is outside the {len(strings):,} of the string table")
    return [strings[ref] for ref in refs]


def read_block(data: bytes, start: int, end: int, shape: ArrayShape, strings: tuple[str, ...] = ()) -> ArrayBlock:
    """Read the block `[start, end)` to its last byte.

    `strings` is the string table of the file, for a shape without inline
    texts. Raises ValueError when a field runs past `end`, or the walk ends
    before it: the block then has another layout.
    """
    reader = RecordReader(data, start, end, f"block at 0x{start:X}")
    header = start + _SLOT_LIST_COUNT * (shape.slot_count - _SLOT_COUNT)
    if not shape.has_awaken_equip_type:
        header -= _AWAKEN_EQUIP_TYPE_SIZE
    masks = header + _MASKS
    masks_size = _CLASS_FLAGS + shape.servant_flags if shape.servant_flags else _MASKS_STRUCT.size
    limits = masks + masks_size + shape.mask_padding
    reader.skip(limits - start + _LIMITS_SIZE)
    _skip_list(reader, _U64, _LIST_ENTRY_SIZE)
    event = reader.pos
    reader.skip(
        _EVENT_PART_SIZE
        - (0 if shape.has_event_param3 else _EVENT_PARAM3_SIZE)
        - (0 if shape.has_is_enchantable else _IS_ENCHANTABLE_SIZE)
    )
    _skip_list(reader, _U64, _LIST_ENTRY_SIZE)
    reader.skip(_GAP_AFTER_SECOND_LIST)
    _skip_list(reader, _U64, _VALUE_SIZE)
    market = reader.pos
    reader.skip(_MARKET_PART_SIZE)
    class_skills = _class_part(reader, shape)
    reader.skip(_SPECIAL_EVENT_TYPE_SIZE + (_SPECIAL_EVENT_GAP_SIZE if shape.has_special_event_gap else 0))
    _skip_list(reader, _U32, _VALUE_SIZE)
    reader.skip(_GAP_AFTER_FOURTH_LIST)
    if shape.has_fifth_list:
        _skip_list(reader, _U32, _VALUE_SIZE)
    else:
        reader.skip(_VALUE_SIZE)
    _skip_list(reader, _U64, _SIXTH_ENTRY_SIZE)
    key_part = reader.pos
    reader.skip(_KEY_PART_SIZE)
    texts = _texts(reader, shape, strings)
    marketable = reader.pos
    reader.skip(_MARKETABLE_SIZE)
    _skip_list(reader, _U32, shape.tail_entry_size)
    tail = reader.pos
    reader.skip(shape.tail_size)
    if shape.has_end_list:
        _skip_list(reader, _U32, _END_ENTRY_SIZE)
    if shape.has_end_byte:
        reader.skip(_END_SIZE)
    if not reader.at_end():
        raise ValueError(f"block at 0x{start:X}: the walk ends at 0x{reader.pos:X}, before the block end 0x{end:X}")

    parts = _Parts(start, header, masks, limits, event, market, class_skills, key_part, marketable, tail)
    return ArrayBlock(
        enchant_key=_U32.unpack_from(data, key_part + _ENCHANT_KEY)[0],
        name_kr=texts[_NAME_KR_AT],
        icon=texts[_ICON_AT],
        second_string=texts[_SECOND_STRING_AT],
        mesh_keys=array_mesh_keys(data, class_skills, shape),
        header=_header(data, parts, shape),
        after_icon=_after_icon(data, parts, shape),
        back=_back(data, parts, shape),
    )
