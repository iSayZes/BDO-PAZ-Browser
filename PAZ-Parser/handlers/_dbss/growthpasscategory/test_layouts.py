"""Every documented Record Body layout read back from a small built file."""

from __future__ import annotations

import struct

import pytest

from _common.quest.reward_entry import (
    REWARD_ENTRY_182,
    REWARD_ENTRY_186,
    REWARD_ENTRY_LAYOUT_1,
    REWARD_ENTRY_LAYOUT_2,
    REWARD_ITEM,
)
from .parser import parse_growthpasscategory_records

_CATEGORY = 9
_QUEST_CHAIN = 4472
_ITEM = 16001
_SELL_PRICE = 5_000
_CLEAR_COUNTS = (2, 4, 6, 8, 10)
_EMPTY_TAIL = bytes(20)
_ENTRY_LAYOUTS = (REWARD_ENTRY_LAYOUT_2, REWARD_ENTRY_182, REWARD_ENTRY_186, REWARD_ENTRY_LAYOUT_1)


def _files(tail: bytes) -> tuple[bytes, bytes]:
    """The main file with one category and its offset file."""
    name, icon = "HYPERBOOST", b"Combine_Etc_GrowthPass_Icon"
    body = (
        struct.pack("<IQ", _CATEGORY, len(name)) + name.encode("utf-16-le")
        + struct.pack("<Q", len(icon)) + icon
        + struct.pack("<H", _QUEST_CHAIN) + tail
    )
    body_start = 8
    data = struct.pack("<II", 1, _CATEGORY) + body
    return data, struct.pack("<IIII", 1, _CATEGORY, body_start, len(body))


def _reward_tail(entry_size: int) -> bytes:
    """One item per clear count, empty select and season lists, the sell price and the clear counts."""
    head = struct.pack("<IqiiBiIq", REWARD_ITEM, 0, 0, 0, 15, 0, _ITEM, 1)
    entry = head + bytes(entry_size - len(head))
    return (
        struct.pack("<I", len(_CLEAR_COUNTS)) + entry * len(_CLEAR_COUNTS)
        + struct.pack("<IIq5I", 0, 0, _SELL_PRICE, *_CLEAR_COUNTS)
    )


@pytest.mark.parametrize(("tail", "unknown_16"), [(b"\x01", 1), (b"", None)], ids=["layout 6", "layout 5"])
def test_the_newest_layouts_have_no_rewards(tail: bytes, unknown_16: int | None) -> None:
    (category,) = parse_growthpasscategory_records(*_files(_EMPTY_TAIL + tail))

    assert (category.category_key, category.name_kr, category.quest_chain_id) == (
        _CATEGORY, "HYPERBOOST", _QUEST_CHAIN,
    )
    assert (category.rewards, category.clear_counts) == (None, None)
    assert category.unknown_layout_6_icon_texture_16 == unknown_16


@pytest.mark.parametrize("entry_size", [layout.size for layout in _ENTRY_LAYOUTS])
def test_each_entry_size_reads_the_same_rewards(entry_size: int) -> None:
    (category,) = parse_growthpasscategory_records(*_files(_reward_tail(entry_size)))

    assert category.quest_chain_id == _QUEST_CHAIN
    assert category.rewards is not None
    assert [entry["item_key"] for entry in category.rewards["base_rewards"]] == [_ITEM] * len(_CLEAR_COUNTS)
    assert category.rewards["reward_sell_price"] == _SELL_PRICE
    assert category.clear_counts == _CLEAR_COUNTS


def test_a_tail_of_no_documented_size_raises() -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_growthpasscategory_records(*_files(_EMPTY_TAIL + bytes(2)))
