from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from _dbss.itemsubgroup.parser import (
    ItemSubgroup,
    SubgroupEntry,
    parse_itemsubgroup_offset_rows,
    parse_itemsubgroup_records,
    subgroups_by_key,
)
from tests.framework import (
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    RangeTest,
    SchemaTest,
    TargetTest,
    case_id,
    header_count,
    run_case,
)


_OFFSET_FILE = "itemsubgroupoffset.dbss"
# The records start right after the u32 record_count.
_COUNT_SIZE = 4
# Keys are u32 in the offset table from client 3537 (u16 before); a subgroup
# never has zero entries.
_MAX_SUBGROUP_KEY = 0xFFFFFFFF
_MAX_ENTRIES = 0xFFFFFFFF
# Red Coral Earring at enchant level 4: (4 << 24) | 11817.
_RED_CORAL_EARRING_4 = (4 << 24) | 11817

CASE = HandlerCase(
    handler_name="itemsubgroup.dbss",
    data_file="itemsubgroup.dbss",
    companion_files={_OFFSET_FILE: _OFFSET_FILE},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["Item Names"],
    internal_path="gamecommondata/binary/itemsubgroup.dbss",
    tests=[
        SchemaTest(
            required_keys=[
                "subgroup_key", "entry_count", "item_keys", "items",
                "price_options", "intimacy_variations", "rent_times",
            ]
        ),
        DeclaredCountTest(declared=header_count(offset=0)),
        RangeTest(col="subgroup_key", min_val=0, max_val=_MAX_SUBGROUP_KEY),
        RangeTest(col="entry_count", min_val=1, max_val=_MAX_ENTRIES),
        # Platerra Mountains lumbering, the worker production example.
        TargetTest(
            col="subgroup_key",
            value=42356,
            expected={
                "item_keys": [4611, 5005, 5014],
                "items": ["Elder Tree Timber", "Bloody Tree Knot", "Elder Tree Sap"],
            },
        ),
        # An entry above enchant level 0 shows the level after the name.
        TargetTest(
            col="subgroup_key",
            value=48320,
            expected={
                "item_keys": [_RED_CORAL_EARRING_4],
                "items": ["Red Coral Earring (4)"],
            },
        ),
    ],
)

OFFSET_CASE = HandlerCase(
    handler_name=_OFFSET_FILE,
    data_file=_OFFSET_FILE,
    companion_files={},
    loc_file=None,
    uses_loc=False,
    loc_fields=[],
    internal_path=f"gamecommondata/binary/{_OFFSET_FILE}",
    tests=[
        SchemaTest(required_keys=["subgroup_key", "offset", "size"]),
        DeclaredCountTest(declared=header_count(offset=4)),
        RangeTest(col="subgroup_key", min_val=0, max_val=_MAX_SUBGROUP_KEY),
    ],
)


@pytest.fixture(scope="module")
def itemsubgroup_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.fixture(scope="module")
def offset_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_OFFSET_RESULT", None)
    if result is None:
        result = run_case(replace(OFFSET_CASE, tests=[]))
        request.module._OFFSET_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_itemsubgroup_dbss(spec: Any, itemsubgroup_result: HandlerResult) -> None:
    itemsubgroup_result.check(spec)


@pytest.mark.parametrize("spec", OFFSET_CASE.tests, ids=case_id)
def test_itemsubgroupoffset_dbss(spec: Any, offset_result: HandlerResult) -> None:
    offset_result.check(spec)


def test_records_fill_the_file(itemsubgroup_result: HandlerResult) -> None:
    """Sorted by offset, the records cover every byte after the count, with no gaps."""
    source = itemsubgroup_result.source
    rows = sorted(parse_itemsubgroup_offset_rows(source.file(_OFFSET_FILE)), key=lambda row: row.offset)
    position = _COUNT_SIZE
    for row in rows:
        assert row.offset == position, f"gap or overlap before subgroup {row.entry_id}"
        position += row.size
    assert position == len(source.data)


def test_entry_lists_have_one_value_per_item(itemsubgroup_result: HandlerResult) -> None:
    for record in itemsubgroup_result.records:
        for field in ("item_keys", "items", "price_options", "intimacy_variations", "rent_times"):
            assert len(record[field]) == record["entry_count"], f"{field} of subgroup {record['subgroup_key']}"


