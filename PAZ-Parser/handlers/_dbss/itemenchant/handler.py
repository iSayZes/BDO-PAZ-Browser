from __future__ import annotations

from pathlib import Path

from bdo_models import PazEntry
from bdo_preview import PreviewHandler

from _common.buff import buff_label, buff_list_cell
from _common.character import character_name
from _common.character_group import character_group_cell, character_group_text
from _common.duration import format_duration
from _common.enum_name import enum_name
from _common.html import Column, e, flag_cell, icon_cell, record_link, sort_keys, table
from _common.item_grade import item_grade_tagged
from _common.lang import handler_text, load_handler_strings
from _common.loc import LOC_NULL, loc_tagged, loc_text
from _common.pa_text import pa_cell, pa_fields, pa_key, pa_line_cell, pa_list_cell, pa_list_fields
from _common.skill import skill_buff_ids
from _common.offset_table import OffsetColumn, OffsetTableHandler, offset_column, size_column
from _common.weight import weight_lt
from _bss.jewelgroupstaticstatus.names import JewelGroup, jewel_groups
from _bss.jewelgroupstaticstatus.parser import FILE_NAME as JEWEL_GROUP_FILE
from _bss.lightstoneset.item_sets import item_set_ids, set_label_tagged
from _dbss.customizeditem.parser import FILE_NAME as CUSTOMIZED_ITEM_FILE, KEY_FIELD as CUSTOMIZED_ITEM_KEY_FIELD
from .connect_ui import CONNECT_UI_NAMES, NO_CONNECT_UI
from .contents_event import (
    CONTENTS_EVENT_CUSTOMIZED_ITEM_BOX,
    CONTENTS_EVENT_SOUL_COLLECT,
    NO_CONTENTS_EVENT,
    contents_event_text,
)
from .enchant_difficulty import ENCHANT_DIFFICULTY_NAMES, NO_ENCHANT_DIFFICULTY
from .labels import binding_label, classes_label, crystal_group_label, trade_label
from .parser import (
    parse_itemenchant_records,
    parse_itemenchantoffset_records,
)
from .life_slots import NO_LIFE_EQUIP_TYPE, life_slot_label
from .servant_slots import servant_slot_label
from .slot_labels import NO_SLOT, slot_label
from .weapon_types import weapon_type_names


LANG_DIR = Path(__file__).parent / "lang"
_OFFSET_FILE = "itemenchantoffset.dbss"
_CRYSTAL_GROUP_SORT_KEY = "crystal_group_label"
_ENCHANT_DIFFICULTY_SORT_KEY = "enchant_difficulty"
_CONNECT_UI_SORT_KEY = "connect_ui"
# The columns of fields stored after the Message Tail (`back_fields.py`).
_BACK_PART_SORT_KEYS = (_CRYSTAL_GROUP_SORT_KEY, _ENCHANT_DIFFICULTY_SORT_KEY, _CONNECT_UI_SORT_KEY)

# Item names are LOC type 0 keyed by item ID.
_LOC_TYPE_ITEM = 0
# LOC type 0 field of the item description.
_LOC_ITEM_DESCRIPTION = 1

_EMPTY = "-"
_LIST_PREVIEW_ITEMS = 3
_LINK_CLASS = "record-link"
# A CustomizedItemBox item's param1 opens this record.
_CUSTOMIZED_ITEM_PATH = f"gamecommondata/binary/{CUSTOMIZED_ITEM_FILE}"
# A required level of 0 or 1 means the item has none.
_NO_LEVEL_LIMIT = 1
_MS_PER_MINUTE = 60_000


def _item_description_tagged(item_id: int) -> str:
    """The item's LOC description with its PA tags, or ''; the file stores none of its own."""
    text = loc_tagged(_LOC_TYPE_ITEM, item_id, _LOC_ITEM_DESCRIPTION)
    return "" if text == LOC_NULL else text


def _time_limit_text(expiration_minutes: int | None) -> str:
    if expiration_minutes is None:
        return ""
    return format_duration(expiration_minutes * _MS_PER_MINUTE)


def _item_name(record: dict) -> str:
    return loc_text(_LOC_TYPE_ITEM, record["item_id"]) or record["name_kr"]


def _contents_event_fields(record: dict) -> dict:
    """The contents event name and parameters, None for "no event" and for 0 so they sort last.

    A soul collector's param1 is a characterstatic.dbss character_group:
    `contents_event_param1_text` names its members for search and export.
    """
    event_type = record["contents_event_type"]
    param1 = record["contents_event_param1"]
    has_event = event_type != NO_CONTENTS_EVENT
    is_soul_collector = event_type == CONTENTS_EVENT_SOUL_COLLECT
    return {
        "contents_event_type": event_type if has_event else None,
        "contents_event": contents_event_text(event_type) if has_event else "",
        "contents_event_param1": param1 or None,
        "contents_event_param2": record["contents_event_param2"] or None,
        "contents_event_param1_text": character_group_text(param1) if is_soul_collector else "",
    }


