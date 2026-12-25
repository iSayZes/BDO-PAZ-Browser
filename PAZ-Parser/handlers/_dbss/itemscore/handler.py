"""itemscore.dbss preview handler: the items that add Shadow Arena rank points."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e
from _common.item_key import item_name, split_item_key
from _common.offset_table import OffsetTableHandler, keyed_offset_handler
from _common.pabr_offset import parse_bare_u32_offset_rows
from _common.rate import rate_percent
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, KEY_FIELD, parse_itemscore_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"


def item_score_offset_handler() -> OffsetTableHandler:
    return keyed_offset_handler(_LANG_DIR, parse_bare_u32_offset_rows, KEY_FIELD, "itemId")


class ItemScoreHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["itemId"], "num", sort_key=KEY_FIELD),
            Column(labels["item"], sort_key="item_name"),
            Column(labels["rankPoints"], "num", sort_key="add_rank_point"),
            Column(labels["rankPointRate"], "num", sort_key="add_rank_point_rate"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return [
            {**record, "item_name": item_name(split_item_key(record[KEY_FIELD])[0])}
            for record in parse_itemscore_records(data)
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record[KEY_FIELD]),
            e(record["item_name"] or _EMPTY),
            e(f"{record['add_rank_point']:,}"),
            e(rate_percent(record["add_rank_point_rate"])),
        ]
