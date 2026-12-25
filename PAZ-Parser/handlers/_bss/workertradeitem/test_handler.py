"""The worker trade goods in both layouts, on small built files."""

from __future__ import annotations

import struct

import pytest

from _common.row_table import ERROR_FIELD
from tests.table_builders import counted_file, file_html, file_records, pabr_file, str16
from .parser import FILE_NAME, parse_workertradeitem_records, trade_item_names


_ICON = "New_Icon/10_WokerTradeItem/001.dds"
_STRINGS = ("\uc721\ud3ec", _ICON, "\ube44\ub2e8")
_ROW = struct.Struct("<IIqIII")
_DATA = pabr_file(counted_file((_ROW.pack(1, 0, 30, 1, 1, 2), _ROW.pack(9, 2, 1230, 9, 1, 10))), _STRINGS)


def _inline_row(key: int, name: str, price: int, weight: int) -> bytes:
    return struct.pack("<I", key) + str16(name) + struct.pack("<qI", price, key) + str16(_ICON) + struct.pack("<I", weight)


# Layout 1: the same rows with inline texts and no PABR framing.
_BARE_DATA = counted_file((_inline_row(1, _STRINGS[0], 30, 2), _inline_row(9, _STRINGS[2], 1230, 10)))


def test_rows_hold_their_name_icon_price_and_weight() -> None:
    first, second = parse_workertradeitem_records(_DATA)
    assert first == {
        "trade_item_key": 1,
        "name_kr": _STRINGS[0],
        "standard_price": 30,
        "trade_item_key_dup": 1,
        "icon_path": _ICON,
        "weight": 2,
    }
    assert (second["trade_item_key"], second["standard_price"], second["weight"]) == (9, 1230, 10)


def test_layout_1_reads_the_same_rows_from_inline_texts() -> None:
    assert parse_workertradeitem_records(_BARE_DATA) == parse_workertradeitem_records(_DATA)


def test_names_are_empty_without_the_file() -> None:
    assert trade_item_names(_DATA) == {1: _STRINGS[0], 9: _STRINGS[2]}
    assert trade_item_names(None) == {}


def test_the_page_shows_the_price_with_separators() -> None:
    html = file_html(FILE_NAME, file_records(FILE_NAME, _DATA))
    assert "2 trade items" in html and "1,230" in html and _STRINGS[2] in html


@pytest.mark.parametrize("data", [_DATA[:-1], _BARE_DATA[:-1], _BARE_DATA + b"\x00", b""])
def test_a_file_of_another_length_gives_the_error_record(data: bytes) -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_workertradeitem_records(data)
    (record,) = file_records(FILE_NAME, data)
    assert f"{FILE_NAME} could not be parsed" in record[ERROR_FIELD]
