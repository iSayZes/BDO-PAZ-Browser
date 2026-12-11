"""Both documented Category Record layouts read back from a small built file."""

from __future__ import annotations

import struct

import pytest

from .parser import parse_maincategory_records

_COUNT_SIZE = 4
_CATEGORY = 12
_ICON = b"New_UI_Common_forLua/Window/IngameCashShop/Cash_Category_00.dds"


def _files(layout: int) -> tuple[bytes, bytes]:
    record = struct.pack("<HIIIQ", _CATEGORY, 5, 1, 3, len(_ICON)) + _ICON + struct.pack("<I", 4)
    if layout == 2:
        record += struct.pack("<B", 1)
    data = struct.pack("<I", 1) + record
    return data, struct.pack("<IHIHH", 1, _CATEGORY, _COUNT_SIZE, len(record), 0)


@pytest.mark.parametrize("layout", [2, 1])
def test_each_layout_reads_the_same_category(layout: int) -> None:
    (record,) = parse_maincategory_records(*_files(layout))

    assert (record["category_id"], record["display_order"], record["event_category"]) == (_CATEGORY, 5, 4)
    assert record["icon_path"] == _ICON.decode()


def test_only_layout_2_has_is_display() -> None:
    assert parse_maincategory_records(*_files(2))[0]["is_display"] is True
    assert parse_maincategory_records(*_files(1))[0]["is_display"] is None
