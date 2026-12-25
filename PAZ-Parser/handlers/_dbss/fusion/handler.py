"""fusion.dbss preview handler: the items a campfire fusion takes and the item it gives."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e, icon_html_label_cell
from _common.icon_index import IconKind, icon_path
from _common.item_key import item_name_tagged
from _common.offset_table import OffsetColumn, OffsetTableHandler, offset_column, size_column
from _common.pa_text import pa_cell, pa_fields
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, GROUP_FIELD, KEY_FIELD, parse_fusion_records, parse_fusionoffset_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"


def fusion_offset_handler() -> OffsetTableHandler:
    return OffsetTableHandler(
        _LANG_DIR,
        [
            OffsetColumn(KEY_FIELD, "itemId"),
            OffsetColumn(GROUP_FIELD, "fusionGroup"),
            offset_column("data_offset", "dataOffset"),
            size_column("data_size", "size"),
        ],
        parse_fusionoffset_records,
    )


def _item_label(item_id: int) -> str:
    """The item's name in its grade colour, its bare ID without one, or '' for no item."""
    return (item_name_tagged(item_id) or str(item_id)) if item_id else ""


class FusionHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["itemId"], "num", sort_key=KEY_FIELD),
            Column(labels["item"], sort_key="item_name"),
            Column(labels["fusionGroup"], "num", sort_key=GROUP_FIELD),
            Column(labels["resultItem"], sort_key="result_item_name"),
            Column(labels["resultNeedPoint"], "num", sort_key="result_need_point"),
            Column(labels["applyItem"], sort_key="apply_item_name"),
            Column(labels["applyPoint"], "num", sort_key="apply_point"),
            Column(labels["incinerationHandler"], sort_key="incineration_handler"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return [
            {
                **record,
                **pa_fields("item_name", _item_label(record[KEY_FIELD])),
                **pa_fields("result_item_name", _item_label(record["result_item_key"])),
                **pa_fields("apply_item_name", _item_label(record["apply_item_key"])),
            }
            for record in parse_fusion_records(data)
        ]

    def _item_cell(self, record: dict, item_id: int, field: str) -> str:
        return icon_html_label_cell(icon_path(IconKind.ITEM, item_id), pa_cell(record, field)) if item_id else _EMPTY

    def cells(self, record: dict) -> list[str]:
        return [
            e(record[KEY_FIELD]),
            self._item_cell(record, record[KEY_FIELD], "item_name"),
            e(record[GROUP_FIELD]),
            self._item_cell(record, record["result_item_key"], "result_item_name"),
            e(record["result_need_point"] or _EMPTY),
            self._item_cell(record, record["apply_item_key"], "apply_item_name"),
            e(record["apply_point"] or _EMPTY),
            e(record["incineration_handler"] or _EMPTY),
        ]
