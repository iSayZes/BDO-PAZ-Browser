from __future__ import annotations

import struct
from collections.abc import Callable, Iterable, Iterator, Set
from typing import TypeVar

from _common.binary import u8, u16, u32, u64
from _common.icon_index import clean_stored_icon_path
from _common.item_key import split_item_key
from _common.pabr_offset import PabrOffsetRow, parse_pabr_u32_offset_rows
from _common.shared_parse import shared_parse
from _common.ui_texture import UI_TEXTURE_ICON_ROOT
from _dbss.skill.parser import build_skill_buff_index
from .contents_event import (
    CONTENTS_EVENT_CUSTOMIZED_ITEM_BOX,
    CONTENTS_EVENT_MARBLE_DICE,
    NO_CONTENTS_EVENT,
    no_contents_event_of,
)
from .back_fields import back_fields
from .class_array_block import ArrayBlock, array_mesh_keys, array_skill_keys, read_block
from .class_list_block import (
    BlockStrings,
    HeaderBases,
    back_parts,
    class_skills_at,
    header_bases,
    messages_end,
    read_block_strings,
)
from .class_list_shapes import BlockShape
from .layouts import FileLayout, file_layout, sized_rows
from .life_slots import NO_LIFE_EQUIP_TYPE, NO_LIFE_RESTRICT_TYPE
from .slot_labels import NO_SLOT
from .stored_values import (
    durability_value,
    expiration_value,
    family_inventory_value,
    max_level_value,
    trade_type_value,
)


_FILE_NAME = "itemenchant.dbss"

Value = TypeVar("Value")

# Keys are packed item keys (`_common/item_key.py`). Level 0 is the base item
# and there is exactly one per item ID; an item has one record per level up to
# its maximum.

# The item grade, 0 (white) to 5, which colours the item name (`_common/item_grade.py`).
_GRADE = 0x06
# The equipment type; 0 on items that are not equipment. Weapon types are
# named after their Central Market subcategory (`weapon_types.py`).
_EQUIP_TYPE = 0x07
# The offsets are those of client 3435. `header_bases` (`class_list_block.py`) gives
# the position each group of them counts from on another client. Blocks of clients
# up to 1826 have their own offsets (`class_array_block.py`).

# The equipment slot, an `__eEquipSlotNo*` value (`slot_labels.py`).
_EQUIP_SLOT = 0x0E
# Weight in 1/10,000 LT (i32).
_WEIGHT = 0x3F
_WEIGHT_STRUCT = struct.Struct("<i")
# 1 when copies of the item share one inventory slot.
_STACKABLE = 0x43
# 1 when the item takes effect on receipt instead of going into the inventory.
_DO_APPLY_DIRECTLY = 0x44
# Minutes until the item expires; 0 when it does not.
_EXPIRATION_MINUTES = 0x45

# When the item binds: 0 never, 1 when obtained, 2 when equipped. The flag
# after it binds to the family instead of the character.
_VESTED_TYPE = 0x49
_FAMILY_BOUND = 0x4A
# 1 on trade goods; the trade type after it says where they go.
_FOR_TRADE = 0x4B
_TRADE_TYPE = 0x4C
# Bit n allows class type n (`_common/class_type.py`).
_CLASS_MASK = 0x4D
# Bit n allows `CppEnums.ServantKind` n; 0 on everything but servant gear
# (`servant_slots.py`).
_SERVANT_KINDS = 0x55

# The fields below follow `sub_types` (`class_list_block.py`): these offsets hold when
# it is empty, and servant gear moves them.

# Character level needed to use the item (i32, 2016 `_minLevel`); 0 or 1 when
# there is none.
_REQUIRED_LEVEL = 0x61
# Highest character level that can use the item (i32, 2016 `_maxLevel`); the
# tooltip shows it when `isMaxLevelRestricted()`. 0x7FFFFFFF when there is none.
_MAX_LEVEL = 0x65
# What an NPC shop asks and pays for the item (two i64), before the price
# option of its itemsubgroup.dbss entry.
_PRICES = 0x6E
_PRICES_STRUCT = struct.Struct("<qq")
# What repairing the item costs (i64).
_REPAIR_PRICE = 0x7E
_REPAIR_PRICE_STRUCT = struct.Struct("<q")
# What using the item does, a `CppEnums.ContentsEventType` (u16,
# `contents_event.py`), then its parameters (`BlockShape.event_param`).
_CONTENTS_EVENT_TYPE = 0x86
_CONTENTS_EVENT_PARAMS = 0x88
# 1 on Pearl Shop items.
_IS_CASH = 0xA4
# 0 keeps the item out of the guild share storage (`getGuildStockLevel()`).
_GUILD_STOCK_LEVEL = 0xA7
# 0 when the item can never be dyed. 1 allows it, but only an item whose
# model has dye parts can be dyed, and this file does not hold those.
_DYEABLE = 0xA8