_FULL_PRICE = 1_000_000
# Two shop items: one at half price that costs 200 Amity, one rented at full price.
_AMITY_ENTRY = SubgroupEntry(45197, intimacy_variation=-200, rent_time=0, price_option=500_000)
_RENT_ENTRY = SubgroupEntry(721003, intimacy_variation=0, rent_time=3, price_option=_FULL_PRICE)
_CONDITION = "getLevel()>50;"
# Per layout: the struct code of the key and the drop flags of an entry.
_LAYOUT_SHAPES = {3: ("I", 2), 2: ("H", 2), 1: ("H", 1)}


def _text(text: str, encoding: str = "utf-16-le") -> bytes:
    return struct.pack("<Q", len(text)) + text.encode(encoding)


def _entry(entry: SubgroupEntry, condition: str, drop_flags: int) -> bytes:
    """An entry whose bytes the parser skips are 0xFF, so a field read off its place shows."""
    return (
        struct.pack("<II", entry.item_key, 0xFFFFFFFF)
        + _text(condition)
        + b"\xff" * (drop_flags + 16)
        + struct.pack("<i", entry.intimacy_variation)
        + b"\xff" * 9
        + struct.pack("<iI", entry.rent_time, entry.price_option)
        + b"\xff" * 80
    )


def _subgroup_files(
    key: int, entries: tuple[SubgroupEntry, ...], layout: int, condition: str = "", text: str = ""
) -> tuple[bytes, bytes]:
    """One subgroup record in the shape of `layout` and its offset table."""
    key_format, drop_flags = _LAYOUT_SHAPES[layout]
    blocks = b"".join(_entry(entry, condition, drop_flags) for entry in entries)
    record = struct.pack(f"<{key_format}", key) + _text(text, "ascii") + struct.pack("<iI", 0, len(entries)) + blocks
    data = struct.pack("<I", 1) + record
    row = struct.pack(f"<{key_format}II", key, _COUNT_SIZE, len(record))
    rows_end = 8 + len(row)
    offset_data = b"PABR" + struct.pack("<I", 1) + row + struct.pack("<III", 0, rows_end, 0)
    return data, offset_data


@pytest.mark.parametrize("layout", sorted(_LAYOUT_SHAPES))
def test_each_layout_reads_its_entries(layout: int) -> None:
    entries = (_AMITY_ENTRY, _RENT_ENTRY)
    (subgroup,) = parse_itemsubgroup_records(*_subgroup_files(42356, entries, layout))
    assert subgroup == ItemSubgroup(42356, entries)
    assert subgroup.item_keys == (45197, 721003)


@pytest.mark.parametrize("layout", sorted(_LAYOUT_SHAPES))
def test_the_texts_move_the_fields_after_them(layout: int) -> None:
    entries = (_AMITY_ENTRY, _RENT_ENTRY)
    files = _subgroup_files(42356, entries, layout, condition=_CONDITION, text="text")
    assert parse_itemsubgroup_records(*files) == [ItemSubgroup(42356, entries)]


def test_the_newest_layout_reads_a_key_above_u16() -> None:
    (subgroup,) = parse_itemsubgroup_records(*_subgroup_files(4_100_000_000, (_AMITY_ENTRY,), 3))
    assert subgroup.subgroup_key == 4_100_000_000


def test_only_the_wanted_subgroups_are_read() -> None:
    files = _subgroup_files(42356, (_AMITY_ENTRY,), 2)
    assert list(subgroups_by_key(*files, {42356, 1})) == [42356]
    assert subgroups_by_key(*files, {1}) == {}


def test_an_index_that_fits_no_layout_raises() -> None:
    data, offset_data = _subgroup_files(42356, (_AMITY_ENTRY,), 2)
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_itemsubgroup_records(data, offset_data[:-12] + bytes(12))


def test_a_record_with_one_entry_too_many_raises() -> None:
    data, offset_data = _subgroup_files(42356, (_AMITY_ENTRY,), 2)
    count_at = _COUNT_SIZE + struct.calcsize("<HQI")
    with pytest.raises(ValueError, match="do not fill its size"):
        parse_itemsubgroup_records(data[:count_at] + struct.pack("<I", 2) + data[count_at + 4:], offset_data)
