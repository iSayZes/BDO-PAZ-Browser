from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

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

from .parser import FILE_NAME, parse_instancefieldcommon_records


# PABR magic, then the u32 record count.
_COUNT_OFFSET = 4
# The `InstanceCommonOption` row of the character awakening quest (instancefieldcommon_bss.md).
_AWAKENING_INSTANCE_TYPE = 4

CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["quest_name"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=[
            "instance_mode", "instance_type", "limited_character_level", "limited_quest_group",
            "limited_quest_id", "limited_quest_string", "camo_disable_instance_types",
            "limited_quest_text_kr", "quest", "quest_name", "camo_disabled_types",
        ]),
        DeclaredCountTest(declared=header_count(offset=_COUNT_OFFSET)),
        TargetTest(col="instance_type", value=_AWAKENING_INSTANCE_TYPE, expected={
            "instance_mode": 0,
            "limited_quest_group": 804,
            "limited_quest_id": 1,
            "quest_name": "[Awakening] The Black Spirit's Strange Power",
        }),
    ],
)


@pytest.fixture(scope="module")
def common_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_instancefieldcommon_bss(spec: Any, common_result: HandlerResult) -> None:
    common_result.check(spec)


def _file(row_count: int, camo_disable_types: list[int] | None) -> bytes:
    """`row_count` rows, the camouflage list unless None, and one empty string."""
    body = b"PABR" + struct.pack("<I", row_count)
    body += b"".join(struct.pack("<HHIHHI", 0, 4 + row, 56, 804, 1, 0) for row in range(row_count))
    if camo_disable_types is not None:
        body += struct.pack(f"<I{len(camo_disable_types)}H", len(camo_disable_types), *camo_disable_types)
    return body + struct.pack("<IBI", 1, 0, 0) + struct.pack("<II", len(body), 0)


@pytest.mark.parametrize("camo_disable_types", [[4, 7], [], None], ids=["layout_2", "layout_2_empty", "layout_1"])
def test_the_camouflage_list_follows_all_rows(camo_disable_types: list[int] | None) -> None:
    records = parse_instancefieldcommon_records(_file(2, camo_disable_types))

    assert [record["instance_type"] for record in records] == [4, 5]
    assert all(record["camo_disable_instance_types"] == camo_disable_types for record in records)


def test_every_message_index_names_a_string(common_result: HandlerResult) -> None:
    assert all(record["limited_quest_text_kr"] for record in common_result.records)


def test_message_line_breaks_are_decoded(common_result: HandlerResult) -> None:
    # The stored text writes a line break as backslash and n.
    assert all("\\n" not in record["limited_quest_text_kr"] for record in common_result.records)


def test_bad_magic_raises() -> None:
    with pytest.raises(ValueError):
        parse_instancefieldcommon_records(b"XXXX" + bytes(16))
