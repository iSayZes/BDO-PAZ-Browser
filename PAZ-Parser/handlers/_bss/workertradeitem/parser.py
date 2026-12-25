"""`workertradeitem.bss`: the goods of the worker trade company.

    row: u32 trade_item_key | text name | i64 standard_price | u32 trade_item_key_dup
         | text icon_path | u32 weight

The framing of both layouts and how each stores a text is in
`_bss/workertrade/rows.py`. Full layout in docs/file-formats/bss/workertradeitem_bss.md.
"""

from __future__ import annotations

import struct

from _bss.workertrade.rows import WorkerTradeReader, read_worker_trade_rows


FILE_NAME = "workertradeitem.bss"
KEY_FIELD = "trade_item_key"

_U32 = struct.Struct("<I")
_PRICE = struct.Struct("<qI")


def _read_row(reader: WorkerTradeReader) -> dict:
    (trade_item_key,) = reader.unpack(_U32)
    name_kr = reader.label_text()
    standard_price, trade_item_key_dup = reader.unpack(_PRICE)
    icon_path = reader.label_text()
    (weight,) = reader.unpack(_U32)
    return {
        KEY_FIELD: trade_item_key,
        "name_kr": name_kr,
        "standard_price": standard_price,
        "trade_item_key_dup": trade_item_key_dup,
        "icon_path": icon_path,
        "weight": weight,
    }


def parse_workertradeitem_records(data: bytes) -> list[dict]:
    """Every row in file order, with its Korean name and icon path.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return read_worker_trade_rows(data, FILE_NAME, _read_row)


def trade_item_names(data: bytes | None) -> dict[int, str]:
    """The Korean name of each trade item key, or nothing without the file."""
    if data is None:
        return {}
    return {record[KEY_FIELD]: record["name_kr"] for record in parse_workertradeitem_records(data)}
