"""enchantfailcountexpstaticstatus.dbss preview handler, and its offset index."""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e
from _common.offset_table import OffsetTableHandler, keyed_offset_handler
from _common.pabr_offset import parse_bare_u64_offset_rows
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, KEY_FIELD, parse_enchant_fail_count_exp_records


_LANG_DIR = Path(__file__).parent / "lang"


def enchant_fail_count_exp_offset_handler() -> OffsetTableHandler:
    return keyed_offset_handler(_LANG_DIR, parse_bare_u64_offset_rows, KEY_FIELD, "stack")


class EnchantFailCountExpDbssHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return parse_enchant_fail_count_exp_records(data)

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["stack"], "num", sort_key=KEY_FIELD),
            Column(labels["stackExp"], "num", sort_key="stack_exp"),
        ]

    def cells(self, record: dict) -> list[str]:
        return [e(f"{record[KEY_FIELD]:,}"), e(f"{record['stack_exp']:,}")]
