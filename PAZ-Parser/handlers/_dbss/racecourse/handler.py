"""racecourse.dbss preview handler: the start, destination and nodes of each horse race course."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from pathlib import Path

from _common.html import Column, e, html_list_cell
from _common.node import full_node_name
from _common.offset_table import OffsetTableHandler, keyed_offset_handler
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, KEY_FIELD, parse_racecourse_records, parse_racecourseoffset_rows


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
_LIST_SEPARATOR = ", "


def race_course_offset_handler() -> OffsetTableHandler:
    return keyed_offset_handler(_LANG_DIR, parse_racecourseoffset_rows, KEY_FIELD, "courseKey")


def _position_text(position: Sequence[float]) -> str:
    return _LIST_SEPARATOR.join(f"{value:.0f}" for value in position)


class RaceCourseHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["courseKey"], "num", sort_key=KEY_FIELD),
            Column(labels["start"]),
            Column(labels["destination"]),
            Column(labels["nodes"]),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return [
            {**record, "node_texts": [f"{key} {full_node_name(key)}".rstrip() for key in record["nodes"]]}
            for record in parse_racecourse_records(data)
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record[KEY_FIELD]),
            e(_position_text(record["start_position"])),
            e(_position_text(record["destination_position"])),
            html_list_cell([e(text) for text in record["node_texts"]]) or _EMPTY,
        ]
