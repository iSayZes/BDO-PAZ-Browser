from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from tests.framework import (
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    PaFieldTest,
    RangeTest,
    SchemaTest,
    TargetTest,
    case_id,
    header_count,
    run_case,
)

from .links import steps_by_start_event
from .older_rows import OLD_FIELDS
from .parser import parse_tutorial_records


_FILE_NAME = "tutorial.bss"
# Step 1.1 of the first pet tutorial: right-click the pet item in the
# inventory, its text box placed against the inventory window. The same row
# on clients 1784 and 3482 and in the client 1784 Tutorial_Table sheet.
_USE_PET_ITEM = "1.1"

CASE = HandlerCase(
    handler_name=_FILE_NAME,
    data_file=_FILE_NAME,
    companion_files={},
    loc_file=None,
    uses_loc=False,
    loc_fields=[],
    internal_path=f"gamecommondata/binary/{_FILE_NAME}",
    tests=[
        SchemaTest(
            required_keys=[
                "tutorial_type", "tutorial_index", "start_condition", "complete_condition", "start_event_keys",
                "title_kr", "desc_kr", "image_path", "base_pos_panel_hash", "pos", "pan", "attr",
                "use_skip", "accept_tutorial_type", "not_input", "allow_keys", "use_popup",
                "step", "title", "desc", "start_events_text", "base_pos_panel", "image_texture",
            ],
        ),
        DeclaredCountTest(declared=header_count(offset=4)),
        RangeTest(col="use_popup", min_val=0, max_val=1),
        PaFieldTest(field="desc"),
        TargetTest(
            col="step",
            value=_USE_PET_ITEM,
            expected={"complete_condition": "useitem(331059)", "base_pos_panel": "Panel_Window_Inventory_All"},
        ),
    ],
)


@pytest.fixture(scope="module")
def tutorial_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_tutorial_bss(spec: Any, tutorial_result: HandlerResult) -> None:
    tutorial_result.check(spec)


def test_steps_are_unique(tutorial_result: HandlerResult) -> None:
    keys = [(r["tutorial_type"], r["tutorial_index"]) for r in tutorial_result.records]
    assert len(keys) == len(set(keys))


def test_each_tutorial_runs_from_step_zero_without_gaps(tutorial_result: HandlerResult) -> None:
    """The Lua moves to index + 1 and ends the tutorial at the first missing step."""
    steps: dict[int, list[int]] = {}
    for record in tutorial_result.records:
        steps.setdefault(record["tutorial_type"], []).append(record["tutorial_index"])
    for tutorial_type, indexes in steps.items():
        assert sorted(indexes) == list(range(len(indexes))), tutorial_type


def test_every_step_has_a_title_and_a_complete_condition(tutorial_result: HandlerResult) -> None:
    for record in tutorial_result.records:
        assert record["title"], record["tutorial_type"]
        assert record["complete_condition"], record["tutorial_type"]


def test_every_panel_hash_names_a_panel(tutorial_result: HandlerResult) -> None:
    """A panel hash resolves through the `Panel_*` names of the step scripts."""
    unnamed = [
        r["base_pos_panel"] for r in tutorial_result.records
        if r["base_pos_panel"] and not r["base_pos_panel"].startswith("Panel_")
    ]
    assert not unnamed, unnamed


def _row(index: int, allow_keys: list[int], has_use_popup: bool) -> bytes:
    return b"".join((
        struct.pack("<HHIIQI", index, 1, 0, 0, 1, 17),
        struct.pack("<IIII2f2fI", 0, 0, 0, 0, 0, 0, 0, 0, 0),
        struct.pack(f"<BHBQ{len(allow_keys)}I", 1, 0x102, 0, len(allow_keys), *allow_keys),
        b"\x01" if has_use_popup else b"",
    ))


def _pabr(rows: list[bytes], strings: tuple[str, ...] = ("",)) -> bytes:
    body = b"PABR" + struct.pack("<I", len(rows)) + b"".join(rows)
    table = b"".join(struct.pack("<BI", 0, len(text)) + text.encode("ascii") for text in strings)
    return body + struct.pack("<I", len(strings)) + table + struct.pack("<II", len(body), 0)


@pytest.mark.parametrize("has_use_popup", [True, False], ids=["layout_4", "layout_3"])
def test_the_allow_keys_move_the_rest_of_the_row(has_use_popup: bool) -> None:
    (first, second), _ = parse_tutorial_records(_pabr([_row(0, [5, 6], has_use_popup), _row(1, [], has_use_popup)]))

    assert (first["use_skip"], first["accept_tutorial_type"], first["allow_keys"]) == (1, 0x102, [5, 6])
    assert (second["tutorial_index"], second["allow_keys"]) == (1, [])
    assert first["use_popup"] == (1 if has_use_popup else None)
    assert [first[field] for field in OLD_FIELDS] == [None] * len(OLD_FIELDS)


_OLD_STRINGS = ("", "anyinput()", "Title", "Text", "Panel_A", "Button_B", "1")


def test_layout_2_holds_its_start_event_in_the_step() -> None:
    row = b"".join((
        struct.pack("<HHIIB4II", 4, 1, 0, 1, 0, 4, 5, 6, 0, 0),
        struct.pack("<4I2f2fIBB", 2, 3, 0, 77, 1.0, 2.0, 3.0, 4.0, 0x10010, 0, 1),
        struct.pack("<2f2f2fH", 30.0, 30.0, 1500.0, 300.0, 500.0, 400.0, 2),
    ))
    (first, second), _ = parse_tutorial_records(_pabr([row, row], _OLD_STRINGS))

    assert first == second
    assert (first["tutorial_index"], first["tutorial_type"], first["complete_condition"]) == (4, 1, "anyinput()")
    assert (first["title_kr"], first["desc_kr"], first["base_pos_panel_hash"]) == ("Title", "Text", 77)
    assert (first["pos"], first["pan"], first["attr"]) == ([1.0, 2.0], [3.0, 4.0], 0x10010)
    assert (first["start_event_type"], first["param_values"]) == (0, ["Panel_A", "Button_B", "1", ""])
    assert (first["offset_black_bg"], first["pos_black_bg"]) == ([30.0, 30.0], [1500.0, 300.0])
    assert (first["size_black_bg"], first["accept_tutorial_type"]) == ([500.0, 400.0], 2)
    assert (first["start_event_keys"], first["use_skip"], first["use_popup"]) == (None, None, None)
    assert steps_by_start_event([first]) == {}


def test_layout_1_lists_init_event_keys() -> None:
    rows = [
        struct.pack(f"<HHQ{len(keys)}I", index, 1, len(keys), *keys)
        + struct.pack("<3I4II2f2fI", 1, 2, 3, 6, 0, 0, 0, 77, 1.0, 2.0, 3.0, 4.0, 0x10001)
        for index, keys in enumerate(([2], []))
    ]
    (first, second), _ = parse_tutorial_records(_pabr(rows, _OLD_STRINGS))

    assert (first["init_event_keys"], second["init_event_keys"]) == ([2], [])
    assert (second["tutorial_index"], second["complete_condition"], second["title_kr"]) == (1, "anyinput()", "Title")
    assert (second["unknown_init_event_keys_0c"], second["base_pos_panel_hash"]) == (["1", "", "", ""], 77)
    assert (second["pan"], second["attr"]) == ([3.0, 4.0], 0x10001)
    assert (second["start_event_keys"], second["start_condition"], second["image_path"]) == (None, None, None)
