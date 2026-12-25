from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from tests.framework import DeclaredCountTest, HandlerCase, HandlerResult, SchemaTest, case_id, header_count, run_case

from .parser import FILE_NAME, parse_equipitemchanage_records


# PABR magic, then the u32 row count.
_ROW_COUNT_AT = 4
_U32 = struct.Struct("<I")
_ROW = struct.Struct("<III")
# Naru Mareca at level 20 turns into Tuvala Mareca at level 16 (client 1784).
_NARU_MARECA_20 = 20 << 24 | 733259
_TUVALA_MARECA_16 = 16 << 24 | 733264

# The live client ships the table with no rows, so the case checks the count
# and the shape of any row. The built files below check the row layout.
CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["from_item_name", "to_item_name"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(
            required_keys=["key", "from_item_key", "to_item_key", "from_item_id", "from_item_name", "to_item_name"]
        ),
        DeclaredCountTest(declared=header_count(offset=_ROW_COUNT_AT)),
    ],
)


@pytest.fixture(scope="module")
def equipitemchanage_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_equipitemchanage_bss(spec: Any, equipitemchanage_result: HandlerResult) -> None:
    equipitemchanage_result.check(spec)


def _pabr(body: bytes) -> bytes:
    table_start = 4 + len(body)
    return b"PABR" + body + _U32.pack(0) + _U32.pack(table_start) + _U32.pack(0)


def test_rows_read_in_member_order() -> None:
    data = _pabr(_U32.pack(1) + _ROW.pack(_NARU_MARECA_20, _NARU_MARECA_20, _TUVALA_MARECA_16))
    assert parse_equipitemchanage_records(data) == [
        {"key": _NARU_MARECA_20, "from_item_key": _NARU_MARECA_20, "to_item_key": _TUVALA_MARECA_16}
    ]


def test_an_empty_table_reads_no_rows() -> None:
    assert parse_equipitemchanage_records(_pabr(_U32.pack(0))) == []


def test_rows_that_stop_short_of_the_string_table_raise() -> None:
    data = _pabr(_U32.pack(1) + _ROW.pack(_NARU_MARECA_20, _NARU_MARECA_20, _TUVALA_MARECA_16) + bytes(4))
    with pytest.raises(ValueError, match="string table starts"):
        parse_equipitemchanage_records(data)
