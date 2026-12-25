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
from _common.pabr_strings import string_table_start


# The row of Layout 3 and of Layout 2.
_ROW_SIZES = (132, 130)
_BLOCK_SIZE = 64
_ICON_FOLDER = "Icon/New_Icon/11_Employee/"


def _both_list_counts(source: CaseInput) -> int:
    """The sailor count after the magic plus the First Mate count after the sailor rows."""
    sailors = struct.unpack_from("<I", source.data, 4)[0]
    table_start = string_table_start(source.data)
    for row_size in _ROW_SIZES:
        first_mates_at = 8 + sailors * row_size
        first_mates = struct.unpack_from("<I", source.data, first_mates_at)[0]
        if first_mates_at + 4 + first_mates * row_size + _BLOCK_SIZE == table_start:
            return sailors + first_mates
    raise AssertionError("no row size makes the two lists and the block end at the string table")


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


def _row(ability_slots: int, endurance: int, key: str) -> bytes:
    """Pacuna's level 1 row with `endurance` in slot 0."""
    slots = [(6, endurance)] + [(19, 0)] * (ability_slots - 1)
    row = struct.pack("<BHH", 0, 1, _PACUNA)
    row += b"".join(struct.pack("<BI", kind, value) for kind, value in slots)
    return row + struct.pack(f"<IIIIII{key}HH", 1_000_000, 5, 80, 46, 5, 0, _PACUNA_CHARACTER, _PACUNA, 0)


def _file(lists: bytes) -> bytes:
    """The counted lists and the block, then one icon path and the trailer."""
    body = b"PABR" + lists
    icon = f"{_ICON_FOLDER}Employee_{_PACUNA_CHARACTER}.dds".encode("utf-16-le")
    table = struct.pack("<IBI", 1, 1, len(icon)) + icon
    return body + table + struct.pack("<II", len(body), 0)


def _layout_1_file(endurance: int) -> bytes:
    """One 120-byte Layout 1 sailor row and the 40-byte block."""
    return _file(struct.pack("<I", 1) + _row(_LAYOUT_1_SLOTS, endurance, "H") + bytes(_LAYOUT_1_BLOCK_SIZE))


@pytest.mark.parametrize("key", ["I", "H"], ids=["layout 3", "layout 2"])
def test_both_character_id_widths_read_the_same_rows(key: str) -> None:
    sailor, first_mate = _row(19, 5000, key), _row(19, 0, key)
    lists = struct.pack("<I", 1) + sailor + struct.pack("<I", 1) + first_mate + bytes(_BLOCK_SIZE)

    records = parse_employeestaticstatus_records(_file(lists))

    assert [(r["employee_key"], r["character_id"]) for r in records] == [(_PACUNA, _PACUNA_CHARACTER)] * 2
    assert [r["endurance"] for r in records] == [5000, 0]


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

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 1: .*; Layout 3: .*; Layout 2: "):
        parse_employeestaticstatus_records(bytes(data))