# The character this item places or summons (furniture, fences, pets), keyed
# like characterstatic.dbss and characterobject.dbss; 0 when there is none.
_CHARACTER_ID = 0xAA
# Max durability one Memory Fragment restores (`_repairEnduranceCount` in the
# repair window Lua); 0 on items it cannot repair.
_REPAIR_ENDURANCE_COUNT = 0xAC

# 1 when players can trade the item with each other.
_PERSONAL_TRADE = 0xC4

# 32,767 for items without durability.
_MAX_DURABILITY = 0xC5

# The Central Market category and subcategory, LOC type 44 `str_id1` and
# `str_id2`; 255 when the item is not listed.
_MARKET_CATEGORY = 0xC8
_MARKET_SUB_CATEGORY = 0xC9

# The Class Skill Block (`class_skills_at`): skill_key_1 and skill_key_2 first, the
# skills a consumable casts, `skill.dbss` keys whose buff_ids are the item's buffs.
# 0 when unused. Every level of an item stores the same keys.
_SKILL_KEYS_STRUCT = struct.Struct("<II")
# The class entry list after the skill keys: a u32 count, then per entry a
# class type and the item mesh key that class wears (`BlockShape.mesh_entry`), the
# key of itemeffectchange.dbss (itemenchant_dbss.md, Item Mesh Keys).
_COUNT_SIZE = 4

# Relative to the end of the icon text: 1 when the item can be listed on the
# Central Market, and 2 when it can go in the Family Inventory.
_MARKETABLE = 0x00
_FAMILY_INVENTORY = 0x0D
# The enhancement type sits 13 bytes after the messages that follow the icon
# (`messages_end`). It is the enhancement system (1 ordinary weapons and armour,
# 19 Sovereign) and the group key of guaranteeenchantss.dbss; 0 when the item
# has none. `BlockShape` says where `is_removable` and the two Life Skill fields
# (`life_slots.py`) sit after them.
_ENHANCEMENT_TYPE_AFTER_MESSAGES = 0x0D

# The crystal's jewelgroupstaticstatus.bss group is 0xFFFF on everything that is
# not a crystal. Higher levels always store 0xFFFF.
_NO_CRYSTAL_GROUP = 0xFFFF


def parse_itemenchantoffset_records(data: bytes) -> list[dict]:
    """Parse the key/offset index into plain dicts."""
    return [offset_record(row) for row in parse_pabr_u32_offset_rows(data)]


def offset_record(row: PabrOffsetRow) -> dict:
    """One index row with its packed key split into item ID and enchant level."""
    item_id, enchant_level = split_item_key(row.entry_id)
    return {
        "key": row.entry_id,
        "item_id": item_id,
        "enchant_level": enchant_level,
        "data_offset": row.offset,
        "data_size": row.size,
    }


def max_enchant_levels(offset_rows: list[dict]) -> dict[int, int]:
    """Map item ID to its highest enchant level; 0 when it cannot be enhanced."""
    levels: dict[int, int] = {}
    for row in offset_rows:
        item_id = row["item_id"]
        levels[item_id] = max(levels.get(item_id, 0), row["enchant_level"])
    return levels


def base_rows(offset_rows: list[dict]) -> Iterator[dict]:
    """The level-0 (base item) rows, one per item."""
    return (row for row in offset_rows if not row["enchant_level"])


def _block_strings(data: bytes, row: dict, shape: BlockShape, file_name: str = _FILE_NAME) -> BlockStrings:
    """The enchant key, Korean name and icon of an offset row's block."""
    start = row["data_offset"]
    try:
        return read_block_strings(data, start, start + row["data_size"], shape)
    except ValueError as error:
        raise ValueError(f"{file_name} block for key {row['key']}: {error}") from error


def _icon_path(icon: str) -> str:
    # Stored icon paths are relative to ui_texture/icon/.
    return f"{UI_TEXTURE_ICON_ROOT}{clean_stored_icon_path(icon)}"


