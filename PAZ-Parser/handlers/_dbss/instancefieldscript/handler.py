"""instancefieldscript.dbss preview handler: the stages of each instance field."""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e, flag_cell
from _common.inline_text import decode_inline_text
from _common.knowledge import knowledge_name
from _common.offset_table import OffsetColumn, OffsetTableHandler, offset_column, size_column
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, parse_instancefieldscript_records, parse_instancefieldscriptoffset_rows


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
_LIST_SEPARATOR = ", "


def instance_field_script_offset_handler() -> OffsetTableHandler:
    return OffsetTableHandler(
        _LANG_DIR,
        [
            OffsetColumn("instance_type", "instanceType"),
            OffsetColumn("instance_mode", "instanceMode"),
            OffsetColumn("instance_field_type_index", "stage"),
            offset_column("data_offset", "dataOffset"),
            size_column("data_size", "size"),
        ],
        parse_instancefieldscriptoffset_rows,
    )


def _knowledge_text(keys: list[int] | None) -> str | None:
    """`9812 <name>` per knowledge key, None for a layout without the list or an empty list."""
    return _LIST_SEPARATOR.join(f"{key} {knowledge_name(key)}".rstrip() for key in keys or ()) or None


class InstanceFieldScriptHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["instanceType"], "num", sort_key="instance_type"),
            Column(labels["instanceMode"], "num", sort_key="instance_mode"),
            Column(labels["stage"], "num", sort_key="instance_field_type_index"),
            Column(labels["name"], sort_key="ui_name_kr"),
            Column(labels["shortName"], sort_key="ui_simple_name_kr"),
            Column(labels["energyCost"], "num", sort_key="need_life_point"),
            Column(labels["knowledge"], sort_key="knowledge_text"),
            Column(labels["open"], sort_key="is_not_open"),
            Column(labels["directEntry"], sort_key="is_not_direct_enter"),
            Column(labels["coupon"], "num", sort_key="need_coupon_for_enter"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return [
            {
                **record,
                "ui_name_kr": decode_inline_text(record["ui_name_kr"]),
                "ui_simple_name_kr": decode_inline_text(record["ui_simple_name_kr"]),
                "knowledge_text": _knowledge_text(record["need_knowledge_for_clear"]),
            }
            for record in parse_instancefieldscript_records(data)
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record["instance_type"]),
            e(record["instance_mode"]),
            e(record["instance_field_type_index"]),
            e(record["ui_name_kr"] or _EMPTY),
            e(record["ui_simple_name_kr"] or _EMPTY),
            e(record["need_life_point"]),
            e(record["knowledge_text"] or _EMPTY),
            flag_cell(not record["is_not_open"]),
            flag_cell(not record["is_not_direct_enter"]),
            e(record["need_coupon_for_enter"]),
        ]
