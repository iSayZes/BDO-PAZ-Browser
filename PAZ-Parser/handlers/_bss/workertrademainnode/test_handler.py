"""The trade prices of each city in both layouts, on small built files."""

from __future__ import annotations

import struct

import pytest

from _bss.workertradeitem.parser import FILE_NAME as ITEM_FILE
from _common.row_table import ERROR_FIELD
from tests.table_builders import (
    binary_entry,
    counted_file,
    file_html,
    file_records,
    pabr_file,
    registered_handler,
    str16,
)
from .parser import FILE_NAME, parse_workertrademainnode_records


_ITEM_NAME = "\uc721\ud3ec"


def _node(key: int, items: list[tuple[int, int, int]]) -> bytes:
    rows = b"".join(struct.pack("<IIqq", item, item, buy, sell) for item, buy, sell in items)
    return struct.pack("<III", key, key, len(items)) + rows


_BODY = counted_file((_node(1101, [(1, 30, 30), (2, 170, 1527)]), _node(1301, [(1, 45, 90)])))
_DATA = pabr_file(_BODY)
# Layout 1 is the same rows with no PABR framing.
_BARE_DATA = _BODY
_ITEM_DATA = counted_file(
    [struct.pack("<I", 1) + str16(_ITEM_NAME) + struct.pack("<qI", 30, 1) + str16("a.dds") + struct.pack("<I", 2)]
)


@pytest.mark.parametrize("data", [_DATA, _BARE_DATA], ids=["Layout 2", "Layout 1"])
def test_each_node_gives_one_record_per_item(data: bytes) -> None:
    records = parse_workertrademainnode_records(data)
    assert [(record["waypoint_key"], record["trade_item_key"]) for record in records] == [(1101, 1), (1101, 2), (1301, 1)]
    assert records[1] == {
        "waypoint_key": 1101,
        "waypoint_key_dup": 1101,
        "trade_item_key": 2,
        "trade_item_key_dup": 2,
        "buy_price_from_system": 170,
        "sell_price_to_system": 1527,
    }


def test_an_item_takes_its_name_from_the_item_table() -> None:
    (item_path,) = registered_handler(FILE_NAME).companions(binary_entry(FILE_NAME))
    records = file_records(FILE_NAME, _DATA, {ITEM_FILE: _ITEM_DATA})
    html = file_html(FILE_NAME, records)

    assert item_path == f"gamecommondata/binary/{ITEM_FILE}"
    assert [record["trade_item_name"] for record in records] == [_ITEM_NAME, "", _ITEM_NAME]
    assert "3 trade item prices" in html and "1,527" in html


@pytest.mark.parametrize("data", [_DATA[:-1], _BARE_DATA[:-1], _BARE_DATA + b"\x00", b""])
def test_a_file_of_another_length_gives_the_error_record(data: bytes) -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_workertrademainnode_records(data)
    (record,) = file_records(FILE_NAME, data)
    assert f"{FILE_NAME} could not be parsed" in record[ERROR_FIELD]
