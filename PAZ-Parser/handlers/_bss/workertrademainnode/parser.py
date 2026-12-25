"""`workertrademainnode.bss`: what each trade city pays and asks for the trade goods.

    node: u32 waypoint_key | u32 waypoint_key_dup | u32 item_count | item_count x item (24 bytes)
    item: u32 trade_item_key | u32 trade_item_key_dup | i64 buy_price_from_system
          | i64 sell_price_to_system

The item keys are those of `workertradeitem.bss`. The framing of both layouts
is in `_bss/workertrade/rows.py`. Full layout in
docs/file-formats/bss/workertrademainnode_bss.md.
"""

from __future__ import annotations

import struct

from _bss.workertrade.rows import WorkerTradeReader, read_worker_trade_rows
from _common.counted_rows import read_counted_structs


FILE_NAME = "workertrademainnode.bss"
KEY_FIELD = "waypoint_key"

_NODE_HEAD = struct.Struct("<II")
_ITEM = struct.Struct("<IIqq")
_ITEM_FIELDS = ("trade_item_key", "trade_item_key_dup", "buy_price_from_system", "sell_price_to_system")


def _read_node(reader: WorkerTradeReader) -> list[dict]:
    """One record per item of the node, each with the node's key."""
    waypoint_key, waypoint_key_dup = reader.unpack(_NODE_HEAD)
    items = read_counted_structs(reader, _ITEM, _ITEM_FIELDS, f"{FILE_NAME} item")
    return [{KEY_FIELD: waypoint_key, "waypoint_key_dup": waypoint_key_dup, **item} for item in items]


def parse_workertrademainnode_records(data: bytes) -> list[dict]:
    """One record per node and item, in file order.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    nodes = read_worker_trade_rows(data, FILE_NAME, _read_node)
    return [record for node in nodes for record in node]
