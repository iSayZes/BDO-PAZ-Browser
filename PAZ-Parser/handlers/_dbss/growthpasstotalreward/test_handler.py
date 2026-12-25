"""The Growth Pass total rewards with every reward entry size, on small built files."""

from __future__ import annotations

import struct

import pytest

from _common.row_table import ERROR_FIELD
from tests.table_builders import counted_file, file_html, file_records, pabr_file
from .parser import FILE_NAME, LAYOUTS, RowLayout, parse_growthpasstotalreward_records


_ITEM_REWARD = 3
_ITEM_KEY, _ITEM_COUNT, _SELL_PRICE = 721003, 25, 12_500
# (total_reward_key, total_clear_count)
_STEPS = ((1, 10), (2, 20))


def _reward_entry(size: int) -> bytes:
    """An item reward: u32 type, then the item and its count behind the experience members."""
    head = struct.pack("<I21xIq", _ITEM_REWARD, _ITEM_KEY, _ITEM_COUNT)
    return head.ljust(size, b"\x00")


def _file(layout: RowLayout) -> bytes:
    rewards = struct.pack("<I", 1) + _reward_entry(layout.reward_entry.size) + struct.pack("<IIq", 0, 0, _SELL_PRICE)
    return pabr_file(
        counted_file([struct.pack("<I", key) + rewards + struct.pack("<I", clear_count) for key, clear_count in _STEPS])
    )


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout{layout.number}")
def test_rows_read_in_every_layout(layout: RowLayout) -> None:
    records = parse_growthpasstotalreward_records(_file(layout))
    assert [(record["total_reward_key"], record["total_clear_count"]) for record in records] == list(_STEPS)
    for record in records:
        (reward,) = record["base_rewards"]
        assert (reward["reward_type"], reward["item_key"], reward["item_count"]) == (_ITEM_REWARD, _ITEM_KEY, _ITEM_COUNT)
        assert record["reward_sell_price"] == _SELL_PRICE


def test_the_page_shows_the_steps_and_their_items() -> None:
    html = file_html(FILE_NAME, file_records(FILE_NAME, _file(LAYOUTS[0])))
    assert str(_ITEM_KEY) in html and f"{_SELL_PRICE:,}" in html


@pytest.mark.parametrize("data", [_file(LAYOUTS[0])[:-1], _file(LAYOUTS[-1])[:-1], _file(LAYOUTS[0]) + b"\x00", b"\x01"])
def test_a_file_of_another_length_gives_the_error_record(data: bytes) -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_growthpasstotalreward_records(data)
    (record,) = file_records(FILE_NAME, data)
    assert f"{FILE_NAME} could not be parsed" in record[ERROR_FIELD]
