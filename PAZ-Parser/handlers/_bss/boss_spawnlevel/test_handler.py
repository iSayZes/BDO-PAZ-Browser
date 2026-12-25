from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from bdo_preview import set_handler_client
from tests.fixtures import load_binary_fixture
from tests.framework import (
    HandlerCase,
    HandlerResult,
    SchemaTest,
    TargetTest,
    UserLanguageTest,
    case_id,
    run_case,
)

from .parser import FILE_NAME, boss_characters, parse_boss_spawnlevel_records

_FERRID_KEY = 1
_FERRID = 28856
_FERRID_SMALL_REWARD = 756210

CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["boss_name", "reward_name"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=[
            "boss_key", "level", "character_id", "reward_item_id", "image_path",
            "boss_name", "reward_name", "unknown_05", "unknown_07", "unknown_11",
        ]),
        UserLanguageTest(fields=["boss_name", "reward_name"]),
        TargetTest(col="reward_item_id", value=_FERRID_SMALL_REWARD, expected={
            "boss_key": _FERRID_KEY,
            "character_id": _FERRID,
            "boss_name": "Ferrid",
            "image_path": "ui_texture/icon/quest/guildboss_renewal_ferrid.dds",
        }),
    ],
)


@pytest.fixture(scope="module")
def spawn_level_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_boss_spawnlevel_bss(spec: Any, spawn_level_result: HandlerResult) -> None:
    spawn_level_result.check(spec)


def test_levels_count_up_from_zero_per_boss(spawn_level_result: HandlerResult) -> None:
    levels: dict[int, list[int]] = {}
    for r in spawn_level_result.records:
        levels.setdefault(r["boss_key"], []).append(r["level"])
    for boss_levels in levels.values():
        assert boss_levels == list(range(len(boss_levels)))


def test_every_level_has_an_image(spawn_level_result: HandlerResult) -> None:
    assert all(r["image_path"].startswith("ui_texture/") for r in spawn_level_result.records)


def test_boss_characters_take_the_lowest_level() -> None:
    assert boss_characters(load_binary_fixture(FILE_NAME))[_FERRID_KEY] == _FERRID


def _layout_1_file(boss_key: int, levels: int, extra: bytes = b"") -> bytes:
    """A PABR file of one group with `levels` 19-byte Layout 1 entries and one image."""
    return _file(boss_key, levels, "H", extra)


def _file(boss_key: int, levels: int, tail_format: str, extra: bytes = b"") -> bytes:
    """One group whose entries end with a character key per code of `tail_format`."""
    entries = b"".join(
        struct.pack("<IBHHII", boss_key, level, 1, 65316 - level, 756218 + level, 1)
        + struct.pack(f"<{tail_format}", *(27198 - level - 100 * index for index in range(len(tail_format))))
        for level in range(levels)
    )
    body = b"PABR" + struct.pack("<II", 1, levels) + entries + extra
    image = "icon/quest/guildboss_khan.dds".encode("ascii")
    strings = struct.pack("<IBI", 2, 0, 0) + struct.pack("<BI", 0, len(image)) + image
    return body + strings + struct.pack("<II", len(body), 0)


def test_layout_1_entries_have_no_character() -> None:
    records = parse_boss_spawnlevel_records(_layout_1_file(4, 2))

    assert [r["level"] for r in records] == [0, 1]
    assert records[1]["reward_item_id"] == 756219
    assert records[1]["unknown_11"] == 27197
    assert records[0]["image_path"].endswith("guildboss_khan.dds")
    assert all(r["character_id"] is None for r in records)
    assert boss_characters(_layout_1_file(4, 2)) == {}


@pytest.mark.parametrize("tail_format", ["II", "HH"], ids=["layout 3", "layout 2"])
def test_both_character_key_widths_read_the_same_entries(tail_format: str) -> None:
    records = parse_boss_spawnlevel_records(_file(4, 2, tail_format))

    assert [(r["unknown_11"], r["character_id"]) for r in records] == [(27198, 27098), (27197, 27097)]


def test_client_1784_tries_layout_1_first() -> None:
    set_handler_client(1784)

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 1: .*; Layout 3: .*; Layout 2: "):
        parse_boss_spawnlevel_records(_layout_1_file(4, 2, b"\x00"))