def _equip_slot(data: bytes, start: int, shape: BlockShape) -> int:
    """The equipment slot, `NO_SLOT` when it holds the slot count of its layout."""
    equip_slot = data[start + _EQUIP_SLOT]
    return NO_SLOT if equip_slot == shape.slot_count else equip_slot


def _header_fields(data: bytes, start: int, shape: BlockShape) -> dict:
    """The confirmed header fields of the block at `start`; itemenchant_dbss.md has the evidence.

    The block must lie inside `data`: this runs once per item, so the bytes
    are indexed directly instead of through the bounds-checked `u8`.
    """
    bases = header_bases(data, start, shape)
    mid, last = bases.slots, bases.last
    buy_price, sell_price = _PRICES_STRUCT.unpack_from(data, bases.levels + _PRICES)
    return {
        "grade": data[start + _GRADE],
        "equip_type": data[start + _EQUIP_TYPE],
        "equip_slot": _equip_slot(data, start, shape),
        "stackable": bool(data[mid + _STACKABLE]),
        "do_apply_directly": bool(data[mid + _DO_APPLY_DIRECTLY]),
        "expiration_minutes": expiration_value(u32(data, mid + _EXPIRATION_MINUTES)),
        "vested_type": data[mid + _VESTED_TYPE],
        "family_bound": bool(data[mid + _FAMILY_BOUND]),
        "for_trade": bool(data[mid + _FOR_TRADE]),
        "trade_type": trade_type_value(data[mid + _FOR_TRADE], data[mid + _TRADE_TYPE]),
        "personal_trade": bool(data[last + _PERSONAL_TRADE]),
        "weight": _WEIGHT_STRUCT.unpack_from(data, mid + _WEIGHT)[0],
        "buy_price": buy_price,
        "sell_price": sell_price,
        "repair_price": _REPAIR_PRICE_STRUCT.unpack_from(data, bases.levels + _REPAIR_PRICE)[0],
        "is_cash": bool(data[bases.flags + _IS_CASH]),
        "guild_stock_level": data[bases.guild + _GUILD_STOCK_LEVEL],
        "class_mask": u64(data, mid + _CLASS_MASK),
        "servant_kinds": u32(data, mid + _SERVANT_KINDS),
        "required_level": u32(data, bases.levels + _REQUIRED_LEVEL),
        **_contents_event(data, bases, shape),
        "dyeable": bool(data[bases.guild + _DYEABLE]),
        "character_id": _character_id(data, bases, shape),
        "max_level": max_level_value(u32(data, bases.levels + _MAX_LEVEL)),
        # None sorts last and exports empty.
        "repair_endurance_count": data[last + _REPAIR_ENDURANCE_COUNT] or None,
        "max_durability": durability_value(u16(data, last + _MAX_DURABILITY)),
        "market_category": data[last + _MARKET_CATEGORY],
        "market_sub_category": data[last + _MARKET_SUB_CATEGORY],
        "skill_keys": _skill_keys(data, start, shape),
    }


def _contents_event(data: bytes, bases: HeaderBases, shape: BlockShape) -> dict:
    """The contents event as stored, with its first two parameters."""
    params = bases.levels + _CONTENTS_EVENT_PARAMS
    return {
        "contents_event_type": u16(data, bases.levels + _CONTENTS_EVENT_TYPE),
        "contents_event_param1": shape.event_param.unpack_from(data, params)[0],
        "contents_event_param2": shape.event_param.unpack_from(data, params + shape.event_param.size)[0],
    }


def _character_id(data: bytes, bases: HeaderBases, shape: BlockShape) -> int:
    return shape.character_id.unpack_from(data, bases.guild + _CHARACTER_ID)[0]


def _enhancement_type(data: bytes, tail: int, shape: BlockShape) -> int | None:
    """The type stored after `tail`, the end of the messages. None on clients that do not store it."""
    return u32(data, tail + _ENHANCEMENT_TYPE_AFTER_MESSAGES) if shape.has_enhancement_type else None


def _life_equip_type(data: bytes, tail: int, shape: BlockShape) -> int:
    if shape.life_equip_type_at is None:
        return NO_LIFE_EQUIP_TYPE
    life_equip_type = u8(data, tail + shape.life_equip_type_at)
    return NO_LIFE_EQUIP_TYPE if life_equip_type == shape.no_life_equip_type else life_equip_type


