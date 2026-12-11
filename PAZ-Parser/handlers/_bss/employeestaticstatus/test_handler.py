from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from bdo_preview import set_handler_client
from tests.case_input import CaseInput
from tests.framework import (
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    RangeTest,
    SchemaTest,
    TargetTest,
    case_id,
    run_case,
)

from _bss.employeestaticstatus.display import stat_text, weight_text
from _bss.employeestaticstatus.parser import STAT_FIELDS, parse_employeestaticstatus_records


_ROW_SIZE = 130
_ICON_FOLDER = "Icon/New_Icon/11_Employee/"


def _both_list_counts(source: CaseInput) -> int:
    """The sailor count after the magic plus the First Mate count after the sailor rows."""
    sailors = struct.unpack_from("<I", source.data, 4)[0]
    first_mates = struct.unpack_from("<I", source.data, 8 + sailors * _ROW_SIZE)[0]
    return sailors + first_mates


CASE = HandlerCase(
    handler_name="employeestaticstatus.bss",
    data_file="employeestaticstatus.bss",
    companion_files={"stringtable.bss": "stringtable.bss"},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["Name", "Title"],
    internal_path="gamecommondata/binary/employeestaticstatus.bss",
    tests=[
        SchemaTest(
            required_keys=[
                "employee_key",
                "level",
                "job",
                "job_label",
                "character_id",
                "name",
                "title",
                "icon_index",
                "icon_path",
                "abilities",
                "other_abilities",
                "first_mate_skill",
                *STAT_FIELDS.values(),
                "weight",
                "cabin_cost",
                "appetite",
                "max_condition",
                "unknown_74",
            ],
        ),
        DeclaredCountTest(declared=_both_list_counts),
        RangeTest(col="job", min_val=0, max_val=1),
        TargetTest(
            col="employee_key",
            value=23,
            expected={
                "character_id": 59228,
                "name": "Pacuna",
                "job_label": "Sailor",
                "icon_path": f"{_ICON_FOLDER}Employee_59228.dds",
            },
        ),
        TargetTest(col="employee_key", value=1, expected={"character_id": 59053, "title": "<Ambitious>"}),
        # The First Mates sit in the second list; the sailor Lua names their skills by these keys.
        TargetTest(col="character_id", value=62167, expected={"employee_key": 24, "job": 1, "name": "Cleia"}),
        TargetTest(col="character_id", value=62169, expected={"employee_key": 26, "job_label": "First Mate"}),
    ],
)


@pytest.fixture(scope="module")
def employeestaticstatus_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_employeestaticstatus_bss(spec: Any, employeestaticstatus_result: HandlerResult) -> None:
    employeestaticstatus_result.check(spec)


def test_every_icon_is_the_rows_character(employeestaticstatus_result: HandlerResult) -> None:
    # Checks the icon index: each sailor's portrait is named after its character.
    for record in employeestaticstatus_result.records:
        assert record["icon_path"].endswith(f"Employee_{record['character_id']}.dds"), record


_SHIP_STATS = ("endurance", "wits", "awareness", "strength")


def test_sailors_have_ship_stats_and_first_mates_none(employeestaticstatus_result: HandlerResult) -> None:
    # Checks the stat names: every sailor has all four ship stats, a First Mate none.
    for record in employeestaticstatus_result.records:
        has_stats = [record[field] > 0 for field in _SHIP_STATS]
        assert all(has_stats) if record["job"] == 0 else not any(has_stats), record


_SKILLED_FIRST_MATES = {62167, 62168, 62169}


def test_only_named_first_mates_have_a_skill(employeestaticstatus_result: HandlerResult) -> None:
    # Checks the skill lookup: the three keys the sailor Lua names get text, every other row none.
    for record in employeestaticstatus_result.records:
        assert bool(record["first_mate_skill"]) == (record["character_id"] in _SKILLED_FIRST_MATES), record


def test_stat_and_weight_text() -> None:
    assert stat_text(16000) == "1.6%"
    assert stat_text(0) == "0.0%"
    assert weight_text(2_500_000) == "250 LT"
    assert weight_text(125_000) == "12.5 LT"


def test_bad_magic_raises() -> None:
    with pytest.raises(ValueError, match="invalid magic"):
        parse_employeestaticstatus_records(b"XXXX" + bytes(16))


# Layout 1 (client 1784): 17 ability slots, no First Mate list, a 40-byte block.
_LAYOUT_1_SLOTS = 17
_LAYOUT_1_BLOCK_SIZE = 40
_PACUNA = 23
_PACUNA_CHARACTER = 59228


def _layout_1_file(endurance: int) -> bytes:
    """One 120-byte Layout 1 sailor row with `endurance` in slot 0, the block, one icon path and the trailer."""
    slots = [(6, endurance)] + [(19, 0)] * (_LAYOUT_1_SLOTS - 1)
    row = struct.pack("<BHH", 0, 1, _PACUNA)
    row += b"".join(struct.pack("<BI", kind, value) for kind, value in slots)
    row += struct.pack("<IIIIIIHHH", 1_000_000, 5, 80, 46, 5, 0, _PACUNA_CHARACTER, _PACUNA, 0)
    rows_end = 8 + len(row) + _LAYOUT_1_BLOCK_SIZE
    icon = f"{_ICON_FOLDER}Employee_{_PACUNA_CHARACTER}.dds".encode("utf-16-le")
    table = struct.pack("<IBI", 1, 1, len(icon)) + icon
    return b"PABR" + struct.pack("<I", 1) + row + bytes(_LAYOUT_1_BLOCK_SIZE) + table + struct.pack("<II", rows_end, 0)


def test_layout_1_reads_a_120_byte_row_and_no_first_mate_list() -> None:
    (record,) = parse_employeestaticstatus_records(_layout_1_file(5000))

    assert (record["employee_key"], record["level"], record["character_id"]) == (_PACUNA, 1, _PACUNA_CHARACTER)
    assert (record["endurance"], record["max_condition"]) == (5000, 46)
    assert record["icon_path"] == f"{_ICON_FOLDER}Employee_{_PACUNA_CHARACTER}.dds"


def test_client_1784_tries_layout_1_first() -> None:
    data = bytearray(_layout_1_file(5000))
    # A second row the file does not hold: no layout's lists end at the string table.
    struct.pack_into("<I", data, 4, 2)
    set_handler_client(1784)

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 1: .*; Layout 2: "):
        parse_employeestaticstatus_records(bytes(data))
