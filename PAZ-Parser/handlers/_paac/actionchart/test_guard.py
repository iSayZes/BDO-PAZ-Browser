"""The Guard, Start Frame and End Frame cells of the action chart table."""

from __future__ import annotations

import pytest

from _paac.actionchart.guard import guard_texts
from _paac.actionchart.handler import _frame_cell

_NAMES = {"2": "Forward Guard", "4": "Invincible"}


def _item(guard_type: int, start: float, end: float) -> dict:
    return {"guard_type": guard_type, "start_frame": start, "end_frame": end}


@pytest.mark.parametrize(("record", "expected"), [
    ({"guard_items": [_item(4, 14, 30), _item(2, 31, 2**63 - 1)]}, ["Invincible (14-30)", "Forward Guard (31+)"]),
    ({"guard_items": [_item(2, 0, 2**63 - 1)]}, ["Forward Guard"]),
    ({"guard_items": [_item(2, 0.0, float(2**63))]}, ["Forward Guard"]),
    ({"guard_items": [_item(0, 0, 13), _item(9, 14, 20)]}, ["9 (14-20)"]),
    ({"guard_type": 4}, ["Invincible"]),
    ({"guard_type": 0}, []),
    ({}, []),
], ids=["ranges", "whole action", "f32 end", "none and unnamed", "older byte", "older none", "no element"])
def test_guard_texts(record: dict, expected: list[str]) -> None:
    assert guard_texts(record, _NAMES) == expected


@pytest.mark.parametrize(("record", "expected"), [
    ({"end_frame": 290}, "290"), ({"end_frame": 12.5}, "12.5"), ({"end_frame": None}, "-"), ({}, "-"),
], ids=["whole", "float", "clip end", "no element"])
def test_a_frame_cell(record: dict, expected: str) -> None:
    assert _frame_cell(record, "end_frame") == expected
