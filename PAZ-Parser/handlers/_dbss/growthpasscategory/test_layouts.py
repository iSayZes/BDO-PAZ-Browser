"""Both documented Record Body layouts read back from a small built file."""

from __future__ import annotations

import struct

import pytest

from .parser import parse_growthpasscategory_records

_HYPER_BOOST = 9
_QUEST_CHAIN = 4472
# Bytes after quest_chain_id in each layout.
_TAIL_SIZES = {2: 20, 1: 980}


def _files(tail_size: int) -> tuple[bytes, bytes]:
    """The main file with one category and its offset file."""
    name, icon = "HYPERBOOST", b"Combine_Etc_GrowthPass_Icon"
    body = (
        struct.pack("<IQ", _HYPER_BOOST, len(name)) + name.encode("utf-16-le")
        + struct.pack("<Q", len(icon)) + icon
        + struct.pack("<H", _QUEST_CHAIN) + bytes(tail_size)
    )
    body_start = 8
    data = struct.pack("<II", 1, _HYPER_BOOST) + body
    return data, struct.pack("<IIII", 1, _HYPER_BOOST, body_start, len(body))


@pytest.mark.parametrize("layout", sorted(_TAIL_SIZES))
def test_each_layout_reads_the_same_category(layout: int) -> None:
    (category,) = parse_growthpasscategory_records(*_files(_TAIL_SIZES[layout]))

    assert (category.category_key, category.name_kr, category.quest_chain_id) == (
        _HYPER_BOOST, "HYPERBOOST", _QUEST_CHAIN,
    )


def test_a_tail_of_no_documented_size_raises() -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_growthpasscategory_records(*_files(930))