def _life_restrict_type(data: bytes, tail: int, shape: BlockShape) -> int:
    if shape.life_restrict_type_at is None:
        return NO_LIFE_RESTRICT_TYPE
    return u8(data, tail + shape.life_restrict_type_at)


def _after_icon_fields(data: bytes, icon_end: int, end: int, shape: BlockShape) -> dict:
    """The confirmed fields that follow the icon text."""
    tail = messages_end(data, icon_end, end, shape)
    return {
        "marketable": bool(u8(data, icon_end + _MARKETABLE)),
        "family_inventory": family_inventory_value(u8(data, icon_end + _FAMILY_INVENTORY)),
        "is_removable": bool(u8(data, tail + shape.is_removable_at)),
        "enhancement_type": _enhancement_type(data, tail, shape),
        "life_equip_type": _life_equip_type(data, tail, shape),
        "life_restrict_type": _life_restrict_type(data, tail, shape),
    }


def _crystal_group(data: bytes, end: int, shape: BlockShape) -> int | None:
    """The crystal group of the block ending at `end`, or None when it is not a crystal."""
    if shape.crystal_group_from_end is None:
        return None
    group = u16(data, end - shape.crystal_group_from_end)
    return None if group == _NO_CRYSTAL_GROUP else group


def _skill_keys(data: bytes, start: int, shape: BlockShape) -> list[int]:
    """The non-zero skill keys of the block at `start`, in slot order."""
    class_skills = class_skills_at(data, start, shape)
    if class_skills is None:
        return []
    if shape.class_arrays is not None:
        return array_skill_keys(data, class_skills, shape.class_arrays)
    return [key for key in _SKILL_KEYS_STRUCT.unpack_from(data, class_skills) if key]


def _mesh_keys(data: bytes, start: int, end: int, shape: BlockShape) -> Set[int]:
    """The item mesh keys of the class entries of the block `[start, end)`.

    Raises ValueError when the list runs past the end of the block.
    """
    class_skills = class_skills_at(data, start, shape)
    if class_skills is None:
        return frozenset()
    if shape.class_arrays is not None:
        return array_mesh_keys(data, class_skills, shape.class_arrays)
    count_at = class_skills + _SKILL_KEYS_STRUCT.size
    count = u32(data, count_at)
    first = count_at + _COUNT_SIZE
    entries_end = first + count * shape.mesh_entry.size
    if entries_end > end:
        raise ValueError(f"itemenchant.dbss: {count:,} class entries at {first:,} run past the block end {end:,}")
    return {mesh_key for _, mesh_key in shape.mesh_entry.iter_unpack(data[first:entries_end])}


def base_records(
    data: bytes,
    offset_rows: list[dict],
    file_name: str,
    shape: BlockShape,
) -> Iterator[tuple[dict, dict, BlockStrings]]:
    """Each level-0 row of `offset_rows` with its front fields and block strings.

    The front fields are those up to `life_restrict_type`, which
    `itemenchant.dbss` and `itemenchantbackendtest.dbss` both store (the
    blocks of the second end there). Raises ValueError, naming `file_name`,
    when a block runs past the file or its lists past the block.
    """
    max_levels = max_enchant_levels(offset_rows)
    for row in base_rows(offset_rows):
        start = row["data_offset"]
        end = start + row["data_size"]
        if end > len(data):
            raise ValueError(
                f"{file_name} block for key {row['key']} ends at "
                f"{end:,} but the file is {len(data):,} bytes."
            )

        strings = _block_strings(data, row, shape, file_name)
        fields = {
            "item_id": row["item_id"],
            "name_kr": strings.name_kr,
            "max_enchant_level": max_levels[row["item_id"]],
            # None sorts last and exports empty.
            "enchant_key": strings.enchant_key or None,
            "icon_path": _icon_path(strings.icon),
            **_header_fields(data, start, shape),
            **_after_icon_fields(data, strings.icon_end, end, shape),
        }
        yield row, fields, strings


def _array_block(data: bytes, row: dict, layout: FileLayout) -> ArrayBlock:
    """The block of an offset row of a client up to 1826, read to its last byte."""
    assert not isinstance(layout.shape, BlockShape)
    start = row["data_offset"]
    try:
        return read_block(data, start, start + row["data_size"], layout.shape, layout.strings)
    except ValueError as error:
        raise ValueError(f"{_FILE_NAME} block for key {row['key']}: {error}") from error


