from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from tests.framework import DeclaredCountTest, HandlerCase, HandlerResult, SchemaTest, case_id, header_count, run_case

from .parser import FILE_NAME, parse_charactertrigger_records


# PABR magic, then the u32 row count.
_ROW_COUNT_AT = 4
_U32 = struct.Struct("<I")
_ROW = struct.Struct("<HBIB")
# The Interaction Test Trigger character runs TestInteractionTrigger (client 1784).
_INTERACTION_TEST_TRIGGER = 57501
_SCRIPT = "TestInteractionTrigger"

# The live client ships the table with no rows, so the case checks the count
# and the shape of any row. The built files below check the row layout.
CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["name"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(
            required_keys=[
                "character_key", "trigger_type", "trigger_script_class_name_index", "not_delete_far_from_self",
                "trigger_script_class_name", "name", "has_character_row", "trigger_type_name",
            ]
        ),
        DeclaredCountTest(declared=header_count(offset=_ROW_COUNT_AT)),
    ],
)


@pytest.fixture(scope="module")
def charactertrigger_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_charactertrigger_bss(spec: Any, charactertrigger_result: HandlerResult) -> None:
    charactertrigger_result.check(spec)


def _pabr(rows: bytes, strings: tuple[str, ...]) -> bytes:
    """The PABR file: `rows`, then the UTF-8 string table and the trailer."""
    table = _U32.pack(len(strings)) + b"".join(
        struct.pack("<BI", 0, len(text)) + text.encode("utf-8") for text in strings
    )
    return b"PABR" + rows + table + _U32.pack(4 + len(rows)) + _U32.pack(0)


def test_rows_read_in_member_order() -> None:
    data = _pabr(_U32.pack(1) + _ROW.pack(_INTERACTION_TEST_TRIGGER, 1, 0, 1), (_SCRIPT,))
    assert parse_charactertrigger_records(data) == [
        {
            "character_key": _INTERACTION_TEST_TRIGGER,
            "trigger_type": 1,
            "trigger_script_class_name_index": 0,
            "not_delete_far_from_self": 1,
            "trigger_script_class_name": _SCRIPT,
        }
    ]


def test_an_empty_table_reads_no_rows() -> None:
    assert parse_charactertrigger_records(_pabr(_U32.pack(0), ())) == []


def test_rows_that_stop_short_of_the_string_table_raise() -> None:
    data = _pabr(_U32.pack(1) + _ROW.pack(_INTERACTION_TEST_TRIGGER, 1, 0, 0) + bytes(4), (_SCRIPT,))
    with pytest.raises(ValueError, match="string table starts"):
        parse_charactertrigger_records(data)


def test_a_layout_1_row_has_no_far_flag() -> None:
    data = _pabr(_U32.pack(1) + struct.pack("<HBI", _INTERACTION_TEST_TRIGGER, 1, 0), (_SCRIPT,))
    (record,) = parse_charactertrigger_records(data)

    assert (record["character_key"], record["trigger_script_class_name"]) == (_INTERACTION_TEST_TRIGGER, _SCRIPT)
    assert record["not_delete_far_from_self"] is None
