from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from bdo_preview import set_handler_client
from tests.fixtures import load_binary_fixture
from tests.framework import (
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    SchemaTest,
    TargetTest,
    case_id,
    header_count,
    run_case,
)
from tests.offset_rows import index_key, offset_row_problems

from _common.pabr_offset import parse_bare_offset_rows
from _common.skill import skill_key
from .parser import FILE_NAME, OFFSET_FILE, parse_weatheractor_records


_SANDSTORM = 27063
# gc::EWeatherType DesertWind.
_DESERT_WIND = 1
_DEBUFF_SANDSTORM = 40337
_CLOUDY_DAY = 45381
_COUNT_OFFSET = 0
# Struct code of the two keys and row size: Layout 3, Layout 2 and Layout 1.
_LAYOUT_3, _LAYOUT_2, _LAYOUT_1 = ("I", 79), ("H", 75), ("H", 59)
# unknown_3e in a Layout 1 row, 16 bytes before its Layout 2 offset.
_LAYOUT_1_UNKNOWN_3E = 0x2E


CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["name"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=[
            "key", "character_key", "name", "title", "skill_key", "skill_no", "skill_level", "skill_name",
            "weather_type", "radius", "rain_amount", "cloud_rate", "damage_max", "damage_radius",
            "damage_radius_rate", "push_pull_speed", "skill_apply_rate",
            "unknown_3e", "unknown_40", "unknown_44", "unknown_4a",
        ]),
        DeclaredCountTest(declared=header_count(offset=_COUNT_OFFSET)),
        # The Sandstorm actor casts Debuff Sandstorm.
        TargetTest(
            col="character_key",
            value=_SANDSTORM,
            expected={
                "name": "Sandstorm",
                "skill_no": _DEBUFF_SANDSTORM,
                "skill_name": "Debuff Sandstorm",
                "weather_type": _DESERT_WIND,
            },
        ),
        TargetTest(col="character_key", value=_CLOUDY_DAY, expected={"name": "Cloudy Day", "skill_no": None}),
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
        SchemaTest(required_keys=["character_key", "offset", "size"]),
        DeclaredCountTest(declared=header_count(offset=_COUNT_OFFSET)),
        TargetTest(col="character_key", value=_SANDSTORM, expected={"character_key": _SANDSTORM}),
    ],
)


def _row(character_key: int, skill: int, layout: tuple[str, int] = _LAYOUT_3) -> bytes:
    """A row with the character key at both places and `skill` after the weather type and seven floats."""
    key, size = layout
    head = struct.pack(f"<{key}B{key}B28xI", character_key, 1, character_key, 0, skill)
    return head + bytes(size - len(head))


@pytest.fixture(scope="module")
def weather_actor_result(request: Any) -> HandlerResult:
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
def test_weatheractor_dbss(spec: Any, weather_actor_result: HandlerResult) -> None:
    weather_actor_result.check(spec)


@pytest.mark.parametrize("spec", OFFSET_CASE.tests, ids=case_id)
def test_weatheractoroffset_dbss(spec: Any, offset_result: HandlerResult) -> None:
    offset_result.check(spec)


def test_every_key_is_its_character_key(weather_actor_result: HandlerResult) -> None:
    assert all(r["key"] == r["character_key"] for r in weather_actor_result.records)


def test_every_offset_row_points_past_its_key() -> None:
    offset_data = load_binary_fixture(OFFSET_FILE)
    key = index_key(offset_data)
    problems = offset_row_problems(load_binary_fixture(FILE_NAME), parse_bare_offset_rows(offset_data), key, lead=key.size)
    assert not problems, problems


@pytest.mark.parametrize("layout", [_LAYOUT_3, _LAYOUT_2], ids=["layout 3", "layout 2"])
def test_a_small_table_reads_back(layout: tuple[str, int]) -> None:
    sandstorm_skill = skill_key(_DEBUFF_SANDSTORM, 1)
    data = struct.pack("<I", 2) + _row(_SANDSTORM, sandstorm_skill, layout) + _row(_CLOUDY_DAY, 0, layout)
    records = parse_weatheractor_records(data)
    assert [(r["key"], r["character_key"], r["skill_key"]) for r in records] == [
        (_SANDSTORM, _SANDSTORM, sandstorm_skill),
        (_CLOUDY_DAY, _CLOUDY_DAY, 0),
    ]
    assert records[0]["unknown_32"] == "00" * 12


def test_a_short_file_raises() -> None:
    with pytest.raises(ValueError):
        parse_weatheractor_records(struct.pack("<I", 2) + _row(_SANDSTORM, 0))


def test_layout_1_holds_4_bytes_where_layout_2_holds_20() -> None:
    row = bytearray(_row(_SANDSTORM, skill_key(_DEBUFF_SANDSTORM, 1), _LAYOUT_1))
    struct.pack_into("<H", row, _LAYOUT_1_UNKNOWN_3E, 29)
    (record,) = parse_weatheractor_records(struct.pack("<I", 1) + bytes(row))

    assert (record["character_key"], record["skill_key"]) == (_SANDSTORM, skill_key(_DEBUFF_SANDSTORM, 1))
    assert (record["unknown_old_2a"], record["unknown_3e"]) == ("00" * 4, 29)
    assert (record["unknown_2a"], record["unknown_2e"], record["unknown_32"]) == (None, None, None)


def test_client_1784_tries_layout_1_first() -> None:
    set_handler_client(1784)

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 1: .*; Layout 3: .*; Layout 2: "):
        parse_weatheractor_records(struct.pack("<I", 2) + _row(_SANDSTORM, 0, _LAYOUT_1))
