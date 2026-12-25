"""fairyfeedenchantfailcount.bss preview handler, also for the `.dbss` form older clients ship."""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from pathlib import Path

from _common.enchant_level import enchant_level_text
from _common.html import Column, e, table
from _common.lang import handler_text, load_handler_strings
from _common.offset_table import OffsetColumn, OffsetTableHandler, offset_column, size_column
from _common.row_table import ERROR_FIELD, RowTableHandler
from .parser import (
    VALUE_FIELDS,
    parse_fairyfeedenchantfailcount_records,
    parse_fairyfeedenchantfailcountoffset_records,
)


_LANG_DIR = Path(__file__).parent / "lang"
_VALUE_LABELS = {
    "feed_value": "feedValue",
    "equip_exp": "equipExp",
    "start_stack": "startStack",
    "end_stack": "endStack",
}


def fairy_feed_enchant_fail_count_offset_handler() -> OffsetTableHandler:
    return OffsetTableHandler(
        _LANG_DIR,
        [
            OffsetColumn("fairy_feed_key", "fairyFeedKey"),
            OffsetColumn("enchant_level", "enchantLevel"),
            offset_column("data_offset", "dataOffset"),
            size_column("data_size", "size"),
        ],
        parse_fairyfeedenchantfailcountoffset_records,
    )


class FairyFeedEnchantFailCountHandler(RowTableHandler):
    """One row per feed key and enhancement level, with the value columns the file's client has."""

    lang_dir = _LANG_DIR

    def __init__(self, file_name: str) -> None:
        self.file_name = file_name

    def columns(self, labels: Mapping[str, str], values: Sequence[str] = VALUE_FIELDS) -> list[Column]:
        return [
            Column(labels["fairyFeedKey"], "num", sort_key="fairy_feed_key"),
            # Sorts by level so TET and PEN keep game order.
            Column(labels["enchantLevel"], sort_key="enchant_level"),
            *(Column(labels[_VALUE_LABELS[field]], "num", sort_key=field) for field in values),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return parse_fairyfeedenchantfailcount_records(data)

    def cells(self, record: dict, values: Sequence[str] = VALUE_FIELDS) -> list[str]:
        return [
            e(record["fairy_feed_key"]),
            e(enchant_level_text(record["enchant_level"]) or record["enchant_level"]),
            *(e(f"{record[field]:,}") for field in values),
        ]

    def render_records_page(
        self,
        records: list[dict],
        page: int,
        page_size: int,
    ) -> str:
        if records and ERROR_FIELD in records[0]:
            return super().render_records_page(records, page, page_size)

        # Every entry of a file has the same fields.
        values = [field for field in VALUE_FIELDS if records and records[0][field] is not None]
        start = page * page_size
        rows = [self.cells(record, values) for record in records[start : start + page_size]]
        key_count = len({record["fairy_feed_key"] for record in records})
        meta = handler_text(self.lang, _LANG_DIR, "meta.count", count=len(records), key_count=key_count)
        return table(meta, self.columns(load_handler_strings(self.lang, _LANG_DIR)["columns"], values), rows)