def _with_shared_no_event(records: list[dict]) -> list[dict]:
    """`records` with the "none" contents event of their client replaced by `NO_CONTENTS_EVENT`."""
    no_event = no_contents_event_of(record["contents_event_type"] for record in records)
    return [
        {**record, "contents_event_type": NO_CONTENTS_EVENT} if record["contents_event_type"] == no_event else record
        for record in records
    ]


def _array_block_records(data: bytes, offset_rows: list[dict], layout: FileLayout) -> list[dict]:
    """One record per level-0 row, with the fields and order of a newer client's record."""
    max_levels = max_enchant_levels(offset_rows)
    records: list[dict] = []
    for row in base_rows(offset_rows):
        block = _array_block(data, row, layout)
        records.append({
            "item_id": row["item_id"],
            "name_kr": block.name_kr,
            "max_enchant_level": max_levels[row["item_id"]],
            # None sorts last and exports empty.
            "enchant_key": block.enchant_key or None,
            "icon_path": _icon_path(block.icon),
            **block.header,
            **block.after_icon,
            **block.back,
            # Clients up to 1826 store no crystal group (itemenchant_dbss.md, Class Array Field Matches).
            "crystal_group": None,
            "second_string": block.second_string,
            "block_size": row["data_size"],
        })
    return _with_shared_no_event(records)


def parse_itemenchant_records(data: bytes, offset_data: bytes) -> list[dict]:
    """Parse one row per item from its level-0 block, with its highest level.

    Higher levels mostly repeat the base item's icon (the items of
    `specialenchantitem.bss` store their own per level), and what else differs
    per level is not decoded, so they only contribute `max_enchant_level`. What
    the optional ASCII string after the icon (e.g. `ITEM_BIC_HIT_1`) means is
    unconfirmed. Raises ValueError when the file fits no layout (`layouts.py`)
    or a block breaks the layout of the file.
    """
    offset_rows = sized_rows(data, parse_itemenchantoffset_records(offset_data))
    layout = file_layout(data, list(base_rows(offset_rows)))
    if not isinstance(layout.shape, BlockShape):
        return _array_block_records(data, offset_rows, layout)

    records: list[dict] = []
    for row, fields, strings in base_records(data, offset_rows, _FILE_NAME, layout.shape):
        end = row["data_offset"] + row["data_size"]
        parts = back_parts(data, strings.icon_end, end, layout.shape)
        records.append({
            **fields,
            **back_fields(data, parts, layout.shape),
            # None sorts last and exports empty.
            "crystal_group": _crystal_group(data, end, layout.shape),
            "second_string": parts.acquire_action,
            "block_size": row["data_size"],
        })

    return _with_shared_no_event(records)


@shared_parse
def _base_rows(data: bytes, offset_data: bytes) -> tuple[list[dict], FileLayout]:
    """The offset rows of the level-0 blocks inside the file, and the layout that reads them."""
    rows = [
        row
        for row in base_rows(sized_rows(data, parse_itemenchantoffset_records(offset_data)))
        if row["data_offset"] + row["data_size"] <= len(data)
    ]
    return rows, file_layout(data, rows)


@shared_parse
def _base_array_blocks(data: bytes, offset_data: bytes) -> list[ArrayBlock]:
    """The blocks of `_base_rows` of a client up to 1826."""
    rows, layout = _base_rows(data, offset_data)
    return [_array_block(data, row, layout) for row in rows]


@shared_parse
def _base_block_strings(data: bytes, offset_data: bytes) -> list[BlockStrings]:
    """The strings in the blocks of `_base_rows` of client 1832 or later."""
    rows, layout = _base_rows(data, offset_data)
    assert isinstance(layout.shape, BlockShape)
    return [_block_strings(data, row, layout.shape) for row in rows]


def _base_strings(
    data: bytes,
    offset_data: bytes,
    read: Callable[[BlockStrings | ArrayBlock], Value],
) -> Iterator[tuple[int, Value]]:
    """(item ID, value) of each level-0 block, for the strings and the enchant key every layout stores."""
    rows, layout = _base_rows(data, offset_data)
    is_list_block = isinstance(layout.shape, BlockShape)
    blocks = _base_block_strings(data, offset_data) if is_list_block else _base_array_blocks(data, offset_data)
    for row, block in zip(rows, blocks):
        yield row["item_id"], read(block)


