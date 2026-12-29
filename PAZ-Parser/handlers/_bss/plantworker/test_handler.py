from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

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

from _common.worker import (
    LUCK_SCALE,
    MOVE_SPEED_SCALE,
    WORK_SPEED_SCALE,
    WorkerGrade,
    format_stat,
    worker_grade,
    worker_name_cell,
    worker_species_label,
    worker_species_text,
)

from .handler import PlantWorkerBssHandler
from .parser import LAYOUTS, parse_plantworker_records


_ICON_FOLDER = "New_UI_Common_forLua/Widget/WorldMap/WorkerIcon/"

CASE = HandlerCase(
    handler_name="plantworker.bss",
    data_file="plantworker.bss",
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["Name"],
    internal_path="gamecommondata/binary/plantworker.bss",
    tests=[
        SchemaTest(
            required_keys=[
                "slot",
                "worker_id",
                "next_worker_id",
                "name",
                "worker_grade",
                "lop_exchange_key",
                "pest_control_exchange_key",
                "move_speed",
                "stamina",
                "luck",
                "icon_index",
                "icon_path",
                "base_work_speed",
                "default_skill_key",
                "default_skill",
                "is_sellable",
                "sell_prices",
                "work_speeds",
                "level_exp",
                "skill_group_chances",
                "upgrade_chances",
                "worker_species",
                "worker_species_text",
            ],
        ),
        DeclaredCountTest(declared=header_count(offset=4)),
        TargetTest(
            col="worker_id",
            value=8047,
            expected={
                "name": "Dokkebi Worker",
                "worker_species_text": "Dokkebi",
                "worker_grade": WorkerGrade.BASE,
                "next_worker_id": 8048,
                "icon_path": f"{_ICON_FOLDER}Morning_Dokev01.dds",
            },
        ),
        TargetTest(
            col="worker_id",
            value=7502,
            expected={
                "name": "Giant Worker",
                "next_worker_id": 7551,
                "icon_path": f"{_ICON_FOLDER}Worker_Giant01.dds",
            },
        ),
        TargetTest(
            col="worker_id",
            value=7504,
            expected={
                "name": "Goblin Worker",
                "worker_species_text": "Goblin",
                "next_worker_id": 7552,
                "icon_path": f"{_ICON_FOLDER}Worker_Goblin01.dds",
            },
        ),
        # Named workers have their own pruning exchange. The game shows them yellow.
        TargetTest(col="worker_id", value=7614, expected={"name": "Acher", "worker_grade": WorkerGrade.NAMED}),
        TargetTest(col="worker_id", value=8045, expected={"name": "Torres", "worker_grade": WorkerGrade.ARTISAN}),
        TargetTest(col="worker_id", value=7501, expected={"worker_grade": WorkerGrade.NAIVE}),
        TargetTest(col="worker_id", value=8000, expected={"worker_grade": WorkerGrade.NAIVE}),
    ],
)


@pytest.fixture(scope="module")
def plantworker_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_plantworker_bss(spec: Any, plantworker_result: HandlerResult) -> None:
    plantworker_result.check(spec)


@pytest.mark.parametrize(
    ("lop_exchange_key", "worker_id", "name", "grade"),
    [
        (28023, 7501, "Naive Worker", WorkerGrade.NAIVE),
        (28023, 7504, "Goblin Worker", WorkerGrade.BASE),
        (28023, 8000, "QA Super Worker", WorkerGrade.NAIVE),
        (28024, 8007, "Demibeast Worker", WorkerGrade.NAIVE),
        (28024, 8013, "Skilled Papu Worker", WorkerGrade.SKILLED),
        (28025, 8008, "Demibeast Professional Worker", WorkerGrade.PROFESSIONAL),
        (28026, 8045, "Torres", WorkerGrade.ARTISAN),
        (28027, 7614, "Acher", WorkerGrade.NAMED),
        (28027, 7614, "", WorkerGrade.NAMED),
        (1, 7614, "Acher", None),
        (None, 7614, "Acher", None),
    ],
)
def test_worker_grade_from_pruning_exchange(
    lop_exchange_key: int | None, worker_id: int, name: str, grade: WorkerGrade | None
) -> None:
    assert worker_grade(lop_exchange_key, worker_id, name) == grade


def test_worker_name_cell_colors_by_grade() -> None:
    assert worker_name_cell("Artisan Goblin Worker", WorkerGrade.ARTISAN) == (
        '<span class="worker-grade-4">Artisan Goblin Worker</span>'
    )
    assert worker_name_cell("Tiny <Nose>", None) == "Tiny &lt;Nose&gt;"
    assert worker_name_cell(None, None) == "-"


def test_format_stat_uses_the_in_game_scales() -> None:
    # A base Giant Worker as stored: work speed 30.00, move speed 2.00, luck 5.00 in game.
    assert format_stat(30_000_000, WORK_SPEED_SCALE) == "30.00"
    assert format_stat(200, MOVE_SPEED_SCALE) == "2.00"
    assert format_stat(50_000, LUCK_SCALE) == "5.00"
    assert format_stat(None, LUCK_SCALE) == "-"


def test_every_species_word_is_in_a_worker_name(plantworker_result: HandlerResult) -> None:
    """The species names come from the worker names, so each has a "Goblin Worker" of its value."""
    named = {(r["worker_species_text"], r["name"]) for r in plantworker_result.records}
    species = {text for text, _name in named}
    assert None not in species
    assert {text for text in species if (text, f"{text} Worker") not in named} == set()


