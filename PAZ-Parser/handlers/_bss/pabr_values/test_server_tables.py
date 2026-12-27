"""Checks of the server option tables in `server_tables.py` that the shared cases in test_handler.py do not cover."""

from __future__ import annotations

import struct

import pytest

from tests.fixtures import load_binary_fixture
from tests.table_builders import counted_file, pabr_file

from .layout import ROW_INDEX_FIELD
from .parser import parse_value_table
from .server_names import light_user_reward_text
from .server_tables import LIGHT_USER_REWARD_SLOTS, SERVER_TABLES


_TABLES = {value_table.file_name: value_table for value_table in SERVER_TABLES}
_VARIED_PRICE = "variedprice.bss"
_VARIED_TRADE_COUNT = "variedtradecount.bss"
_DYNAMIC_BSS = "dynamicbssoption.bss"
_LIGHT_USER_BONUS = "lightuserbonus.bss"
_FAMILY_POINT_STAT = "familypointstat.bss"
_BITMAP_DROP_FILES = ("waterinfo.bss", "undergroundinfo.bss")
_FLAG_VALUES = {0, 1}


def _records(name: str) -> list[dict]:
    return parse_value_table(load_binary_fixture(name), _TABLES[name])


def _unique(values: list[object]) -> bool:
    return bool(values) and len(values) == len(set(values))


def _assert_ranges_follow_on(records: list[dict], start: str, end: str) -> None:
    """Each range starts one past the previous range's end."""
    assert records
    for previous, current in zip(records, records[1:]):
        assert current[start] == previous[end] + 1, (previous, current)
        assert current[start] <= current[end], current


def test_price_ranges_follow_on_from_zero() -> None:
    records = _records(_VARIED_PRICE)
    assert records[0]["start_range_price"] == 0
    _assert_ranges_follow_on(records, "start_range_price", "end_range_price")
    assert all(record["unit_price"] > 0 for record in records)


def test_family_point_ranges_follow_on_from_zero() -> None:
    records = _records(_VARIED_TRADE_COUNT)
    assert records[0]["min_family_point"] == 0
    _assert_ranges_follow_on(records, "min_family_point", "max_family_point")


def test_each_dynamic_bss_entry_is_a_flag_at_its_index() -> None:
    records = _records(_DYNAMIC_BSS)
    assert [record[ROW_INDEX_FIELD] for record in records] == list(range(len(records)))
    assert {record["real"] for record in records} <= _FLAG_VALUES


def test_each_light_user_bonus_row_has_ten_slots() -> None:
    records = _records(_LIGHT_USER_BONUS)
    assert _unique([record["key"] for record in records])
    for record in records:
        assert len(record["rewards"]) == LIGHT_USER_REWARD_SLOTS, record
        assert record["valid_reward_count"] <= LIGHT_USER_REWARD_SLOTS, record


def test_every_family_point_step_is_listed_once() -> None:
    assert _unique([record["index"] for record in _records(_FAMILY_POINT_STAT)])


def test_every_bitmap_colour_is_listed_once() -> None:
    for name in _BITMAP_DROP_FILES:
        assert _unique([record["color_key"] for record in _records(name)]), name


def test_an_early_bitmap_row_holds_the_colour_copy_and_the_drop_id() -> None:
    """Clients 435 to 504 fill both, in a file with no PABR magic (Layout 1)."""
    data = struct.pack("<IIIH", 1, 0x649664, 0x649664, 10056)
    for name in _BITMAP_DROP_FILES:
        assert parse_value_table(data, _TABLES[name]) == [
            {"color_key": 0x649664, "color_key_dup": 0x649664, "drop_id": 10056}
        ], name


def test_a_light_user_reward_cell_lists_only_filled_slots() -> None:
    assert light_user_reward_text([[0, 0], [3600, 65001], [0, 0]]) == "3600: 65001"
    assert light_user_reward_text([[0, 0]] * LIGHT_USER_REWARD_SLOTS) == ""


def test_an_older_price_range_has_no_price_point() -> None:
    """Clients 1064 to 1122 (Layout 1)."""
    data = pabr_file(counted_file([struct.pack("<4Q", 0, 499, 1, 100), struct.pack("<4Q", 500, 999, 5, 90)]))

    assert parse_value_table(data, _TABLES[_VARIED_PRICE]) == [
        {"start_range_price": 0, "end_range_price": 499, "unit_price": 1, "pass_bidding_count": 100},
        {"start_range_price": 500, "end_range_price": 999, "unit_price": 5, "pass_bidding_count": 90},
    ]


@pytest.mark.parametrize("has_value_after_key", [True, False], ids=["layout 1", "layout 2"])
def test_an_older_light_user_bonus_file_has_no_pabr_frame(has_value_after_key: bool) -> None:
    rewards = [[720, 446], [120, 441], *[[0, 0]] * (LIGHT_USER_REWARD_SLOTS - 2)]
    after_key = struct.pack("<H", 1) if has_value_after_key else b""
    slots = b"".join(struct.pack("<qI", *reward) for reward in rewards)
    data = counted_file([struct.pack("<H", 1) + after_key + slots + struct.pack("<I", 2)])

    (record,) = parse_value_table(data, _TABLES[_LIGHT_USER_BONUS])

    extra = {"unknown_after_key": 1} if has_value_after_key else {}
    assert record == {"key": 1, **extra, "rewards": rewards, "valid_reward_count": 2}
