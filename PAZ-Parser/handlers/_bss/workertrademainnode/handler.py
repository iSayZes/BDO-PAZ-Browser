"""workertrademainnode.bss preview handler: one row per trade city and trade item with its prices."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from bdo_models import PazEntry

from _bss.workertradeitem.parser import FILE_NAME as ITEM_FILE, trade_item_names
from _common.html import Column, e
from _common.node import node_name
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, KEY_FIELD, parse_workertrademainnode_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"


class WorkerTradeMainNodeBssHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def companions(self, entry: PazEntry) -> list[str]:
        folder = entry.internal_path.rsplit("/", 1)[0]
        return [f"{folder}/{ITEM_FILE}"]

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["nodeKey"], "num", sort_key=KEY_FIELD),
            Column(labels["node"], sort_key="node_name"),
            Column(labels["tradeItemKey"], "num", sort_key="trade_item_key"),
            Column(labels["tradeItem"], sort_key="trade_item_name"),
            Column(labels["buyPrice"], "num", sort_key="buy_price_from_system"),
            Column(labels["sellPrice"], "num", sort_key="sell_price_to_system"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        item_names = trade_item_names(companions.get(ITEM_FILE))
        return [
            {
                **record,
                "node_name": node_name(record[KEY_FIELD]),
                "trade_item_name": item_names.get(record["trade_item_key"], ""),
            }
            for record in parse_workertrademainnode_records(data)
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record[KEY_FIELD]),
            e(record["node_name"] or _EMPTY),
            e(record["trade_item_key"]),
            e(record["trade_item_name"] or _EMPTY),
            e(f"{record['buy_price_from_system']:,}"),
            e(f"{record['sell_price_to_system']:,}"),
        ]