def _base_values(
    data: bytes,
    offset_data: bytes,
    read_list_block: Callable[[bytes, dict, BlockShape], Value],
    read_array_block: Callable[[ArrayBlock], Value] | None,
) -> Iterator[tuple[int, Value]]:
    """(item ID, value) of each level-0 block inside the file, read with the file's layout.

    `read_list_block` reads the value from the offset row of a block of client
    1832 or later. `read_array_block` takes it from the block of an older
    client, and is None when those do not store it. Blocks that run past the
    file are skipped.
    """
    rows, layout = _base_rows(data, offset_data)
    if isinstance(layout.shape, BlockShape):
        for row in rows:
            yield row["item_id"], read_list_block(data, row, layout.shape)
    elif read_array_block is not None:
        for row, block in zip(rows, _base_array_blocks(data, offset_data)):
            yield row["item_id"], read_array_block(block)


def _items_by_value(pairs: Iterable[tuple[int, int]]) -> dict[int, tuple[int, ...]]:
    """Map each non-zero value of (item ID, value) `pairs` to its item IDs, ascending."""
    items_by_value: dict[int, list[int]] = {}
    for item_id, value in pairs:
        if value:
            items_by_value.setdefault(value, []).append(item_id)
    return {value: tuple(sorted(items)) for value, items in items_by_value.items()}


def build_item_icon_index(data: bytes, offset_data: bytes) -> dict[int, str]:
    """Map item ID to icon path using only the level-0 (base item) records.

    Higher levels mostly repeat the base item's icon, so skipping them cuts
    the work to a third. The per-level icons of the items that change icon come
    from `specialenchantitem.bss` instead (`IndexKind.ITEM_KEY_ICON`).
    """
    return dict(_base_strings(data, offset_data, lambda block: _icon_path(block.icon)))


def build_enchant_key_item_index(data: bytes, offset_data: bytes) -> dict[int, tuple[int, ...]]:
    """Map an enchantstaticstatus.dbss enchant key to its base item IDs, ascending.

    Only level-0 records are read: every level of an item stores the key of
    its base block. Items with key 0 have no enhancement data and are left out.
    """
    return _items_by_value(_base_strings(data, offset_data, lambda block: block.enchant_key))


def _list_block_enhancement_type(data: bytes, row: dict, shape: BlockShape) -> int:
    if not shape.has_enhancement_type:
        return 0
    end = row["data_offset"] + row["data_size"]
    return _enhancement_type(data, messages_end(data, _block_strings(data, row, shape).icon_end, end, shape), shape) or 0


def build_enhancement_type_item_index(data: bytes, offset_data: bytes) -> dict[int, tuple[int, ...]]:
    """Map an enhancement type (the guaranteeenchantss.dbss group) to its base item IDs, ascending.

    Only level-0 records are read, like the enchant key index. Items with
    type 0 cannot be enhanced and are left out. Clients up to 2438 store no type.
    """
    return _items_by_value(_base_values(data, offset_data, _list_block_enhancement_type, None))


def _list_block_contents_event(data: bytes, row: dict, shape: BlockShape) -> tuple[int, int]:
    event = _contents_event(data, header_bases(data, row["data_offset"], shape), shape)
    return event["contents_event_type"], event["contents_event_param1"]


def _array_block_contents_event(block: ArrayBlock) -> tuple[int, int]:
    return block.header["contents_event_type"], block.header["contents_event_param1"]


def _contents_event_item_index(data: bytes, offset_data: bytes, event_type: int) -> dict[int, tuple[int, ...]]:
    """Map `contents_event_param1` to the base items with contents event `event_type`, ascending.

    Only level-0 records are read.
    """
    events = list(_base_values(data, offset_data, _list_block_contents_event, _array_block_contents_event))
    # Between 1346 and 1396 the "none" value of the client passed the type of the dice.
    if event_type == no_contents_event_of(item_event_type for _, (item_event_type, _) in events):
        return {}
    items_by_param: dict[int, list[int]] = {}
    for item_id, (item_event_type, param1) in events:
        if item_event_type == event_type:
            items_by_param.setdefault(param1, []).append(item_id)

    return {param1: tuple(sorted(items)) for param1, items in items_by_param.items()}


def build_marble_dice_group_item_index(data: bytes, offset_data: bytes) -> dict[int, tuple[int, ...]]:
    """Map a marblegamediceitemgroup.dbss group key to the base items that grant it, ascending.

    An item with contents event `98` names the group in `contents_event_param1`
    (itemenchant_dbss.md, Contents Event).
    """
    return _contents_event_item_index(data, offset_data, CONTENTS_EVENT_MARBLE_DICE)


