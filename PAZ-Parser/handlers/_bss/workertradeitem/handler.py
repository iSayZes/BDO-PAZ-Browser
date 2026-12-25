"""workertradeitem.bss preview handler: the goods of the worker trade company with price and weight."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e, icon_cell
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, KEY_FIELD, parse_workertradeitem_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"


class WorkerTradeItemBssHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["tradeItemKey"], "num", sort_key=KEY_FIELD),
            Column(labels["icon"], sort_key="icon_path"),
            Column(labels["name"], sort_key="name_kr"),
            Column(labels["standardPrice"], "num", sort_key="standard_price"),
            Column(labels["weight"], "num", sort_key="weight"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return parse_workertradeitem_records(data)

    def cells(self, record: dict) -> list[str]:
        return [
            e(record[KEY_FIELD]),
            icon_cell(record["icon_path"]),
            e(record["name_kr"] or _EMPTY),
            e(f"{record['standard_price']:,}"),
            e(record["weight"]),
        ]
