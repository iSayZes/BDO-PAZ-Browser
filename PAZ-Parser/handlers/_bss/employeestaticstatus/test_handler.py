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
from _bss.employeestaticstatus.parser import LAYOUTS, STAT_FIELDS, FileLayout, parse_employeestaticstatus_records
from _common.pabr_strings import string_table_start


# The row of Layout 8 and of Layout 7.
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
                "category",
                "category_label",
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
                "loyalism",
                "loyal_reduce_tick",
                "action_index",
                "employee_add_slot_max",
            ],
        ),
        DeclaredCountTest(declared=_both_list_counts),
        RangeTest(col="category", min_val=0, max_val=1),
        TargetTest(
            col="employee_key",
            value=23,
            expected={
                "character_id": 59228,
                "name": "Pacuna",
                "category_label": "Sailor",
                "icon_path": f"{_ICON_FOLDER}Employee_59228.dds",
            },
        ),
        TargetTest(col="employee_key", value=1, expected={"character_id": 59053, "title": "<Ambitious>"}),
        # The First Mates sit in the second list; the sailor Lua names their skills by these keys.
        TargetTest(col="character_id", value=62167, expected={"employee_key": 24, "category": 1, "name": "Cleia"}),
        TargetTest(col="character_id", value=62169, expected={"employee_key": 26, "category_label": "First Mate"}),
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
        assert all(has_stats) if record["category"] == 0 else not any(has_stats), record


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


def test_action_index_is_the_employee_key(employeestaticstatus_result: HandlerResult) -> None:
    for record in employeestaticstatus_result.records:
        assert record["action_index"] == record["employee_key"], record


_PACUNA = 23
_PACUNA_CHARACTER = 59228
# The Employee_Option values of client 1784.
_OPTIONS = struct.pack("<qqIqqI", 5, 5, 300_000, 1, 19, 1000)


def _row(layout: FileLayout, endurance: int) -> bytes:
    """Pacuna's level 1 row with `endurance` in slot 0."""
    slots = [(6, endurance)] + [(19, 0)] * (layout.ability_slots - 1)
    row = struct.pack("<BHH", 0, 1, _PACUNA)
    row += b"".join(struct.pack("<BI", kind, value) for kind, value in slots)
    tail = (1_000_000, 5, 80, 46, 5, 0, _PACUNA_CHARACTER, _PACUNA)
    if layout.number == 1:
        tail = tail[:-1]
    return row + layout.row_tail.pack(*tail)


def _file(layout: FileLayout) -> bytes:
    """One row per list, the options, one icon path and the trailer."""
    lists = b"".join(struct.pack("<I", 1) + _row(layout, 5000 - 1000 * index) for index in range(layout.list_count))
    body = b"PABR" + lists + _OPTIONS + struct.pack("<I", 7) * layout.newer_option_count
    icon = f"{_ICON_FOLDER}Employee_{_PACUNA_CHARACTER}.dds".encode("utf-16-le")
    table = struct.pack("<IBI", 1, 1, len(icon)) + icon
    return body + table + struct.pack("<II", len(body), 0)


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout {layout.number}")
def test_every_layout_reads_its_rows_and_options(layout: FileLayout) -> None:
    set_handler_client(layout.clients[0].first)

    records = parse_employeestaticstatus_records(_file(layout))

    assert [record["endurance"] for record in records] == [5000, 4000][: layout.list_count]
    for record in records:
        assert (record["employee_key"], record["level"], record["character_id"]) == (_PACUNA, 1, _PACUNA_CHARACTER)
        assert (record["loyalism"], record["loyal_reduce_tick"]) == (46, 5)
        assert record["action_index"] == (None if layout.number == 1 else _PACUNA)
        assert record["icon_path"] == f"{_ICON_FOLDER}Employee_{_PACUNA_CHARACTER}.dds"
        assert (record["escape_rate"], record["employee_add_slot_max"]) == (300_000, 19)
        assert record["unknown_first_mate_rows_28"] == (7 if layout.newer_option_count else None)
        assert record["unknown_first_mate_rows_3c"] == (7 if layout.newer_option_count == 6 else None)


def test_client_1784_tries_layout_3_first() -> None:
    data = bytearray(_file(next(layout for layout in LAYOUTS if layout.number == 3)))
    # A second row the file does not hold: no layout's lists end at the string table.
    struct.pack_into("<I", data, 4, 2)
    set_handler_client(1784)

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 3: .*; Layout 8: .*; Layout 7: "):
        parse_employeestaticstatus_records(bytes(data))
