from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from bdo_preview import set_handler_client
from tests.fixtures import load_binary_fixture
from tests.framework import (
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    SchemaTest,
    TargetTest,
    case_id,
    header_count,
    run_case,
)
from tests.offset_rows import index_key, offset_row_problems

from _common.pabr_offset import parse_bare_offset_rows
from .parser import FILE_NAME, OFFSET_FILE, parse_fieldboss_records


_GARMOTH = 23120
_COUNT_OFFSET = 0
# Layout 5 to Layout 1, each with one type 0 drop group.
_ROW_FORMATS = ("<IBIqIIIII", "<HBHqIIIII", "<HBHqIIIHI", "<HBHIIIHI", "<BHIIIHI")
_LISTS = (0, 1, 7, 9, 0)


def _row(character_id: int, row_format: str = _ROW_FORMATS[0]) -> bytes:
    is_keyed, has_rank = row_format[2:4] != "HI", "q" in row_format
    head = (character_id, 1, character_id) if is_keyed else (1, character_id)
    return struct.pack(row_format, *head, *((0,) if has_rank else ()), *_LISTS)


CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["name"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=[
            "key", "is_linked", "character_id", "type_3_rank", "type_1_drop_groups", "type_0_drop_groups",
            "type_2_drop_groups", "name", "title",
        ]),
        DeclaredCountTest(declared=header_count(offset=_COUNT_OFFSET)),
        TargetTest(col="character_id", value=_GARMOTH, expected={"name": "Garmoth"}),
    ],
)

OFFSET_CASE = HandlerCase(
    handler_name=OFFSET_FILE,
    data_file=OFFSET_FILE,
    companion_files={},
    loc_file=None,
    uses_loc=False,
    loc_fields=[],
    internal_path=f"gamecommondata/binary/{OFFSET_FILE}",
    tests=[
        SchemaTest(required_keys=["character_id", "offset", "size"]),
        DeclaredCountTest(declared=header_count(offset=_COUNT_OFFSET)),
        TargetTest(col="character_id", value=_GARMOTH, expected={"character_id": _GARMOTH}),
    ],
)


@pytest.fixture(scope="module")
def field_boss_result(request: Any) -> HandlerResult:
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
def test_fieldboss_dbss(spec: Any, field_boss_result: HandlerResult) -> None:
    field_boss_result.check(spec)


@pytest.mark.parametrize("spec", OFFSET_CASE.tests, ids=case_id)
def test_fieldbossoffset_dbss(spec: Any, offset_result: HandlerResult) -> None:
    offset_result.check(spec)


def test_key_repeats_the_character_id(field_boss_result: HandlerResult) -> None:
    for r in field_boss_result.records:
        assert r["key"] == r["character_id"]


def test_character_ids_are_unique(field_boss_result: HandlerResult) -> None:
    ids = [r["character_id"] for r in field_boss_result.records]
    assert len(ids) == len(set(ids))


def test_every_offset_row_points_past_its_key() -> None:
    offset_data = load_binary_fixture(OFFSET_FILE)
    key = index_key(offset_data)
    problems = offset_row_problems(load_binary_fixture(FILE_NAME), parse_bare_offset_rows(offset_data), key, lead=key.size)
    assert not problems, problems


@pytest.mark.parametrize("row_format", _ROW_FORMATS, ids=[f"layout {number}" for number in range(5, 0, -1)])
def test_every_layout_reads_the_same_row(row_format: str) -> None:
    first, second = parse_fieldboss_records(struct.pack("<I", 2) + _row(_GARMOTH, row_format) * 2)

    assert first == second
    assert (first["character_id"], first["is_linked"]) == (_GARMOTH, 1)
    assert first["key"] in (_GARMOTH, None) and first["type_3_rank"] in (0, None)
    assert first["type_0_drop_groups"] == [{"rank": 7, "drop_group_key": 9}]
    assert first["type_1_drop_groups"] == first["type_2_drop_groups"] == []


def test_a_row_holds_as_many_drop_groups_as_it_counts() -> None:
    row = struct.pack("<IBIq", _GARMOTH, 1, _GARMOTH, 0) + struct.pack("<3I", 1, 5, 6)
    row += struct.pack("<5I", 2, 1, 10, 2, 11) + struct.pack("<I", 0)

    (record,) = parse_fieldboss_records(struct.pack("<I", 1) + row)

    assert record["type_1_drop_groups"] == [{"rank": 5, "drop_group_key": 6}]
    assert [group["drop_group_key"] for group in record["type_0_drop_groups"]] == [10, 11]


def test_a_short_file_raises() -> None:
    with pytest.raises(ValueError):
        parse_fieldboss_records(struct.pack("<I", 2) + _row(_GARMOTH))


def test_client_1784_tries_layout_3_first() -> None:
    set_handler_client(1784)

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 3: .*; Layout 5: .*; Layout 4: "):
        parse_fieldboss_records(struct.pack("<I", 1) + _row(_GARMOTH, _ROW_FORMATS[2]) + b"\x00")