def _enum_text(names: tuple[str, ...], value: int) -> str:
    """`4 DyePalette`, or the bare value outside the enum."""
    name = enum_name(names, value)
    return name if name == str(value) else f"{value} {name}"


def _back_part_fields(record: dict) -> dict:
    """The enhancement difficulty and the window the item opens, with their client names.

    None for "no difficulty" and "no window" so they sort last and export empty.
    """
    difficulty, connect_ui = record["enchant_difficulty"], record["connect_ui"]
    has_difficulty, has_window = difficulty != NO_ENCHANT_DIFFICULTY, connect_ui != NO_CONNECT_UI
    return {
        "enchant_difficulty": difficulty if has_difficulty else None,
        "enchant_difficulty_text": _enum_text(ENCHANT_DIFFICULTY_NAMES, difficulty) if has_difficulty else "",
        "connect_ui": connect_ui if has_window else None,
        "connect_ui_text": _enum_text(CONNECT_UI_NAMES, connect_ui) if has_window else "",
    }


def _with_links(record: dict, values: dict[str, str], classes: str, slot: str, weapon_type: str) -> dict:
    """The parsed record plus its item name, placed character, buffs, Lightstone
    sets and field labels; `classes`, `slot` and `weapon_type` are the labels
    of its class mask, equipment slot and equipment type."""
    buff_ids = skill_buff_ids(record["skill_keys"])
    set_ids = item_set_ids(record["item_id"])
    return {
        **record,
        # None sorts last and exports empty.
        "required_level": record["required_level"] if record["required_level"] > _NO_LEVEL_LIMIT else None,
        "classes": classes,
        # 0 on items that are not equipment; None sorts last and exports empty.
        "equip_type": record["equip_type"] or None,
        "slot": slot,
        "weapon_type": weapon_type,
        # 0 means "cannot be enhanced"; None sorts last and exports empty.
        "enhancement_type": record["enhancement_type"] or None,
        "binding": binding_label(record["vested_type"], record["family_bound"], values),
        # "72h" for 4,320 minutes; '' when the item does not expire.
        "time_limit": _time_limit_text(record["expiration_minutes"]),
        "trade": trade_label(record["trade_type"], values),
        # In its grade colour, as the game draws item names; Korean when LOC has no row.
        **pa_fields("item_name", item_grade_tagged(_item_name(record), record["grade"])),
        **pa_fields("description", _item_description_tagged(record["item_id"])),
        # 0 means "places no character"; None sorts last and exports empty.
        "character_id": record["character_id"] or None,
        # LOC type 6, else the Korean characterstatic.dbss name.
        "character_name": character_name(record["character_id"]) if record["character_id"] else "",
        # Both skills' buffs, in slot order, from the SKILL_BUFFS lookup index.
        "buff_ids": buff_ids,
        "buffs": [buff_label(buff_id) for buff_id in buff_ids],
        "buff_count": len(buff_ids) or None,
        # From the LIGHTSTONE_SETS lookup index; empty when it is not loaded.
        "lightstone_set_ids": list(set_ids),
        **pa_list_fields("lightstone_sets", [set_label_tagged(set_id) for set_id in set_ids]),
        "lightstone_set_count": len(set_ids) or None,
        **_contents_event_fields(record),
    }


def _slot_text(record: dict, slots: dict[int, str]) -> str:
    """The slot's tooltip label; servant and Life Skill gear's label for their slots.

    Servant gear stores the character slot numbers with other meanings (a
    barding in Chest), so it is labelled by `servant_slots.py`, and shows the
    bare number where no servant group labels its slot. Life Skill gear goes
    in no character slot; `life_slots.py` labels its Life Skill tab slot.
    """
    equip_slot = record["equip_slot"]
    if record["servant_kinds"] and equip_slot != NO_SLOT:
        return servant_slot_label(record["servant_kinds"], equip_slot) or str(equip_slot)
    if record["life_equip_type"] != NO_LIFE_EQUIP_TYPE:
        return life_slot_label(record["life_equip_type"])
    return slots[equip_slot]


def _optional_cell(value: int | None) -> str:
    return _EMPTY if value is None else e(value)