@pytest.mark.parametrize(
    ("lang", "label", "text"),
    [
        ("en", "Worker Race", "Goblin, Shellfolk"),
        ("de", "Arbeiterrasse", "Goblin, Dachträger"),
        ("fr", "Race de l'ouvrier", "Gobelin, Tortue"),
        ("sp", "Raza del trabajador", "Goblin, Tortuga"),
        ("ru", "Раса рабочего", "Гоблин, Черепаха"),
        ("kr", "일꾼 종족", "고블린, 거북이"),
    ],
)
def test_species_show_in_the_user_language(lang: str, label: str, text: str) -> None:
    assert worker_species_label(lang) == label
    assert worker_species_text(lang, (0, 8)) == text


def test_a_species_without_a_name_shows_its_number() -> None:
    assert worker_species_text("en", (6, 36)) == "Dokkebi, 36"
    assert worker_species_text("en", ()) is None


def test_species_is_a_sortable_column() -> None:
    assert "worker_species_text" in PlantWorkerBssHandler().sortable_fields()


_LEVELS_BY_LAYOUT = {8: 41, 7: 41, 6: 41, 5: 31, 4: 31, 3: 31, 2: 31, 1: 31}
_WORK_SPEEDS = [0, 0, 30_000_000, 0, 0, 30_000_001, 30_000_002, 0, 30_000_003]
_SKILL_GROUP_CHANCES = [0, 500_000, 350_000, 150_000, 0, 0]
_GIANT = 2
_HEAD = {
    "worker_id": 7502,
    "next_worker_id": 7551,
    "default_skill_key": 2012,
    "lop_exchange_key": 28023,
    "pest_control_exchange_key": 28028,
    "move_speed": 200,
    "stamina": 25,
    "luck": 50_000,
    "is_sellable": 1,
}


def _worker(number: int) -> dict:
    """The synthetic worker as the parser returns it on Layout `number`, without its icon."""
    levels = _LEVELS_BY_LAYOUT[number]
    return {
        "slot": 0,
        **_HEAD,
        "sell_prices": [5_000_000 + level for level in range(levels)],
        "work_speeds": _WORK_SPEEDS,
        "base_work_speed": 30_000_000,
        "level_exp": [10 + level for level in range(levels)],
        "skill_group_chances": _SKILL_GROUP_CHANCES,
        "upgrade_chances": [900_000 + level for level in range(levels)],
        "worker_species": _GIANT if number >= 5 else None,
    }


def _row_parts(number: int) -> tuple[bytes, bytes, bytes, bytes]:
    """The worker's bytes without the icon: head, sell prices to level_exp, chances, species."""
    layout = next(layout for layout in LAYOUTS if layout.number == number)
    worker = _worker(number)
    levels = _LEVELS_BY_LAYOUT[number]
    speeds = struct.pack(f"<{levels}Q9I{levels}Q", *worker["sell_prices"], *_WORK_SPEEDS, *worker["level_exp"])
    chances = struct.pack(f"<6I{levels}I", *_SKILL_GROUP_CHANCES, *worker["upgrade_chances"])
    return layout.head.pack(*_HEAD.values()), speeds, chances, bytes([_GIANT] if number >= 5 else [])


@pytest.mark.parametrize("number", [8, 7, 6, 5, 4])
def test_every_table_layout_reads_the_same_worker(number: int) -> None:
    head, speeds, chances, species = _row_parts(number)
    row = head + struct.pack("<I", 1) + speeds + chances + species
    icons = b"".join(struct.pack("<BI", 0, len(path)) + path for path in (b"a.dds\0", b"b.dds\0"))
    data = b"PABR" + struct.pack("<I", 1) + row + struct.pack("<I", 2) + icons + struct.pack("<II", 8 + len(row), 0)

    assert parse_plantworker_records(data) == [{**_worker(number), "icon_index": 1, "icon_path": "b.dds"}]


@pytest.mark.parametrize("number", [3, 2, 1])
def test_every_inline_icon_layout_reads_the_same_worker(number: int) -> None:
    head, speeds, chances, _species = _row_parts(number)
    icon = struct.pack("<Q", 5) + b"b.dds"
    # Layout 1 stores the icon path after level_exp, the others before the sell prices.
    row = head + speeds + icon + chances if number == 1 else head + icon + speeds + chances

    assert parse_plantworker_records(struct.pack("<I", 1) + row) == [
        {**_worker(number), "icon_index": None, "icon_path": "b.dds"}
    ]


def test_the_skill_group_chances_add_up_to_one(plantworker_result: HandlerResult) -> None:
    """The six chances are millionths, and one of the groups is always picked."""
    assert {sum(record["skill_group_chances"]) for record in plantworker_result.records} == {1_000_000}


def test_only_sellable_workers_have_sell_prices(plantworker_result: HandlerResult) -> None:
    for record in plantworker_result.records:
        assert any(record["sell_prices"]) == bool(record["is_sellable"]), record["worker_id"]


def test_every_default_skill_has_a_name(plantworker_result: HandlerResult) -> None:
    for record in plantworker_result.records:
        assert bool(record["default_skill"]) == bool(record["default_skill_key"]), record["worker_id"]


def test_the_level_exp_never_falls(plantworker_result: HandlerResult) -> None:
    for record in plantworker_result.records:
        assert record["level_exp"] == sorted(record["level_exp"]), record["worker_id"]
