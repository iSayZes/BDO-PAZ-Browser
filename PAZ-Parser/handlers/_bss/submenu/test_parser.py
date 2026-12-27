from __future__ import annotations

import struct
from collections import Counter

import pytest

from bdo_preview import set_handler_client
from tests.fixtures import load_binary_fixture

from _bss.menu.parser import parse_menu_records
from _bss.submenu.parser import (
    build_submenu_icon_index,
    build_submenu_icon_region_index,
    parse_submenu_records,
)


_SHEET_DIR = "ui_texture/combine/icon/"
_EVENT_TAG = 3
# 2022-02-02 06:00 Korean time: as UTC, and as the clock time read as UTC.
_TAG_END = "2022-02-02 06:00"
_TAG_END_UTC = 1_643_749_200
_TAG_END_CLOCK = 1_643_781_600


@pytest.fixture(scope="module")
def submenu_data() -> bytes:
    return load_binary_fixture("submenu.bss")


@pytest.fixture(scope="module")
def menu_data() -> bytes:
    return load_binary_fixture("menu.bss")


def test_every_entry_belongs_to_a_menu_category(submenu_data: bytes, menu_data: bytes) -> None:
    menu_ids = {r["menu_id"] for r in parse_menu_records(menu_data)}

    assert all(r["menu_id"] in menu_ids for r in parse_submenu_records(submenu_data))


def test_entry_counts_match_the_menu_rows(submenu_data: bytes, menu_data: bytes) -> None:
    per_menu = Counter(r["menu_id"] for r in parse_submenu_records(submenu_data))

    for menu in parse_menu_records(menu_data):
        assert per_menu[menu["menu_id"]] == menu["submenu_count"], menu["menu_id"]


def test_every_entry_has_a_title_key_and_a_sprite(submenu_data: bytes) -> None:
    records = parse_submenu_records(submenu_data)

    assert len({r["entry_id"] for r in records}) == len(records)
    for record in records:
        assert record["title_key"] and record["sheet"], record["entry_id"]
        assert record["icon_path"].startswith(_SHEET_DIR), record["entry_id"]
        x1, y1, x2, y2 = record["icon_region"]
        assert x2 > x1 and y2 > y1, record["entry_id"]


def test_icon_indexes_match_the_records(submenu_data: bytes) -> None:
    records = parse_submenu_records(submenu_data)

    assert build_submenu_icon_index(submenu_data) == {r["entry_id"]: r["icon_path"] for r in records}
    assert build_submenu_icon_region_index(submenu_data) == {
        r["entry_id"]: r["icon_region"] for r in records
    }


def test_a_tag_and_its_date_come_together(submenu_data: bytes) -> None:
    for record in parse_submenu_records(submenu_data):
        assert bool(record["tag"]) == bool(record["date"]) == bool(record["tag_end"]), record["entry_id"]


def _one_entry_file(tag: int, date: int) -> bytes:
    entry = struct.pack("<IIIBqIIIIIII", 118, 2, 1, tag, date, 0, 1, 1, 56, 56, 0, 0)
    body = b"PABR" + struct.pack("<II", 1, 1) + entry
    strings = struct.pack("<IBI", 1, 0, 4) + b"GAME"
    return body + strings + struct.pack("<II", len(body), 0)


@pytest.mark.parametrize(
    ("client", "date"), [(1784, _TAG_END_UTC), (2932, _TAG_END_UTC), (2935, _TAG_END_CLOCK), (None, _TAG_END_CLOCK)]
)
def test_the_tag_end_is_korean_time_on_every_client(client: int | None, date: int) -> None:
    set_handler_client(client)

    (record,) = parse_submenu_records(_one_entry_file(_EVENT_TAG, date))

    assert (record["tag"], record["date"], record["tag_end"]) == (_EVENT_TAG, date, _TAG_END)


def test_an_entry_without_a_tag_has_no_end() -> None:
    (record,) = parse_submenu_records(_one_entry_file(0, 0))

    assert (record["tag"], record["tag_end"]) == (0, "")
