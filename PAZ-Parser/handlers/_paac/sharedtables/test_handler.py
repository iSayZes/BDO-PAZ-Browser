from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from _paac.layouts import LAYOUT_18, LAYOUT_39, ChartLayout
from _paac.parser import SHARED_TABLES_NAME, parse_shared_tables
from _paac.records import shared_element_records
from tests.framework import HandlerCase, HandlerResult, SchemaTest, case_id, run_case

# The live shared tables file: condition records, frame events of every type the class charts use, elements.
CASE = HandlerCase(
    handler_name=SHARED_TABLES_NAME,
    data_file=SHARED_TABLES_NAME,
    companion_files={},
    loc_file=None,
    uses_loc=False,
    loc_fields=[],
    internal_path=f"character/binaryactionchart/pc/{SHARED_TABLES_NAME}",
    tests=[SchemaTest(required_keys=["key", "action_name", "animation", "records", "unknown_parameters"])],
)


@pytest.fixture(scope="module")
def result(request: Any) -> HandlerResult:
    cached = getattr(request.module, "_RESULT", None)
    if cached is None:
        cached = run_case(replace(CASE, tests=[]))
        setattr(request.module, "_RESULT", cached)
    return cached


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_pc_actionchartpackagepcraw_paac(spec: Any, result: HandlerResult) -> None:
    result.check(spec)


def test_every_element_has_an_action_name(result: HandlerResult) -> None:
    assert all(r["action_name"] for r in result.records)


_STRINGS = ["", "WAIT", "Ani_Wait"]
_EMPTY, _WAIT, _ANI_WAIT = range(len(_STRINGS))
_GROUP_KEY = 0x1234ABCD
_LAYOUTS = pytest.mark.parametrize("layout", [LAYOUT_39, LAYOUT_18], ids=lambda layout: f"layout{layout.number}")


def _element(layout: ChartLayout) -> bytes:
    """`WAIT` with no Element Record and zero parameters."""
    names = struct.pack("<13I", _WAIT, _ANI_WAIT, *(_EMPTY,) * 11)
    middle = struct.pack("<I", 0) if layout.element_u32_34 else b""
    middle += struct.pack("<I", _EMPTY) * layout.element_string_count
    middle += struct.pack("<Q", 0) + bytes((4 if layout.has_wide_item_counts else 2) * len(layout.element_items))  # no records, every item list empty
    size = layout.parameters[0].size
    return names + middle + struct.pack("<Q", size) + bytes(size)


def _shared_tables(layout: ChartLayout, extra_event_count: int = 0) -> bytes:
    """A shared tables file: no conditions or events, one group of one element."""
    body = b"PABR" + struct.pack("<IQI", 1, 0, extra_event_count)
    body += struct.pack("<QIQ", 1, _GROUP_KEY, 1) + _element(layout) + struct.pack("<I", 1)
    table = struct.pack("<I", len(_STRINGS)) + b"".join(
        struct.pack("<BI", 0, len(text)) + text.encode("ascii") for text in _STRINGS
    )
    return body + table + struct.pack("<II", len(body), 0)


@_LAYOUTS
def test_each_layout_lists_each_element_with_its_group_key(layout: ChartLayout) -> None:
    tables = parse_shared_tables(_shared_tables(layout))
    assert tables.layout == layout.number
    [record] = shared_element_records(tables)
    assert (record["key"], record["action_name"], record["animation"]) == (_GROUP_KEY, "WAIT", "Ani_Wait")


def test_a_file_no_layout_reads_raises() -> None:
    # One event announced but none there: the walk runs into the element groups.
    with pytest.raises(ValueError, match="Layout 18"):
        parse_shared_tables(_shared_tables(LAYOUT_18, extra_event_count=1))
