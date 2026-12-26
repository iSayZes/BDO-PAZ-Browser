"""specialemployeeinfostaticstatus.dbss preview handler: the special sailors hired with an item."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from bdo_models import PazEntry

from _common.character import character_name
from _common.character_link import (
    character_key_cell,
    character_row_ids,
    characterstatic_offset_companion,
    has_character_row,
)
from _common.html import Column, e
from _common.item_key import item_count_list_cell, item_count_text
from _common.loc import loc_lookup
from _common.offset_table import OffsetTableHandler, keyed_offset_handler
from _common.pa_text import pa_fields, pa_line_cell
from _common.rate import rate_percent
from _common.row_table import RowTableHandler
from .parser import (
    FILE_NAME,
    KEY_FIELD,
    parse_specialemployeeinfostaticstatus_records,
    parse_specialemployeeinfostaticstatusoffset_rows,
)


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
# The lines of the special sailors: str_id1 is the category, str_id2 the type.
_LOC_SAILOR_LINE = 73
# str_id3 of every type 73 text.
_LOC_GROUP = 12
_SUCCESS_ID4 = 0
_FAIL_ID4 = 1


def special_employee_info_offset_handler() -> OffsetTableHandler:
    return keyed_offset_handler(_LANG_DIR, parse_specialemployeeinfostaticstatusoffset_rows, KEY_FIELD, "type")


def _line_fields(record: dict) -> dict[str, str]:
    """`employ_success_word` and `employ_fail_word` in the loaded LOC language, else the inline Korean, with tagged copies."""

    def line(str_id4: int, korean: str) -> str:
        return loc_lookup(_LOC_SAILOR_LINE, record["category"], record["type"], _LOC_GROUP, str_id4).strip() or korean

    return {
        **pa_fields("employ_success_word", line(_SUCCESS_ID4, record["employ_success_word_kr"])),
        **pa_fields("employ_fail_word", line(_FAIL_ID4, record["employ_fail_word_kr"])),
    }


class SpecialEmployeeInfoHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["type"], "num", sort_key="type"),
            Column(labels["category"], "num", sort_key="category"),
            Column(labels["characterKey"], "num", sort_key="character_key"),
            Column(labels["name"], sort_key="character_name"),
            Column(labels["needItem"], sort_key="need_item"),
            Column(labels["successRate"], "num", sort_key="employ_success_rate"),
            Column(labels["successWord"], sort_key="employ_success_word"),
            Column(labels["failWord"], sort_key="employ_fail_word"),
        ]

    def companions(self, entry: PazEntry) -> list[str]:
        return [characterstatic_offset_companion(entry.internal_path)]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        row_ids = character_row_ids(companions)
        return [
            {
                **record,
                "character_name": character_name(record["character_key"]),
                "has_character_row": has_character_row(row_ids, record["character_key"]),
                "need_item": item_count_text(record["need_item_key"], record["need_item_count"]),
                **_line_fields(record),
            }
            for record in parse_specialemployeeinfostaticstatus_records(data)
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record["type"]),
            e(record["category"]),
            character_key_cell(record["character_key"], record["has_character_row"]),
            e(record["character_name"] or _EMPTY),
            item_count_list_cell([(record["need_item_key"], record["need_item_count"])]),
            e(rate_percent(record["employ_success_rate"])),
            pa_line_cell(record, "employ_success_word"),
            pa_line_cell(record, "employ_fail_word"),
        ]
