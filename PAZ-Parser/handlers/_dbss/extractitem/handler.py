"""extractitem.dbss preview handler: Extract Reform Stone rows in file order."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from bdo_models import PazEntry

from _common.html import Column, e
from _common.item_key import item_key_list_cell, item_key_text
from _common.offset_table import OffsetColumn, OffsetTableHandler, offset_column, offset_records, size_column
from _common.pabr_offset import parse_bare_u32_offset_rows
from _common.row_table import RowTableHandler
from _dbss.itemimprovement.parser import (
    FILE_NAME as REFORM_FILE,
    SOURCE_FILE as STONE_FILE,
    SOURCE_OFFSET_FILE as STONE_INDEX_FILE,
)
from .parser import FILE_NAME, parse_extractitem_records
from .reform_group import ReformGroupLookup, reform_group_lookup


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
# The four item slots of a row: the ID field and the name field added for search and sort.
_ITEM_FIELDS = (
    ("item_id", "item_name"),
    ("need_item_id", "need_item_name"),
    ("result_item_id", "result_item_name"),
    ("result_material_id", "result_material_name"),
)


def extract_item_offset_handler() -> OffsetTableHandler:
    return OffsetTableHandler(
        _LANG_DIR,
        [
            OffsetColumn("item_id", "itemId"),
            offset_column("offset", "dataOffset"),
            size_column("size", "size"),
        ],
        offset_records(parse_bare_u32_offset_rows, "item_id"),
    )


def _display_record(record: dict, reform_group: ReformGroupLookup) -> dict:
    """The row plus each slot's item name (the ID when it has none), for
    search and sort, and the reform group it undoes (None sorts last, as the
    dash of a row without one)."""
    return {
        **record,
        **{name_field: item_key_text(record[id_field]) for id_field, name_field in _ITEM_FIELDS},
        "reform_group": reform_group(record),
    }


def _item_cell(item_id: int) -> str:
    """The item with its icon and grade colour."""
    return item_key_list_cell([item_id], 1)


class ExtractItemHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["itemId"], "num", sort_key="item_id"),
            Column(labels["item"], sort_key="item_name"),
            Column(labels["needItem"], sort_key="need_item_name"),
            Column(labels["resultItem"], sort_key="result_item_name"),
            Column(labels["resultMaterial"], sort_key="result_material_name"),
            Column(labels["reformGroup"], "num", sort_key="reform_group"),
        ]

    def companions(self, entry: PazEntry) -> list[str]:
        folder = entry.internal_path.rsplit("/", 1)[0]
        return [f"{folder}/{name}" for name in (REFORM_FILE, STONE_FILE, STONE_INDEX_FILE)]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        reform_group = reform_group_lookup(
            companions.get(REFORM_FILE), companions.get(STONE_FILE), companions.get(STONE_INDEX_FILE)
        )
        return [_display_record(record, reform_group) for record in parse_extractitem_records(data)]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record["item_id"]),
            *(_item_cell(record[id_field]) for id_field, _ in _ITEM_FIELDS),
            e(record["reform_group"]) if record["reform_group"] is not None else _EMPTY,
        ]
