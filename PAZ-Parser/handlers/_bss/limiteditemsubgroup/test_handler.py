from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from _common.pabr_strings import string_table_start
from tests.framework import (
    CaseInput,
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    RangeTest,
    SchemaTest,
    UserLanguageTest,
    case_id,
    run_case,
)

from .handler import RESET_TYPES, LimitedItemSubGroupBssHandler
from .parser import FILE_NAME, KEY_FIELD, parse_limiteditemsubgroup_records


_U32 = struct.Struct("<I")
_ROW_COUNT_AT = 4
_ROWS_AT = 8
# Layout 3 (client 3537 on) entries hold a u32 subgroup_key, older ones a u16. Layout 1 has no ad_summary.
_ENTRY = struct.Struct("<IIBIBf")
_LAYOUT_2_ENTRY = struct.Struct("<HIBIBf")
_LAYOUT_1_ENTRY = struct.Struct("<HIBIB")


def _walk_entries(data: bytes, entry_size: int) -> tuple[int, int]:
    """Where the rows end with `entry_size`-byte entries, and their entry counts added up."""
    (row_count,) = _U32.unpack_from(data, _ROW_COUNT_AT)
    pos, total = _ROWS_AT, 0
    for _ in range(row_count):
        if pos + _U32.size > len(data):
            break
        (entry_count,) = _U32.unpack_from(data, pos)
        pos += _U32.size + entry_count * entry_size
        total += entry_count
    return pos, total


def _declared_entries(source: CaseInput) -> int:
    """The entry counts of every row the file declares, added up.

    Walks with the entry size whose rows end where the string table starts.
    """
    data = source.data
    table_start = string_table_start(data)
    for entry in (_ENTRY, _LAYOUT_2_ENTRY, _LAYOUT_1_ENTRY):
        rows_end, total = _walk_entries(data, entry.size)
        if rows_end == table_start:
            return total
    raise AssertionError(f"{FILE_NAME} rows end at the string table with no known entry size")


CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["item_name"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(
            required_keys=[
                KEY_FIELD,
                "item_key",
                "purchase_subject",
                "purchase_count_limit",
                "reset_type",
                "ad_summary",
                "item_name",
            ],
        ),
        DeclaredCountTest(declared=_declared_entries),
        RangeTest(col="reset_type", min_val=min(RESET_TYPES), max_val=max(RESET_TYPES)),
        UserLanguageTest(fields=["item_name"]),
    ],
)


@pytest.fixture(scope="module")
def limited_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_limiteditemsubgroup_bss(spec: Any, limited_result: HandlerResult) -> None:
    limited_result.check(spec)


def test_each_subgroup_keeps_its_items_together(limited_result: HandlerResult) -> None:
    """One row per subgroup: a key never comes back after another key's entries."""
    seen: list[int] = []
    for record in limited_result.records:
        key = record[KEY_FIELD]
        if not seen or seen[-1] != key:
            assert key not in seen, key
            seen.append(key)
    assert seen


def test_every_limit_is_positive(limited_result: HandlerResult) -> None:
    assert all(record["purchase_count_limit"] > 0 for record in limited_result.records)


def _pabr(body: bytes) -> bytes:
    table_start = len(b"PABR") + len(body)
    return b"PABR" + body + _U32.pack(0) + _U32.pack(table_start) + _U32.pack(0)


def test_a_row_reads_its_entries() -> None:
    entries = _ENTRY.pack(51658, 16001, 2, 10, 1, 0) + _ENTRY.pack(51658, 4998, 2, 1, 4, 0)
    records = parse_limiteditemsubgroup_records(_pabr(_U32.pack(1) + _U32.pack(2) + entries))
    assert records == [
        {KEY_FIELD: 51658, "item_key": 16001, "purchase_subject": 2, "purchase_count_limit": 10,
         "reset_type": 1, "ad_summary": 0},
        {KEY_FIELD: 51658, "item_key": 4998, "purchase_subject": 2, "purchase_count_limit": 1,
         "reset_type": 4, "ad_summary": 0},
    ]


def test_a_layout_2_row_reads_its_u16_key() -> None:
    entry = _LAYOUT_2_ENTRY.pack(51658, 16001, 2, 10, 1, 0)
    records = parse_limiteditemsubgroup_records(_pabr(_U32.pack(1) + _U32.pack(1) + entry))
    assert [(record[KEY_FIELD], record["item_key"]) for record in records] == [(51658, 16001)]


def test_a_layout_1_entry_has_no_summary() -> None:
    entries = _LAYOUT_1_ENTRY.pack(51658, 16001, 2, 10, 1) + _LAYOUT_1_ENTRY.pack(51658, 4998, 2, 1, 4)
    records = parse_limiteditemsubgroup_records(_pabr(_U32.pack(1) + _U32.pack(2) + entries))
    assert [(record["item_key"], record["reset_type"], record["ad_summary"]) for record in records] == [
        (16001, 1, None), (4998, 4, None),
    ]


def test_rows_that_stop_short_of_the_string_table_raise() -> None:
    body = _U32.pack(1) + _U32.pack(0) + b"\x00"
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_limiteditemsubgroup_records(_pabr(body))


def test_a_reset_type_reads_with_its_name() -> None:
    handler = LimitedItemSubGroupBssHandler()
    handler.lang = "en"
    assert handler._reset_type_text(1) == "1 Daily"
    assert handler._reset_type_text(4) == "4 Siege"
    assert handler._reset_type_text(9) == "9"
