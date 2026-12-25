"""`workertradecompany.bss`, which the live client no longer ships, on small built files."""

from __future__ import annotations

import struct
from pathlib import Path

import pytest

from _common.lang import load_handler_strings
from tests.table_builders import file_html, file_records, pabr_file
from .workertrade_tables import WORKER_TRADE_TABLES


_LANG_DIR = Path(__file__).parent / "lang"
(_COMPANY,) = WORKER_TRADE_TABLES
_VALUES = (500, 42000, 700, 500, 1800, 100, 62, 1000, 5, 2000, 300, 0.0, 50.0, 50.0, 1000, 100_000, 110_000, 55, 8)
_BARE_DATA = struct.pack("<5q2Iq3I3f5I", *_VALUES)
_DATA = pabr_file(_BARE_DATA)


@pytest.mark.parametrize("data", [_DATA, _BARE_DATA], ids=["Layout 2", "Layout 1"])
def test_both_layouts_read_the_same_values(data: bytes) -> None:
    (record,) = file_records(_COMPANY.file_name, data)
    assert record["porter_price_dup"] == record["porter_price"] == 500
    assert (record["exchange_rate"], record["coin_exchange_rate"], record["trader_price"]) == (100, 62, 1000)
    assert (record["trader_min_speed"], record["trader_max_speed"], record["trader_default_speed"]) == (5, 2000, 300)
    assert (record["trader_default_luck"], record["worker_increase_speed"]) == (50.0, 8)


def test_the_page_shows_luck_and_defense_as_percent() -> None:
    html = file_html(_COMPANY.file_name, file_records(_COMPANY.file_name, _DATA))
    assert "42000" in html and "10%" in html and "11%" in html


def test_every_shown_field_has_a_label() -> None:
    labels = load_handler_strings("en", _LANG_DIR)
    assert _COMPANY.count_key in labels["meta"]
    assert all(field.column in labels["columns"] for field in _COMPANY.shown_fields if field.column is not None)


@pytest.mark.parametrize("data", [_DATA[:-1], _BARE_DATA[:-1], _BARE_DATA + b"\x00", b""], ids=["cut", "cut Layout 1", "extra byte", "empty"])
def test_a_file_of_another_length_fails(data: bytes) -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        file_records(_COMPANY.file_name, data)
