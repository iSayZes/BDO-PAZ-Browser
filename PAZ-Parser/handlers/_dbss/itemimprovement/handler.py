from __future__ import annotations

from collections import defaultdict
from collections.abc import Mapping
from pathlib import Path

from bdo_models import PazEntry

from _common.html import Column, e, flag_cell, icon_cell
from _common.icon_index import IconKind, icon_path
from _common.item_key import item_key_list_cell, item_key_text, item_name_tagged
from _common.offset_table import OffsetColumn, OffsetTableHandler, offset_column, offset_records, size_column
from _common.pa_text import pa_cell, pa_fields
from _common.pabr_offset import parse_bare_u32_offset_rows
from _common.row_table import RowTableHandler
from .parser import (
    FILE_NAME,
    OFFSET_FILE,
    SOURCE_FILE,
    SOURCE_OFFSET_FILE,
    parse_itemimprovement_records,
    parse_itemimprovementsource_records,
)


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
_LIST_PREVIEW_ITEMS = 4


def _offset_handler(key_field: str, key_label: str) -> OffsetTableHandler:
    return OffsetTableHandler(
        _LANG_DIR,
        [
            OffsetColumn(key_field, key_label),
            offset_column("offset", "dataOffset"),
            size_column("size", "size"),
        ],
        offset_records(parse_bare_u32_offset_rows, key_field),
    )


def item_improvement_offset_handler() -> OffsetTableHandler:
    return _offset_handler("key", "key")


def item_improvement_source_offset_handler() -> OffsetTableHandler:
    return _offset_handler("item_id", "itemId")


def _stones_by_group(source_data: bytes | None, source_index: bytes | None) -> dict[int, list[int]]:
    """Stone item IDs per reform group; empty without the stone file."""
    stones: dict[int, list[int]] = defaultdict(list)
    if source_data is not None:
        for stone in parse_itemimprovementsource_records(source_data, source_index):
            if stone["item_id"] is not None:
                stones[stone["group"]].append(stone["item_id"])
    return stones


def _gear_record(record: dict, stones: dict[int, list[int]]) -> dict:
    result_id, input_id = record["result_id"], record["input_id"]
    stone_ids = stones.get(record["group"], [])
    return {
        **record,
        # None sorts last, as the dash of a record without a result.
        "result": item_key_text(result_id) if result_id is not None else None,
        "input": item_key_text(input_id) if input_id is not None else None,
        "stone_ids": stone_ids,
        "stones": [item_key_text(stone_id) for stone_id in stone_ids],
    }


class ItemImprovementHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["key"], "num", sort_key="key"),
            Column(labels["result"], sort_key="result"),
            Column(labels["input"], sort_key="input"),
            Column(labels["group"], "num", sort_key="group"),
            # A list column: it would only sort by its string form.
            Column(labels["stones"]),
        ]

    def companions(self, entry: PazEntry) -> list[str]:
        folder = entry.internal_path.rsplit("/", 1)[0]
        return [f"{folder}/{name}" for name in (SOURCE_FILE, OFFSET_FILE, SOURCE_OFFSET_FILE)]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        stones = _stones_by_group(companions.get(SOURCE_FILE), companions.get(SOURCE_OFFSET_FILE))
        records = parse_itemimprovement_records(data, companions.get(OFFSET_FILE))
        return [_gear_record(record, stones) for record in records]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record["key"]) if record["key"] is not None else _EMPTY,
            item_key_list_cell([record["result_id"]], 1) if record["result_id"] is not None else _EMPTY,
            item_key_list_cell([record["input_id"]], 1) if record["input_id"] is not None else _EMPTY,
            e(record["group"]),
            item_key_list_cell(record["stone_ids"], _LIST_PREVIEW_ITEMS) or _EMPTY,
        ]


def _stone_fields(item_id: int | None) -> dict[str, str]:
    """The name and icon of a stone, both '' for a record whose item is not known."""
    if item_id is None:
        return {**pa_fields("item_name", ""), "icon_path": ""}
    return {**pa_fields("item_name", item_name_tagged(item_id)), "icon_path": icon_path(IconKind.ITEM, item_id)}


def _item_id_cell(item_id: int | None) -> str:
    return _EMPTY if item_id is None else e(item_id)


class ItemImprovementSourceHandler(RowTableHandler):
    file_name = SOURCE_FILE
    lang_dir = _LANG_DIR
    count_key = "meta.stones"

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["itemId"], "num", sort_key="item_id"),
            Column(labels["icon"], sort_key="icon_path"),
            Column(labels["stone"], sort_key="item_name"),
            Column(labels["category"], "num", sort_key="category"),
            Column(labels["group"], "num", sort_key="group"),
            Column(labels["defaultDisplay"], sort_key="is_default_display"),
        ]

    def companions(self, entry: PazEntry) -> list[str]:
        """The index, which names the stones on clients 1280 to 1341."""
        folder = entry.internal_path.rsplit("/", 1)[0]
        return [f"{folder}/{SOURCE_OFFSET_FILE}"]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return [
            {**record, **_stone_fields(record["item_id"])}
            for record in parse_itemimprovementsource_records(data, companions.get(SOURCE_OFFSET_FILE))
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            _item_id_cell(record["item_id"]),
            icon_cell(record["icon_path"]),
            pa_cell(record, "item_name") if record["item_name"] else _item_id_cell(record["item_id"]),
            e(record["category"]),
            e(record["group"]),
            _EMPTY if record["is_default_display"] is None else flag_cell(record["is_default_display"]),
        ]
