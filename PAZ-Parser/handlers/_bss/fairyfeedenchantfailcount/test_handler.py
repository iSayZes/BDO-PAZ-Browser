from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from _common.row_table import ERROR_FIELD
from tests.framework import (
    CaseInput,
    DeclaredCount,
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    SchemaTest,
    TargetTest,
    case_id,
    run_case,
)
from tests.table_builders import counted_file, file_html, file_records, pabr_file
from .parser import (
    FILE_NAME,
    LAYOUTS,
    OFFSET_FILE,
    OLD_FILE_NAME,
    VALUE_FIELDS,
    FeedLayout,
    parse_fairyfeedenchantfailcount_records,
)


_HEADER_SIZE = 8
_RECORD_HEADER_SIZE = 4
_ENTRY_SIZE = 11


def _entry_rows() -> DeclaredCount:
    """Entry rows: the record bytes up to the trailer's end_of_records, less
    each declared record's 4-byte entry_count, in 11-byte entries."""

    def read(source: CaseInput) -> int:
        raw = source.file(None)
        (count,) = struct.unpack_from("<I", raw, 4)
        end_of_records = struct.unpack_from("<I", raw, len(raw) - 8)[0]
        entry_bytes = end_of_records - _HEADER_SIZE - count * _RECORD_HEADER_SIZE
        if entry_bytes < 0 or entry_bytes % _ENTRY_SIZE:
            raise AssertionError(f"{count} records do not end on whole entries at 0x{end_of_records:X}")
        return entry_bytes // _ENTRY_SIZE

    return read


CASE = HandlerCase(
    handler_name="fairyfeedenchantfailcount.bss",
    data_file="fairyfeedenchantfailcount.bss",
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=False,
    loc_fields=[],
    internal_path="gamecommondata/binary/fairyfeedenchantfailcount.bss",
    tests=[
        SchemaTest(
            required_keys=[
                "fairy_feed_key",
                "enchant_level",
                "feed_value",
                "equip_exp",
                "start_stack",
                "end_stack",
            ],
        ),
        DeclaredCountTest(declared=_entry_rows()),
        # The entry lost FeedValue and EquipExp on client 3229.
        TargetTest(col="fairy_feed_key", value=1, expected={"feed_value": None, "equip_exp": None}),
    ],
)


@pytest.fixture(scope="module")
def fairyfeedenchantfailcount_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_fairyfeedenchantfailcount_bss(
    spec: Any,
    fairyfeedenchantfailcount_result: HandlerResult,
) -> None:
    fairyfeedenchantfailcount_result.check(spec)


_VALUES = {"feed_value": 75, "equip_exp": 1_830_510, "start_stack": 0, "end_stack": 300}
# The enhancement levels under each feed key.
_LEVELS = {1: (19, 20), 3: (0,)}
_PAIRS = [(key, level) for key, levels in _LEVELS.items() for level in levels]


def _built_groups(layout: FeedLayout) -> list[list[bytes]]:
    """The entries of each feed key, as `layout` stores them."""
    values = [_VALUES[name] for name in layout.values]
    return [[layout.entry.pack(key, level, *values) for level in levels] for key, levels in _LEVELS.items()]


def _built_dbss(layout: FeedLayout) -> bytes:
    groups = _built_groups(layout)
    if not layout.has_counts:
        return b"".join(entry for group in groups for entry in group)
    return counted_file([counted_file(group) for group in groups])


def _built_files() -> list[Any]:
    counted = [layout for layout in LAYOUTS if layout.has_counts]
    return [
        *(pytest.param(layout, _built_dbss(layout), id=f"layout{layout.number}-dbss") for layout in LAYOUTS),
        *(pytest.param(layout, pabr_file(_built_dbss(layout)), id=f"layout{layout.number}-bss") for layout in counted),
    ]


@pytest.mark.parametrize(("layout", "data"), _built_files())
def test_entries_read_in_every_layout(layout: FeedLayout, data: bytes) -> None:
    records = parse_fairyfeedenchantfailcount_records(data)
    assert [(record["fairy_feed_key"], record["enchant_level"]) for record in records] == _PAIRS
    expected = {name: _VALUES[name] if name in layout.values else None for name in VALUE_FIELDS}
    assert all({name: record[name] for name in VALUE_FIELDS} == expected for record in records)


@pytest.mark.parametrize(("layout", "data"), _built_files())
def test_a_truncated_file_gives_the_error_record(layout: FeedLayout, data: bytes) -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_fairyfeedenchantfailcount_records(data[:-1])
    (record,) = file_records(OLD_FILE_NAME, data[:-1])
    assert "could not be parsed" in record[ERROR_FIELD]


def test_the_page_hides_the_columns_a_client_lacks() -> None:
    newest, oldest = LAYOUTS[0], LAYOUTS[-1]
    new_html = file_html(FILE_NAME, file_records(FILE_NAME, pabr_file(_built_dbss(newest))))
    old_html = file_html(FILE_NAME, file_records(FILE_NAME, pabr_file(_built_dbss(oldest))))
    assert "End Stack" in new_html and "Feed Value" not in new_html
    assert "Feed Value" in old_html and "End Stack" not in old_html


def test_the_offset_file_lists_a_row_per_entry() -> None:
    size = LAYOUTS[1].entry.size
    groups = [
        struct.pack("<H", key) + counted_file([struct.pack("<BII", level, 8, size) for level in levels])
        for key, levels in _LEVELS.items()
    ]
    records = file_records(OFFSET_FILE, counted_file(groups))
    assert [(record["fairy_feed_key"], record["enchant_level"]) for record in records] == _PAIRS
    assert {record["data_size"] for record in records} == {size}
