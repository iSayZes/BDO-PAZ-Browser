from __future__ import annotations

import struct
from dataclasses import replace
from functools import cache
from typing import Any

import pytest

from tests.fixtures import load_binary_fixture
from tests.framework import (
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    RangeTest,
    SchemaTest,
    TargetTest,
    UserLanguageTest,
    case_id,
    header_count,
    run_case,
)

from bdo_preview import set_handler_client
from _bss.itemexchangesource.parser import build_exchange_name_kr_index
from _common.lookup_index import IndexKind
from _common.pabr_offset import parse_bare_u32_offset_rows
from .handler import HouseInfoReceipeHandler
from .house_enums import HOUSE_ICON_TYPE_NAMES, HOUSE_USE_TYPE_NAMES
from .parser import FILE_NAME, LEVEL_COUNT, OFFSET_FILE, parse_houseinforeceipe_records


_RESIDENCE = 0
_WEAPON_WORKSHOP = 11
_AREHAZA_WORKSHOP = 24
_COUNT_OFFSET = 0
# A level 1 Weapon Workshop exchange.
_AZWELL_LONGSWORD_EXCHANGE = 5026


@cache
def _exchange_names() -> dict[int, str]:
    """`EXCHANGE_NAME_KR` built from the installed table, the way the app builds it."""
    return build_exchange_name_kr_index(load_binary_fixture("itemexchangesource.bss"))


CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["name", "exchanges"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    lookup_indexes={IndexKind.EXCHANGE_NAME_KR: _exchange_names},
    tests=[
        SchemaTest(required_keys=[
            "receipe_key", "need_item_key", "name_kr", "name", "house_use_type", "house_use_type_name",
            "icon_type", "icon_type_name", "level_exchanges", "level_count", "exchange_count", "exchanges",
            "unknown_tail_02", "text_no", "worker_species", "worker_species_text",
        ]),
        DeclaredCountTest(declared=header_count(offset=_COUNT_OFFSET)),
        RangeTest(col="house_use_type", min_val=0, max_val=len(HOUSE_USE_TYPE_NAMES) - 1),
        RangeTest(col="icon_type", min_val=0, max_val=len(HOUSE_ICON_TYPE_NAMES) - 1),
        RangeTest(col="level_count", min_val=0, max_val=LEVEL_COUNT),
        UserLanguageTest(fields=["name"]),
        TargetTest(
            col="receipe_key",
            value=_RESIDENCE,
            expected={"name": "Residence", "house_use_type_name": "Empty", "icon_type_name": "House"},
        ),
        TargetTest(
            col="receipe_key",
            value=_WEAPON_WORKSHOP,
            expected={
                "name": "Weapon Workshop",
                "house_use_type_name": "WeaponForgingWorkshop",
                "icon_type_name": "Workshop_WeaponForging",
                "worker_species_text": "Goblin, Human, Giant, Papu, Fadus, Dwarf",
            },
        ),
        # The town workshops keep the furniture use type and carry their own icon.
        TargetTest(
            col="receipe_key",
            value=_AREHAZA_WORKSHOP,
            expected={
                "name": "Arehaza Workshop",
                "house_use_type_name": "FurnitureWorkshop",
                "icon_type_name": "Workshop_Arehaza",
            },
        ),
    ],
)

OFFSET_CASE = HandlerCase(
    handler_name=OFFSET_FILE,
    data_file=OFFSET_FILE,
    companion_files={},
    loc_file=None,
    uses_loc=False,
    loc_fields=[],
    internal_path=f"gamecommondata/binary/{OFFSET_FILE}",
    tests=[
        SchemaTest(required_keys=["receipe_key", "offset", "size"]),
        DeclaredCountTest(declared=header_count(offset=_COUNT_OFFSET)),
        TargetTest(col="receipe_key", value=_WEAPON_WORKSHOP, expected={"receipe_key": _WEAPON_WORKSHOP}),
    ],
)


def _row(key: int, need: int, name: str, use: int, icon: int, levels: list[list[int]], end: list[int]) -> bytes:
    head = struct.pack("<IHQ", key, need, len(name)) + name.encode("utf-16-le") + bytes([use, icon, 0])
    lists = b"".join(struct.pack(f"<I{len(keys)}I", len(keys), *keys) for keys in levels)
    return head + lists + struct.pack("<II", 0, len(end)) + bytes(end)


_WEAPON_ROW = _row(11, 2, "무기 단조 공방", 4, 4, [[5026, 5027], [5028], [], [], []], [0, 1, 2, 3, 4, 5])
_RESIDENCE_ROW = _row(0, 3, "주거지", 0, 0, [[], [], [], [], []], [0, 1, 2, 3, 4, 5])


@pytest.fixture(scope="module")
def receipe_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.fixture(scope="module")
def offset_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_OFFSET_RESULT", None)
    if result is None:
        result = run_case(replace(OFFSET_CASE, tests=[]))
        request.module._OFFSET_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_houseinforeceipe_dbss(spec: Any, receipe_result: HandlerResult) -> None:
    receipe_result.check(spec)


@pytest.mark.parametrize("spec", OFFSET_CASE.tests, ids=case_id)
def test_houseinforeceipeoffset_dbss(spec: Any, offset_result: HandlerResult) -> None:
    offset_result.check(spec)