def _contents_event_param1_cell(record: dict) -> str:
    """param1; a soul collector's character group with its first member names, and a
    CustomizedItemBox's customizeditem.dbss key as a link to that record."""
    param1 = record["contents_event_param1"]
    if param1 is None:
        return _EMPTY
    event_type = record["contents_event_type"]
    if event_type == CONTENTS_EVENT_SOUL_COLLECT:
        return character_group_cell(param1, _LIST_PREVIEW_ITEMS)
    if event_type == CONTENTS_EVENT_CUSTOMIZED_ITEM_BOX:
        return record_link(str(param1), _CUSTOMIZED_ITEM_PATH, CUSTOMIZED_ITEM_KEY_FIELD, param1, _LINK_CLASS)
    return e(param1)


def _level_cell(record: dict) -> str:
    """The required level, or `min-max` when the item also has a max level, as the tooltip's use limit."""
    if record["max_level"] is None:
        return _optional_cell(record["required_level"])
    return e(f"{record['required_level'] or _NO_LEVEL_LIMIT}-{record['max_level']}")


def item_enchant_offset_handler() -> OffsetTableHandler:
    return OffsetTableHandler(
        LANG_DIR,
        [
            OffsetColumn("item_id", "itemId"),
            OffsetColumn("enchant_level", "enchantLevel"),
            offset_column("data_offset", "dataOffset"),
            size_column("data_size", "dataSize"),
        ],
        parse_itemenchantoffset_records,
    )


def sibling_paths(entry: PazEntry, names: list[str]) -> list[str]:
    """The paths of `names` in the folder of `entry`."""
    folder = entry.internal_path.rsplit("/", 1)[0]
    if folder == entry.internal_path:
        return list(names)
    return [f"{folder}/{name}" for name in names]


