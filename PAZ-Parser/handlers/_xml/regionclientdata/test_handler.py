from __future__ import annotations

from dataclasses import replace
from typing import Any

import pytest

from _common.lookup_index import IndexKind, init_index
from _common.region_spawns import build_character_spawn_index, spawn_cells, spawn_fields
from _xml.regionclientdata.parser import parse_regionclientdata
from tests.framework import HandlerCase, HandlerResult, RangeTest, SchemaTest, case_id, run_case

_FILE = "regionclientdata_en_.xml"

CASE = HandlerCase(
    handler_name=_FILE,
    data_file=_FILE,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["region", "name"],
    internal_path=f"gamecommondata/{_FILE}",
    tests=[
        SchemaTest(required_keys=[
            "region_key", "region", "character_id", "name", "dialog_index", "x", "y", "z",
            "has_spawn_hours", "spawn_start_hour", "spawn_end_hour", "is_hardcore_npc",
        ]),
        RangeTest(col="character_id", min_val=1, max_val=0xFFFF),
        RangeTest(col="region_key", min_val=1, max_val=0xFFFF),
    ],
)


@pytest.fixture(scope="module")
def spawn_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_regionclientdata(spec: Any, spawn_result: HandlerResult) -> None:
    spawn_result.check(spec)


def test_hours_are_hours_and_only_on_spawns_that_use_them(spawn_result: HandlerResult) -> None:
    for record in spawn_result.records:
        for hour in (record["spawn_start_hour"], record["spawn_end_hour"]):
            assert hour is None or (record["has_spawn_hours"] and 0 <= hour <= 24), record


def _spawn(key: int, position: str, hours: tuple[int, int] = (-1, -1), more: str = "") -> str:
    return (
        f'\t<SpawnInfo key="{key}" dialogIndex="1" position="{{{position}}}" isUseCustomSpawnTimeData="{hours != (-1, -1)}" '
        f'spawnStartHourFromSpawn="{hours[0]}" spawnEndHourFromSpawn="{hours[1]}"{more}/>\r\n'
    )


_XML = (
    '<RegionInfo Key="4">\r\n' + _spawn(7, "10.4,-5,1.17546e+06") + _spawn(9, "1,2,3", (22, 2), ' hardCoreNpc="True"')
    + '</RegionInfo>\r\n<RegionInfo Key="5">\r\n' + _spawn(7, "20,0,30") + "</RegionInfo>\r\n"
).encode()


def test_each_spawn_takes_the_region_it_stands_in() -> None:
    records = parse_regionclientdata(_XML)

    assert [(r["region_key"], r["character_id"], r["z"]) for r in records] == [(4, 7, 1175460.0), (4, 9, 3.0), (5, 7, 30.0)]
    assert [(r["spawn_start_hour"], r["spawn_end_hour"], r["is_hardcore_npc"]) for r in records[:2]] == [
        (None, None, False), (22, 2, True)
    ]


@pytest.mark.parametrize("data", [b"", b"<RegionInfo>", _XML.replace(b"dialogIndex", b"other"), _XML[_XML.index(b"\t"):]])
def test_a_file_without_regions_or_values_raises(data: bytes) -> None:
    with pytest.raises(ValueError):
        parse_regionclientdata(data)


def test_the_npc_tables_get_the_regions_and_the_first_spot_of_a_character() -> None:
    index = build_character_spawn_index(_XML)
    init_index(IndexKind.CHARACTER_SPAWN, index)

    assert index == {7: (2, 10, 1175460, 4, 5), 9: (1, 1, 3, 4)}
    fields = spawn_fields(7)
    assert (fields["spawn_count"], fields["spawn_x"], fields["spawn_z"]) == (2, 10, 1175460)
    assert spawn_cells(fields)[1] == "2"
    assert spawn_cells(spawn_fields(8)) == ["-", "-"]


def test_a_long_region_list_is_cut_in_the_cell_only() -> None:
    names = ["A", "B", "C", "D"]
    record = {"spawn_regions": ", ".join(names), "_spawn_regions": names, "spawn_count": 9}

    assert spawn_cells(record)[0].startswith("A, B, C")
    assert "(+1)" in spawn_cells(record)[0]