def test_the_species_column_lists_every_species(receipe_result: HandlerResult) -> None:
    (workshop,) = [r for r in receipe_result.records if r["receipe_key"] == _WEAPON_WORKSHOP]
    html = HouseInfoReceipeHandler().render_records_page([workshop], 0, 1)
    assert "Worker Race" in html
    assert ">Goblin, Human, Giant, Papu, Fadus, Dwarf</td>" in html


def test_every_row_has_five_level_lists(receipe_result: HandlerResult) -> None:
    assert all(len(r["level_exchanges"]) == LEVEL_COUNT for r in receipe_result.records)


def test_level_lists_fill_from_level_one(receipe_result: HandlerResult) -> None:
    """No row skips a level: the filled lists are the first `level_count` ones."""
    for r in receipe_result.records:
        filled = [bool(keys) for keys in r["level_exchanges"]]
        assert filled == [True] * r["level_count"] + [False] * (LEVEL_COUNT - r["level_count"])


def test_every_level_exchange_has_an_exchange_row(receipe_result: HandlerResult) -> None:
    names = _exchange_names()
    keys = {key for r in receipe_result.records for keys in r["level_exchanges"] for key in keys}
    assert sorted(keys - names.keys()) == []


def test_exchanges_carry_their_names(receipe_result: HandlerResult) -> None:
    for r in receipe_result.records:
        assert len(r["exchanges"]) == sum(len(keys) for keys in r["level_exchanges"])
    weapon = next(r for r in receipe_result.records if r["receipe_key"] == _WEAPON_WORKSHOP)
    assert f"Azwell Longsword ({_AZWELL_LONGSWORD_EXCHANGE})" in weapon["exchanges"]


def test_offset_rows_tile_the_main_rows() -> None:
    """Each index row starts at its main row's key, and the rows end where
    the next one starts, the last one at the end of the file."""
    main = load_binary_fixture(FILE_NAME)
    rows = sorted(parse_bare_u32_offset_rows(load_binary_fixture(OFFSET_FILE)), key=lambda row: row.offset)
    for row in rows:
        assert struct.unpack_from("<I", main, row.offset)[0] == row.entry_id
    ends = [row.offset + row.size for row in rows]
    assert ends[:-1] == [row.offset for row in rows[1:]]
    assert ends[-1] == len(main)


def test_a_small_table_reads_back() -> None:
    records = parse_houseinforeceipe_records(struct.pack("<I", 2) + _WEAPON_ROW + _RESIDENCE_ROW)
    assert [(r["receipe_key"], r["need_item_key"], r["name_kr"], r["house_use_type"]) for r in records] == [
        (11, 2, "무기 단조 공방", 4),
        (0, 3, "주거지", 0),
    ]
    assert records[0]["level_exchanges"] == [[5026, 5027], [5028], [], [], []]
    assert records[0]["worker_species"] == [0, 1, 2, 3, 4, 5]


def test_a_cut_row_raises() -> None:
    with pytest.raises(ValueError):
        parse_houseinforeceipe_records((struct.pack("<I", 1) + _WEAPON_ROW)[:-1])


def test_bytes_after_the_last_row_raise() -> None:
    with pytest.raises(ValueError):
        parse_houseinforeceipe_records(struct.pack("<I", 1) + _WEAPON_ROW + b"\x00")


def test_a_list_count_past_the_file_raises() -> None:
    bad = _row(11, 2, "x", 4, 4, [[], [], [], [], []], [])
    cut = bad[: bad.index(bytes([4, 4, 0])) + 3] + struct.pack("<I", 0xFFFFFFFF)
    with pytest.raises(ValueError):
        parse_houseinforeceipe_records(struct.pack("<I", 1) + cut)


def _u16_row(key: int, name: str, after_name: bytes, levels: list[list[int]], end: bytes) -> bytes:
    """A row of Layouts 1 to 3, which list their exchange keys as u16."""
    head = struct.pack("<IHQ", key, 2, len(name)) + name.encode("utf-16-le") + after_name
    lists = b"".join(struct.pack(f"<I{len(keys)}H", len(keys), *keys) for keys in levels)
    return head + lists + struct.pack("<I", 0) + end


_SPECIES = struct.pack("<I", 2) + bytes([6, 7])


@pytest.mark.parametrize(
    ("after_name", "end", "icon_type", "unknown_tail_02", "worker_species"),
    [
        (bytes([4]), b"", None, None, None),
        (bytes([4]), _SPECIES, None, None, [6, 7]),
        (bytes([4, 4, 0]), _SPECIES, 4, 0, [6, 7]),
    ],
    ids=["layout 1", "layout 2", "layout 3"],
)
def test_u16_layouts_read_the_same_row(
    after_name: bytes,
    end: bytes,
    icon_type: int | None,
    unknown_tail_02: int | None,
    worker_species: list[int] | None,
) -> None:
    row = _u16_row(11, "무기 단조 공방", after_name, [[5026, 5027], [5028], [], [], []], end)

    (record,) = parse_houseinforeceipe_records(struct.pack("<I", 1) + row)

    assert (record["receipe_key"], record["need_item_key"], record["house_use_type"]) == (11, 2, 4)
    assert record["level_exchanges"] == [[5026, 5027], [5028], [], [], []]
    assert (record["icon_type"], record["unknown_tail_02"]) == (icon_type, unknown_tail_02)
    assert record["worker_species"] == worker_species


def test_client_1784_tries_layout_1_first() -> None:
    set_handler_client(1784)

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 1: .*; Layout 4: "):
        parse_houseinforeceipe_records(struct.pack("<I", 1) + _WEAPON_ROW + b"\x00")