class ItemEnchantHandler(PreviewHandler):
    """One row per item, from its level-0 block.

    `itemenchantbackendtest.dbss` stores the same blocks up to Message Tail
    `+0x2B`, without the fields after it (`back_fields.py`) and the crystal
    group: its handler subclasses this one with `has_back_part` off and its own
    `parsed_records`.
    """

    has_back_part = True

    def _columns(self) -> list[Column]:
        cols = load_handler_strings(self.lang, LANG_DIR)["columns"]
        columns = [
            Column(cols["itemId"], "num", sort_key="item_id"),
            Column(cols["icon"], sort_key="icon_path"),
            Column(cols["item"], sort_key="item_name"),
            Column(cols["description"], sort_key="description"),
            Column(cols["maxLevel"], "num", sort_key="max_enchant_level"),
            Column(cols["enchantKey"], "num", sort_key="enchant_key"),
            Column(cols["enhancementType"], "num", sort_key="enhancement_type"),
            # Sorts by the number; the cell adds the CppEnums.EnchantDifficulty name.
            Column(cols["enchantDifficulty"], sort_key=_ENCHANT_DIFFICULTY_SORT_KEY),
            Column(cols["slot"], sort_key="slot"),
            Column(cols["weaponType"], sort_key="weapon_type"),
            Column(cols["crystalGroup"], sort_key=_CRYSTAL_GROUP_SORT_KEY),
            Column(cols["requiredLevel"], "num", sort_key="required_level"),
            Column(cols["classes"], sort_key="classes"),
            Column(cols["binding"], sort_key="binding"),
            Column(cols["durability"], "num", sort_key="max_durability"),
            Column(cols["memoryFragment"], "num", sort_key="repair_endurance_count"),
            Column(cols["weight"], "num", sort_key="weight"),
            Column(cols["stackable"], sort_key="stackable"),
            Column(cols["instantUse"], sort_key="do_apply_directly"),
            # Sorts by the minutes; the cell shows them as a duration.
            Column(cols["timeLimit"], "num", sort_key="expiration_minutes"),
            Column(cols["buyPrice"], "num", sort_key="buy_price"),
            Column(cols["sellPrice"], "num", sort_key="sell_price"),
            Column(cols["repairPrice"], "num", sort_key="repair_price"),
            Column(cols["marketable"], sort_key="marketable"),
            Column(cols["familyInventory"], sort_key="family_inventory"),
            Column(cols["trade"], sort_key="trade"),
            Column(cols["dyeable"], sort_key="dyeable"),
            Column(cols["objectId"], "num", sort_key="character_id"),
            Column(cols["object"], sort_key="character_name"),
            # Sorts by the number; the cell adds the CppEnums.ContentsEventType name.
            Column(cols["contentsEvent"], sort_key="contents_event_type"),
            Column(cols["eventParam1"], sort_key="contents_event_param1"),
            Column(cols["eventParam2"], "num", sort_key="contents_event_param2"),
            # Sorts by the number; the cell adds the eConnectUiType name.
            Column(cols["opensWindow"], sort_key=_CONNECT_UI_SORT_KEY),
            Column(cols["buffs"], sort_key="buff_count"),
            Column(cols["lightstoneSets"], sort_key="lightstone_set_count"),
        ]
        if self.has_back_part:
            return columns
        return [column for column in columns if column.sort_key not in _BACK_PART_SORT_KEYS]

    def sortable_fields(self) -> tuple[str, ...]:
        return sort_keys(self._columns())

    def companions(self, entry: PazEntry) -> list[str]:
        # The jewel group table is optional: without it crystal groups show as numbers.
        return sibling_paths(entry, [_OFFSET_FILE, JEWEL_GROUP_FILE])

    def parsed_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        """The parser's records, one per item."""
        offset_raw = companions.get(_OFFSET_FILE)
        if offset_raw is None:
            raise ValueError(f"{_OFFSET_FILE} companion not found.")
        return parse_itemenchant_records(data, offset_raw)

    def get_records(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
    ) -> list[dict]:
        values = load_handler_strings(self.lang, LANG_DIR)["values"]
        records = self.parsed_records(data, companions)
        # About 150 masks and 40 slots cover all items, so each label is built once.
        classes = {mask: classes_label(mask, values) for mask in {record["class_mask"] for record in records}}
        slots = {slot: slot_label(slot) for slot in {record["equip_slot"] for record in records}}
        weapon_types = weapon_type_names(records)
        groups = jewel_groups(companions.get(JEWEL_GROUP_FILE)) if self.has_back_part else {}
        return [
            {
                **_with_links(
                    record,
                    values,
                    classes[record["class_mask"]],
                    _slot_text(record, slots),
                    weapon_types.get(record["equip_type"], ""),
                ),
                **self._back_part_values(record, groups, values),
            }
            for record in records
        ]

    def _back_part_values(self, record: dict, groups: dict[int, JewelGroup], values: dict[str, str]) -> dict:
        if not self.has_back_part:
            return {}
        return {
            **_back_part_fields(record),
            "crystal_group_label": crystal_group_label(record["crystal_group"], groups, values),
        }

    def _back_part_cells(self, record: dict, field: str) -> list[str]:
        """The cell of a text field after the Message Tail, in a list that is empty without that part."""
        return [e(record[field] or _EMPTY)] if self.has_back_part else []

    def render_records_page(
        self,
        records: list[dict],
        page: int,
        page_size: int,
    ) -> str:
        start = page * page_size
        slice_ = records[start : start + page_size]
        enhanceable = sum(1 for record in records if record["max_enchant_level"])
        meta = handler_text(self.lang, LANG_DIR, "meta.count", count=len(records), enhanceable=enhanceable)

        with_icon = sum(1 for record in records if record["icon_path"])
        if with_icon:
            meta += handler_text(self.lang, LANG_DIR, "meta.withIcon", with_icon=with_icon)

        rows = [
            [
                e(record["item_id"]),
                icon_cell(record["icon_path"]) if record["icon_path"] else _EMPTY,
                pa_cell(record, "item_name") if record["item_name"] else e(record["item_id"]),
                pa_line_cell(record, "description"),
                e(record["max_enchant_level"]),
                _optional_cell(record["enchant_key"]),
                _optional_cell(record["enhancement_type"]),
                *self._back_part_cells(record, "enchant_difficulty_text"),
                e(record["slot"] or _EMPTY),
                e(record["weapon_type"] or _EMPTY),
                *self._back_part_cells(record, "crystal_group_label"),
                _level_cell(record),
                e(record["classes"] or _EMPTY),
                e(record["binding"] or _EMPTY),
                _optional_cell(record["max_durability"]),
                _optional_cell(record["repair_endurance_count"]),
                e(f"{weight_lt(record['weight']):,}"),
                flag_cell(record["stackable"]),
                flag_cell(record["do_apply_directly"]),
                e(record["time_limit"] or _EMPTY),
                e(f"{record['buy_price']:,}"),
                e(f"{record['sell_price']:,}"),
                e(f"{record['repair_price']:,}"),
                flag_cell(record["marketable"]),
                flag_cell(record["family_inventory"]),
                e(record["trade"] or _EMPTY),
                flag_cell(record["dyeable"]),
                _optional_cell(record["character_id"]),
                e(record["character_name"] or _EMPTY),
                e(record["contents_event"] or _EMPTY),
                _contents_event_param1_cell(record),
                _optional_cell(record["contents_event_param2"]),
                *self._back_part_cells(record, "connect_ui_text"),
                buff_list_cell(record["buff_ids"], _LIST_PREVIEW_ITEMS) or _EMPTY,
                pa_list_cell(record[pa_key("lightstone_sets")], _LIST_PREVIEW_ITEMS),
            ]
            for record in slice_
        ]
        return table(meta, self._columns(), rows)
