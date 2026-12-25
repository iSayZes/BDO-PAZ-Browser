"""The documented Row read back from a small built file: the live client does not ship the table."""

from __future__ import annotations

import struct

import pytest

from .handler import RegionDropItemHandler
from .parser import parse_regiondropitem_records, parse_regiondropitemoffset_rows


# index, regions, items, AP
_ROWS = (
    (54, (743,), (16001, 16002), 210),
    (40, (736, 737), (44195,), 100),
)


def _row(index: int, regions: tuple[int, ...], items: tuple[int, ...], attack_point: int) -> bytes:
    return (
        struct.pack("<IHQ", index, regions[0], len(regions))
        + struct.pack(f"<{len(regions)}HQ", *regions, len(items))
        + struct.pack(f"<{len(items)}II", *items, attack_point)
    )


_TABLE = struct.pack("<I", len(_ROWS)) + b"".join(_row(*row) for row in _ROWS)


def test_every_field_reads_back() -> None:
    records = parse_regiondropitem_records(_TABLE)

    assert [
        (record["index"], tuple(record["region_keys"]), tuple(record["item_keys"]), record["need_attack_point"])
        for record in records
    ] == list(_ROWS)
    assert all(record["region_key"] == record["region_keys"][0] for record in records)
    assert [(record["region_count"], record["item_count"]) for record in records] == [(1, 2), (2, 1)]


def test_the_index_points_at_the_index_field() -> None:
    first_size = len(_row(*_ROWS[0]))
    index_file = struct.pack("<IHIIHII", 2, 736, 4 + first_size, len(_row(*_ROWS[1])), 743, 4, first_size)

    rows = parse_regiondropitemoffset_rows(index_file)

    assert {row.entry_id: struct.unpack_from("<IH", _TABLE, row.offset) for row in rows} == {
        743: (54, 743),
        736: (40, 736),
    }


def test_a_truncated_file_raises() -> None:
    handler = RegionDropItemHandler()
    with pytest.raises(ValueError):
        handler.read_records(_TABLE[:-1], {})


def test_the_handler_shows_one_row_per_ground() -> None:
    handler = RegionDropItemHandler()
    handler.lang = "en"
    records = handler.read_records(_TABLE, {})

    assert handler.render_records_page(records, 0, len(records)).count("<tr") == len(_ROWS) + 1
