from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from tests.framework import (
    CaseInput,
    DeclaredCount,
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    RangeTest,
    SchemaTest,
    TargetTest,
    case_id,
    run_case,
)

from .parser import parse_fairyupgraderate_records


_HEADER_SIZE = 8
_RECORD_HEADER_SIZE = 9
_ENTRY_SIZE = 16
_PPM_SCALE = 1_000_000

_ICON_DIR = "ui_texture/icon/new_icon/product_icon_png"
_SWEET_HONEY_WINE = 54030
_ORNETTES_DARK_HONEY_WINE = 18448


def _entry_rows() -> DeclaredCount:
    """Entry rows: the record bytes up to the trailer's end_of_records, less
    each declared record's 9-byte header, in 16-byte entries."""

    def read(source: CaseInput) -> int:
        raw = source.file(None)
        (count,) = struct.unpack_from("<I", raw, 4)
        end_of_records = struct.unpack_from("<I", raw, len(raw) - 8)[0]
        entry_bytes = end_of_records - _HEADER_SIZE - count * _RECORD_HEADER_SIZE
        if entry_bytes < 0 or entry_bytes % _ENTRY_SIZE:
            raise AssertionError(f"{count} records do not end on whole entries at 0x{end_of_records:X}")
        return entry_bytes // _ENTRY_SIZE

    return read


CASE = HandlerCase(
    handler_name="fairyupgraderate.bss",
    data_file="fairyupgraderate.bss",
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["Item"],
    internal_path="gamecommondata/binary/fairyupgraderate.bss",
    tests=[
        SchemaTest(
            required_keys=[
                "step",
                "unknown_00",
                "success_cap_ppm",
                "item_id",
                "rate_ppm",
                "items_for_max",
                "chance_pct",
                "max_chance_pct",
                "upgrade",
                "item_name",
                "icon_path",
            ],
        ),
        DeclaredCountTest(declared=_entry_rows()),
        # Rates are parts-per-million of a 100% cap.
        RangeTest(col="success_cap_ppm", min_val=_PPM_SCALE, max_val=_PPM_SCALE),
        RangeTest(col="rate_ppm", min_val=1, max_val=_PPM_SCALE),
        RangeTest(col="chance_pct", min_val=0.0, max_val=100.0),
        TargetTest(col="step", value=0, expected={"upgrade": "Faint → Glimmering"}),
        TargetTest(col="step", value=1, expected={"upgrade": "Glimmering → Brilliant"}),
        TargetTest(col="step", value=2, expected={"upgrade": "Brilliant → Radiant"}),
        TargetTest(
            col="item_id",
            value=_SWEET_HONEY_WINE,
            expected={
                "item_name": "Sweet Honey Wine",
                "icon_path": f"{_ICON_DIR}/00054030.png",
            },
        ),
        TargetTest(
            col="item_id",
            value=_ORNETTES_DARK_HONEY_WINE,
            expected={
                "item_name": "Ornette's Dark Honey Wine",
                "icon_path": f"{_ICON_DIR}/00018448.png",
            },
        ),
    ],
)


@pytest.fixture(scope="module")
def fairyupgraderate_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_fairyupgraderate_bss(
    spec: Any,
    fairyupgraderate_result: HandlerResult,
) -> None:
    fairyupgraderate_result.check(spec)


def test_rate_per_item_is_the_cap_divided_by_the_item_count(fairyupgraderate_result: HandlerResult) -> None:
    """The client computes `rate_ppm` as an integer division, so the last item may stay under the cap."""
    for record in fairyupgraderate_result.records:
        assert record["rate_ppm"] == record["success_cap_ppm"] // record["items_for_max"], record


# One step capped at 30%: 20 items at 1.5% each.
_CAPPED_RECORD = struct.pack("<IBIIIIq", 1, 0, 300_000, 1, _SWEET_HONEY_WINE, 15_000, 20)


@pytest.mark.parametrize("has_pabr", [True, False], ids=["layout 3", "layout 2"])
def test_a_capped_step_reads_the_chance_from_the_full_scale(has_pabr: bool) -> None:
    trailer = struct.pack("<III", 0, len(_CAPPED_RECORD) + 4, 0)
    data = b"PABR" + _CAPPED_RECORD + trailer if has_pabr else _CAPPED_RECORD
    (record,) = parse_fairyupgraderate_records(data)
    assert (record["item_id"], record["items_for_max"]) == (_SWEET_HONEY_WINE, 20)
    assert (record["chance_pct"], record["max_chance_pct"]) == (1.5, 30.0)


def test_layout_1_holds_one_rate_per_grade_and_no_items() -> None:
    records = parse_fairyupgraderate_records(struct.pack("<5I", 4, 1_000_000, 350_000, 200_000, 0))
    assert [r["max_chance_pct"] for r in records] == [100.0, 35.0, 20.0, 0.0]
    assert all(r["item_id"] is None and r["chance_pct"] is None for r in records)
