"""Every documented record of each reform table read back from a small built file."""

from __future__ import annotations

import struct

import pytest

from bdo_models import PazEntry
from bdo_preview import set_handler_client
from _common.row_table import ERROR_FIELD, RowTableHandler
from _dbss.extractitem.handler import ExtractItemHandler
from .handler import ItemImprovementHandler, ItemImprovementSourceHandler
from .parser import parse_itemimprovement_records, parse_itemimprovementsource_records

# The tail after the item IDs, per layout, as itemimprovement_dbss.md writes it.
_GEAR_TAILS = {
    4: struct.pack("<BIQ2H", 0, 33, 2, 19, 1300),
    3: struct.pack("<BI", 0, 33),
    2: struct.pack("<BIB", 0, 33, 1),
    1: struct.pack("<BI", 0, 33),
}
# Layout 1 records of both files start with the value count.
_KEYLESS_LAYOUT = 1
# The tail after the results, per layout, as itemimprovementsource_dbss.md writes it.
_SOURCE_TAILS = {
    4: struct.pack("<IIH", 3, 33, 1),
    3: struct.pack("<IIB", 3, 33, 1),
    2: struct.pack("<II", 3, 33),
    1: struct.pack("<II", 3, 33),
}
# The first stone layout with is_default_display.
_FIRST_FLAG_LAYOUT = 3
_STONE = 820974
_GROUP = 33
_CATEGORY = 3
_RESULT_RATE = 1_000_000


def _record(key: int, values: list[int], tail: bytes) -> bytes:
    return struct.pack(f"<IQ{len(values)}I", key, len(values), *values) + tail


def _file(*records: bytes) -> bytes:
    return struct.pack("<I", len(records)) + b"".join(records)


def _gear_file(layout: int) -> bytes:
    tail = _GEAR_TAILS[layout]
    key_size = struct.calcsize("<I") if layout == _KEYLESS_LAYOUT else 0
    return _file(*(
        _record(key, values, tail)[key_size:] for key, values in ((7, [20, 10, 10, 10, 10]), (8, [30]), (9, []))
    ))


def _source_file(layout: int) -> bytes:
    key_size = struct.calcsize("<I") if layout == _KEYLESS_LAYOUT else 0
    return _file(_record(_STONE, [_RESULT_RATE] * 5, _SOURCE_TAILS[layout])[key_size:])


def _index_file(*rows: tuple[int, int]) -> bytes:
    """An `*offset.dbss` of (key, record start) rows."""
    return _file(*(struct.pack("<III", key, start, 0) for key, start in rows))


@pytest.mark.parametrize("layout", sorted(_GEAR_TAILS))
def test_each_gear_layout_reads_the_same_records(layout: int) -> None:
    records = parse_itemimprovement_records(_gear_file(layout))

    assert [(r["key"], r["result_id"], r["input_id"], r["group"]) for r in records] == [
        (None if layout == _KEYLESS_LAYOUT else key, result, gear, _GROUP)
        for key, result, gear in ((7, 20, 10), (8, None, 30), (9, None, None))
    ]
    assert records[0]["contents_group_keys"] == ([19, 1300] if layout == max(_GEAR_TAILS) else [])


@pytest.mark.parametrize("layout", sorted(_SOURCE_TAILS))
def test_each_stone_layout_reads_the_same_record(layout: int) -> None:
    (record,) = parse_itemimprovementsource_records(_source_file(layout))

    assert (record["item_id"], record["category"], record["group"], record["is_default_display"]) == (
        None if layout == _KEYLESS_LAYOUT else _STONE,
        _CATEGORY,
        _GROUP,
        True if layout >= _FIRST_FLAG_LAYOUT else None,
    )
    assert record["results"] == [_RESULT_RATE] * 5


def test_the_index_gives_a_layout_1_record_its_key() -> None:
    gear = _gear_file(_KEYLESS_LAYOUT)
    starts = [record["offset"] for record in parse_itemimprovement_records(gear)]
    # The index lists the records in another order than the file.
    index = _index_file(*reversed(list(zip((7, 8, 9), starts, strict=True))))
    (stone,) = parse_itemimprovementsource_records(_source_file(_KEYLESS_LAYOUT), _index_file((_STONE, 4)))

    assert [record["key"] for record in parse_itemimprovement_records(gear, index)] == [7, 8, 9]
    assert stone["item_id"] == _STONE


def test_a_record_of_another_tail_names_where_each_layout_broke() -> None:
    data = _file(_record(7, [30], bytes(8)))
    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 4: .*; Layout 1: "):
        parse_itemimprovement_records(data)


def test_a_value_count_past_the_file_raises_a_value_error() -> None:
    data = _file(struct.pack("<IQ", 7, 1 << 40))
    with pytest.raises(ValueError, match="more than fit"):
        parse_itemimprovement_records(data)


def test_the_layout_covering_the_client_is_tried_first() -> None:
    set_handler_client(1784)

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 3: .*; Layout 4: "):
        parse_itemimprovementsource_records(_file(_record(7, [30], bytes(6))))


@pytest.mark.parametrize("handler", [ItemImprovementHandler(), ItemImprovementSourceHandler(), ExtractItemHandler()])
def test_a_file_that_fits_no_layout_shows_the_error_page(handler: RowTableHandler) -> None:
    entry = PazEntry(
        archive_name="pad00001.paz", internal_path=f"gamecommondata/binary/{handler.file_name}", offset=0,
        compressed_size=1, uncompressed_size=1, compression_type=0, encryption_type=0,
    )
    records = handler.get_records(struct.pack("<I", 1) + bytes(3), entry, {})

    assert records[0][ERROR_FIELD].startswith(f"{handler.file_name} could not be parsed: ")
    assert 'class="error"' in handler.render_records_page(records, 0, 500)
