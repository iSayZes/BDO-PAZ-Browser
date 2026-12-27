from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from tests.case_input import CaseInput
from tests.framework import (
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    SchemaTest,
    TargetTest,
    case_id,
    run_case,
)

from .head_fields import HEAD
from .live_fields import LIVE_RUNS
from .parser import FILE_NAME, HEAD_START, parse_gameoption
from .zero_fields import ZERO_FIELDS


_U32 = struct.Struct("<I")
_TRAILER_SIZE = 8


def _declared_rows(source: CaseInput) -> int:
    """One row per shown head and run field plus the `string_count` the string table declares."""
    (table_start,) = _U32.unpack_from(source.data, len(source.data) - _TRAILER_SIZE)
    (string_count,) = _U32.unpack_from(source.data, table_start)
    option = parse_gameoption(source.data)
    return sum(value.is_shown for value in (*option.head, *option.runs)) + string_count


def _head_offset(name: str) -> int:
    """The layout offset of a head field: the sizes of the fields before it, after the magic."""
    offset = HEAD_START
    for field in HEAD.fields:
        if field.name == name:
            return offset
        offset += struct.calcsize("<" + field.fmt)
    raise KeyError(name)


CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=False,
    loc_fields=[],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=["offset", "sheet", "field", "value", "text"]),
        DeclaredCountTest(declared=_declared_rows),
        # Head offsets of Layouts 22 to 25 (gameoption_bss.md).
        TargetTest(col="field", value="inn_rental_time", expected={"offset": 0x28, "sheet": "BattleOption"}),
        TargetTest(col="field", value="re_awakening_item_key", expected={"offset": 0xC1}),
        TargetTest(col="field", value="mating_regist_time", expected={"sheet": "ServantOption"}),
        TargetTest(col="field", value="client_version", expected={"sheet": "MovementVerifyOption"}),
        TargetTest(col="field", value="world_chat_condition", expected={"sheet": "EtcOption"}),
        TargetTest(col="field", value="reservation_arsha_price", expected={"sheet": "GuildOption"}),
        TargetTest(col="field", value="item_market_register_count_per_user", expected={"sheet": "ItemMarket"}),
        TargetTest(col="field", value="inventory_slot_default", expected={"sheet": "LocalizingOption"}),
        TargetTest(col="field", value="possible_class_ref", expected={"sheet": "LocalizingOption"}),
        TargetTest(col="field", value="strings[0]", expected={"offset": None, "sheet": None}),
    ],
)


@pytest.fixture(scope="module")
def gameoption_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_gameoption_bss(spec: Any, gameoption_result: HandlerResult) -> None:
    gameoption_result.check(spec)


def test_head_fields_sit_at_their_layout_offsets(gameoption_result: HandlerResult) -> None:
    names = {field.name for field in HEAD.fields}
    head = [r for r in gameoption_result.records if r["field"] in names]
    assert head
    assert [r["offset"] for r in head] == [_head_offset(r["field"]) for r in head]


def test_head_ends_at_0xc5() -> None:
    assert _head_offset("re_awakening_item_key") + 4 == 0xC5


def test_the_runs_follow_the_head_without_gaps(gameoption_result: HandlerResult) -> None:
    option = parse_gameoption(gameoption_result.source.data)
    assert option.body_error == ""
    offsets = [value.offset for value in option.runs]
    ends = [value.offset + value.size for value in option.runs]
    assert offsets[0] == 0xC5
    assert offsets[1:] == ends[:-1]


def test_the_counted_arrays_hold_their_count(gameoption_result: HandlerResult) -> None:
    runs = {value.field.name: value.value for value in parse_gameoption(gameoption_result.source.data).runs}
    counted = [field for run in LIVE_RUNS for field in run.fields if field.count and not field.count.isdigit()]
    assert counted
    for field in counted:
        array = runs[field.name]
        assert isinstance(array, tuple), field.name
        assert len(array) == runs[field.count], field.name


def test_a_field_that_was_always_zero_shows_no_row_while_it_is(gameoption_result: HandlerResult) -> None:
    rows = {r["field"]: r["value"] for r in gameoption_result.records}
    assert not [name for name in ZERO_FIELDS if name in rows and not rows[name]]
    assert "sha_free_season" not in rows


def test_the_condition_refs_point_into_the_string_table(gameoption_result: HandlerResult) -> None:
    strings = [r for r in gameoption_result.records if r["offset"] is None]
    refs = [r for r in gameoption_result.records if r["field"].endswith("_condition_ref")]
    assert {"tutorial_condition_ref", "drop_event_condition_ref"} <= {r["field"] for r in refs}
    for ref in refs:
        assert 0 <= ref["value"] < len(strings)
        assert ref["text"] == strings[ref["value"]]["value"]
