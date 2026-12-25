from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from bdo_models import PazEntry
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
from tests.offset_rows import offset_row_problems

from .handler import quest_group_offset_handler
from .parser import OFFSET_FILE, parse_questgroupoffset_rows


_OFFSET_ENTRY = PazEntry(
    archive_name="",
    internal_path=f"gamecommondata/binary/{OFFSET_FILE}",
    offset=0,
    compressed_size=0,
    uncompressed_size=0,
    compression_type=0,
    encryption_type=0,
)


CASE = HandlerCase(
    handler_name="questgroup.dbss",
    data_file="questgroup.dbss",
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["Name", "Quest Titles"],
    internal_path="gamecommondata/binary/questgroup.dbss",
    tests=[
        SchemaTest(required_keys=["group_id", "name", "quest_count", "quest_titles", "quest_titles_text"]),
        DeclaredCountTest(declared=header_count()),
        # The first record follows the u32 count.
        TargetTest(col="row", value=0, expected={"offset": 0x4}),
        TargetTest(
            col="group_id",
            value=1022,
            expected={
                "name_kr": "소서러, 여정의 시작",
                "name": "Sorceress, Beginning of the Journey",
            },
        ),
        TargetTest(
            col="group_id",
            value=5801,
            expected={"name_kr": "거친 사막으로 달려가자!", "name": "To the Wild Desert!"},
        ),
    ],
)


@pytest.fixture(scope="module")
def questgroup_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_questgroup_dbss(spec: Any, questgroup_result: HandlerResult) -> None:
    questgroup_result.check(spec)


def _group(group_id: int, name: str, quests: list[tuple[int, int]]) -> bytes:
    head = struct.pack("<HQ", group_id, len(name)) + name.encode("utf-16-le")
    links = struct.pack("<I", len(quests)) + b"".join(struct.pack("<HH", *quest) for quest in quests)
    return head + links + struct.pack("<I", 0)


def _offset_file(*rows: tuple[int, int, int]) -> bytes:
    return struct.pack("<I", len(rows)) + b"".join(struct.pack("<HII", *row) for row in rows)


def test_offset_rows_point_at_their_rows() -> None:
    first, second = _group(1022, "A", [(1022, 1)]), _group(1014, "", [])
    data = struct.pack("<I", 2) + first + second
    start = 4
    index = _offset_file((1022, start, len(first)), (1014, start + len(first), len(second)))

    assert not offset_row_problems(data, parse_questgroupoffset_rows(index), struct.Struct("<H"))
    records = quest_group_offset_handler().get_records(index, _OFFSET_ENTRY, {})
    assert records[1] == {"group_id": 1014, "data_offset": start + len(first), "data_size": len(second)}


def test_an_offset_count_past_the_file_raises() -> None:
    with pytest.raises(ValueError, match="declares 2 rows"):
        parse_questgroupoffset_rows(struct.pack("<I", 2) + bytes(10))
