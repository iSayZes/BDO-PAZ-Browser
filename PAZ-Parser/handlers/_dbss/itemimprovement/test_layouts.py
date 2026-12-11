"""Both documented record tails of each reform table read back from a small built file."""

from __future__ import annotations

import struct

import pytest

from bdo_preview import set_handler_client
from .parser import parse_itemimprovement_records, parse_itemimprovementsource_records

# The tail after the item IDs, per layout, as itemimprovement_dbss.md writes it.
_GEAR_TAILS = {2: "<BB11s", 1: "<BB3s"}
# The tail after the results, per layout, as itemimprovementsource_dbss.md writes it.
_SOURCE_TAILS = {2: "<IIH", 1: "<IIB"}
_GROUP = 33
_CATEGORY = 3
_RESULT_RATE = 1_000_000


def _record(key: int, values: list[int], tail: bytes) -> bytes:
    return struct.pack(f"<IQ{len(values)}I", key, len(values), *values) + tail


def _file(*records: bytes) -> bytes:
    return struct.pack("<I", len(records)) + b"".join(records)


def _gear_file(layout: int) -> bytes:
    tail = struct.Struct(_GEAR_TAILS[layout])
    return _file(
        _record(7, [20, 10, 10, 10, 10], tail.pack(0, _GROUP, bytes(tail.size - 2))),
        _record(8, [30], tail.pack(0, _GROUP, bytes(tail.size - 2))),
    )


def _source_file(layout: int) -> bytes:
    return _file(_record(820974, [_RESULT_RATE] * 5, struct.pack(_SOURCE_TAILS[layout], _CATEGORY, _GROUP, 1)))


@pytest.mark.parametrize("layout", sorted(_GEAR_TAILS))
def test_each_gear_layout_reads_the_same_records(layout: int) -> None:
    records = parse_itemimprovement_records(_gear_file(layout))

    assert [(r["key"], r["result_id"], r["input_id"], r["group"]) for r in records] == [
        (7, 20, 10, _GROUP), (8, None, 30, _GROUP),
    ]


@pytest.mark.parametrize("layout", sorted(_SOURCE_TAILS))
def test_each_stone_layout_reads_the_same_record(layout: int) -> None:
    (record,) = parse_itemimprovementsource_records(_source_file(layout))

    assert (record["item_id"], record["category"], record["group"], record["is_default_display"]) == (
        820974, _CATEGORY, _GROUP, True,
    )
    assert record["results"] == [_RESULT_RATE] * 5


def test_a_record_of_another_tail_names_where_each_layout_broke() -> None:
    data = _file(_record(7, [30], bytes(8)))
    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 2: .*; Layout 1: "):
        parse_itemimprovement_records(data)


def test_a_value_count_past_the_file_raises_a_value_error() -> None:
    data = _file(struct.pack("<IQ", 7, 1 << 40))
    with pytest.raises(ValueError, match="more than fit"):
        parse_itemimprovement_records(data)


def test_the_layout_covering_the_client_is_tried_first() -> None:
    set_handler_client(1784)

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 1: .*; Layout 2: "):
        parse_itemimprovementsource_records(_file(_record(7, [30], bytes(8))))
