"""findpartymaincategory.dbss and findpartysubcategory.dbss preview handlers: the party finder's categories."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e
from _common.offset_table import OffsetTableHandler, keyed_offset_handler
from _common.row_table import RowTableHandler
from .parser import KEY_FIELD, NAME_FIELD, parse_findparty_offset_rows, parse_findparty_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"


def find_party_category_offset_handler() -> OffsetTableHandler:
    return keyed_offset_handler(_LANG_DIR, parse_findparty_offset_rows, KEY_FIELD, "categoryKey")


class FindPartyCategoryHandler(RowTableHandler):
    """The names are Korean only: no LOC type holds them."""

    lang_dir = _LANG_DIR

    def __init__(self, file_name: str) -> None:
        self.file_name = file_name

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["categoryKey"], "num", sort_key=KEY_FIELD),
            Column(labels["name"], sort_key=NAME_FIELD),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return parse_findparty_records(data, self.file_name)

    def cells(self, record: dict) -> list[str]:
        return [e(record[KEY_FIELD]), e(record[NAME_FIELD] or _EMPTY)]
