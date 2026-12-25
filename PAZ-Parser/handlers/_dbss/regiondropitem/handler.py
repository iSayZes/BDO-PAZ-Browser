"""regiondropitem.dbss preview handler: the items that drop in each region and the AP the region needs."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e, text_list_cell
from _common.item_key import item_key_list_cell, item_name
from _common.offset_table import OffsetTableHandler, keyed_offset_handler
from _common.row_table import RowTableHandler
from _common.town import town_name
from .parser import FILE_NAME, KEY_FIELD, parse_regiondropitem_records, parse_regiondropitemoffset_rows


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
_REGIONS_SHOWN = 4
_ITEMS_SHOWN = 8


def region_drop_item_offset_handler() -> OffsetTableHandler:
    return keyed_offset_handler(_LANG_DIR, parse_regiondropitemoffset_rows, KEY_FIELD, "regionKey")


class RegionDropItemHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["regionKey"], "num", sort_key=KEY_FIELD),
            Column(labels["index"], "num", sort_key="index"),
            # List columns: they would only sort by their string form.
            Column(labels["regions"]),
            Column(labels["items"]),
            Column(labels["itemCount"], "num", sort_key="item_count"),
            Column(labels["needAttackPoint"], "num", sort_key="need_attack_point"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return [
            {
                **record,
                "region_names": [town_name(key) or str(key) for key in record["region_keys"]],
                "item_names": [item_name(key) or str(key) for key in record["item_keys"]],
            }
            for record in parse_regiondropitem_records(data)
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record[KEY_FIELD]),
            e(record["index"]),
            text_list_cell(record["region_names"], _REGIONS_SHOWN) or _EMPTY,
            item_key_list_cell(record["item_keys"], _ITEMS_SHOWN) or _EMPTY,
            e(record["item_count"]),
            e(record["need_attack_point"]),
        ]