def build_customized_item_box_index(data: bytes, offset_data: bytes) -> dict[int, tuple[int, ...]]:
    """Map a customizeditem.dbss key to the base box items that open it, ascending.

    An item with contents event `31` (CustomizedItemBox) names the record in
    `contents_event_param1` (itemenchant_dbss.md, Contents Event).
    """
    return _contents_event_item_index(data, offset_data, CONTENTS_EVENT_CUSTOMIZED_ITEM_BOX)


def build_item_name_kr_index(data: bytes, offset_data: bytes) -> dict[int, str]:
    """Map base item ID to the Korean name its level-0 block stores, when it has one.

    The fallback for items LOC type 0 does not name (`_common/item_key.py`).
    """
    names = _base_strings(data, offset_data, lambda block: block.name_kr.strip())
    return {item_id: name for item_id, name in names if name}


def build_item_grade_index(data: bytes, offset_data: bytes) -> dict[int, int]:
    """Map base item ID to its grade, from the level-0 records.

    Every level of an item shares its name, so the base grade colours them all.
    Every layout stores the grade at the same offset.
    """
    index: dict[int, int] = {}

    for row in base_rows(parse_itemenchantoffset_records(offset_data)):
        start = row["data_offset"]
        if start + _GRADE >= len(data):
            continue
        index[row["item_id"]] = u8(data, start + _GRADE)

    return index


def _list_block_character_id(data: bytes, row: dict, shape: BlockShape) -> int:
    return _character_id(data, header_bases(data, row["data_offset"], shape), shape)


def build_character_item_index(data: bytes, offset_data: bytes) -> dict[int, int]:
    """Map character ID to the one base item that places or summons it.

    Only level-0 records are read. A character named by more than one item is
    left out, because it then has no single icon to borrow.
    """
    characters = _base_values(data, offset_data, _list_block_character_id, lambda block: block.header["character_id"])
    return {
        character_id: items[0]
        for character_id, items in _items_by_value(characters).items()
        if len(items) == 1
    }


def _list_block_mesh_keys(data: bytes, row: dict, shape: BlockShape) -> Set[int]:
    start = row["data_offset"]
    return _mesh_keys(data, start, start + row["data_size"], shape)


def build_mesh_key_item_index(data: bytes, offset_data: bytes) -> dict[int, tuple[int, ...]]:
    """Map an item mesh key to the base items a class type wears it on, ascending.

    The keys are those of itemeffectchange.dbss. Only level-0 records are
    read: every level of an item stores the same class entries (client 3482).
    Clients up to 3381 store the low 16 bits of the key, as their
    itemeffectchange.dbss does.
    """
    items_by_mesh: dict[int, list[int]] = {}
    for item_id, mesh_keys in _base_values(data, offset_data, _list_block_mesh_keys, lambda block: block.mesh_keys):
        for mesh_key in mesh_keys:
            items_by_mesh.setdefault(mesh_key, []).append(item_id)

    return {mesh_key: tuple(sorted(items)) for mesh_key, items in items_by_mesh.items()}


def _list_block_skill_keys(data: bytes, row: dict, shape: BlockShape) -> list[int]:
    return _skill_keys(data, row["data_offset"], shape)


def build_buff_item_index(
    data: bytes,
    offset_data: bytes,
    skill_data: bytes,
    skill_offset_data: bytes,
) -> dict[int, tuple[int, ...]]:
    """Map a buff ID to every base item whose skills apply it, in ascending ID order.

    The link runs item -> skill keys -> `skill.dbss` buff_ids. Skill keys with
    no `skill.dbss` record (a few items store `0x1`) link nothing.
    """
    skill_buffs = build_skill_buff_index(skill_data, skill_offset_data)
    item_skills = _base_values(data, offset_data, _list_block_skill_keys, lambda block: block.header["skill_keys"])
    items_by_buff: dict[int, set[int]] = {}
    for item_id, skill_keys in item_skills:
        for skill_key in skill_keys:
            for buff_id in skill_buffs.get(skill_key, ()):
                items_by_buff.setdefault(buff_id, set()).add(item_id)

    return {buff_id: tuple(sorted(items)) for buff_id, items in items_by_buff.items()}
