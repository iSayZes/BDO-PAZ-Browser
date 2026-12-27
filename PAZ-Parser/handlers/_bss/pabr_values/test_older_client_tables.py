"""The one-record option tables of older clients, read from files built here: the live client ships none of them."""

from __future__ import annotations

import struct

import pytest

from bdo_preview import set_handler_client
from tests.table_builders import counted_file, file_html, file_records, pabr_file
from .layout import ValueTable
from .older_client_tables import OLDER_CLIENT_TABLES


_CANDIDATE = "candidatedata.bss"
_HADUM_REALM = "edanaoption.bss"
_PEARL_STAMPS = "userusepearlreward.bss"

_CANDIDATE_ROW = struct.pack("<iqff", 61, 100_000_000, 530, 532)
_CANDIDATE_RECORD = {
    "player_level": 61,
    "money_condition": 100_000_000,
    "weapon_condition": 530,
    "awake_weapon_condition": 532,
}
_STAMP_ROWS = [struct.pack("<qq", 10, 100), struct.pack("<qq", 15, 200)]
_STAMP_RECORDS = [{"stamp_count": 10, "max_pearl_price": 100}, {"stamp_count": 15, "max_pearl_price": 200}]
_HADUM_VALUES = {
    "max_point_per_day": 3000,
    "max_point_of_contract": 10_000,
    "number_of_monster": 10,
    "summon_monster_distance": 150,
    "monster_attack_increase_rate": 1_250_000,
}
_HADUM_NEWEST = pabr_file(struct.pack("<IIqfII", 3000, 10_000, 10, 150, 1_250_000, 56))
_HADUM_OLDER = pabr_file(struct.pack("<IIqqfI", 3000, 10_000, 1, 10, 150, 1_250_000))

# (file, client, bytes, records), one per documented layout.
_LAYOUT_FILES = [
    (_CANDIDATE, 1784, pabr_file(_CANDIDATE_ROW), [_CANDIDATE_RECORD]),
    (_CANDIDATE, 711, _CANDIDATE_ROW, [_CANDIDATE_RECORD]),
    (_HADUM_REALM, 1784, _HADUM_NEWEST, [{**_HADUM_VALUES, "summon_condition": 56}]),
    (_HADUM_REALM, 1144, _HADUM_OLDER, [{**_HADUM_VALUES, "unknown_0c": 1}]),
    (_PEARL_STAMPS, 1784, pabr_file(counted_file(_STAMP_ROWS)), _STAMP_RECORDS),
    (_PEARL_STAMPS, 531, counted_file(_STAMP_ROWS), _STAMP_RECORDS),
]
_IDS = [f"{name}-{client}" for name, client, _data, _records in _LAYOUT_FILES]


def test_every_layout_has_a_file() -> None:
    layouts = sorted(table.file_name for table in OLDER_CLIENT_TABLES for _ in table.layouts)
    assert layouts == sorted(name for name, _client, _data, _records in _LAYOUT_FILES)


@pytest.mark.parametrize("is_client_known", [True, False], ids=["client", "no client"])
@pytest.mark.parametrize(("name", "client", "data", "records"), _LAYOUT_FILES, ids=_IDS)
def test_each_layout_reads_its_own_file(
    name: str, client: int, data: bytes, records: list[dict], is_client_known: bool
) -> None:
    if is_client_known:
        set_handler_client(client)

    assert file_records(name, data) == records


@pytest.mark.parametrize(("name", "client", "data", "records"), _LAYOUT_FILES, ids=_IDS)
def test_a_truncated_file_raises(name: str, client: int, data: bytes, records: list[dict]) -> None:
    with pytest.raises(ValueError):
        file_records(name, data[:-1])


@pytest.mark.parametrize("value_table", OLDER_CLIENT_TABLES, ids=lambda value_table: value_table.file_name)
def test_no_table_is_in_the_live_client(value_table: ValueTable) -> None:
    assert not value_table.is_live


def test_the_attack_increase_shows_as_percent() -> None:
    # 10,000 = 1% in the comment of the source sheet.
    assert "125%" in file_html(_HADUM_REALM, file_records(_HADUM_REALM, _HADUM_NEWEST))


def test_a_layout_without_a_summon_level_shows_an_empty_cell() -> None:
    assert file_html(_HADUM_REALM, file_records(_HADUM_REALM, _HADUM_OLDER)).count(">-</td>") == 1
