from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from tests.framework import (
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    RangeTest,
    SchemaTest,
    TargetTest,
    case_id,
    header_count,
    run_case,
)

from .display import effect_sort_values, format_effect, format_effect_type
from .handler import PlantWorkerPassiveSkillBssHandler
from .parser import LAYOUTS, NO_EFFECT_TYPE, SkillLayout, parse_plantworkerpassiveskill_records


_ICON_FOLDER = "/New_UI_Common_forLua/Skill/WorkerSkill/"
_ADEPT_WORKER = 1012


CASE = HandlerCase(
    handler_name="plantworkerpassiveskill.bss",
    data_file="plantworkerpassiveskill.bss",
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["Name", "Description"],
    internal_path="gamecommondata/binary/plantworkerpassiveskill.bss",
    tests=[
        SchemaTest(
            required_keys=[
                "slot",
                "skill_id",
                "duplicate_skill_id",
                "inline_name",
                "display_name",
                "icon_path",
                "inline_description",
                "display_description",
                "acquisition_weight",
                "effect_type",
                "second_effect_type",
                "third_effect_type",
                "effects",
                "unknown_third_effect_00",
            ],
        ),
        DeclaredCountTest(declared=header_count(offset=4)),
        # Zero in every record; a stride slip lands data on them.
        RangeTest(col="unknown_14", min_val=0, max_val=0),
        RangeTest(col="unknown_third_effect_00", min_val=0, max_val=0),
        TargetTest(
            col="skill_id",
            value=1603,
            expected={
                "duplicate_skill_id": 1603,
                "display_name": "Wings C",
                "icon_path": f"{_ICON_FOLDER}1303.dds",
                "effect_type": 0,
            },
        ),
        TargetTest(
            col="skill_id",
            value=1910,
            expected={
                "icon_path": f"{_ICON_FOLDER}1910.dds",
                "effect_type": 6,
            },
        ),
        TargetTest(
            col="skill_id",
            value=1203,
            expected={"display_name": "Thrifty C", "effect_type": 1},
        ),
        # The one skill with two effects, Move Speed and Work Speed.
        TargetTest(
            col="skill_id",
            value=_ADEPT_WORKER,
            expected={
                "display_name": "Adept Worker",
                "icon_path": f"{_ICON_FOLDER}1012_N.dds",
                "effect_type": 0,
                "second_effect_type": 0,
                "third_effect_type": NO_EFFECT_TYPE,
            },
        ),
    ],
)


@pytest.fixture(scope="module")
def plantworkerpassiveskill_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_plantworkerpassiveskill_bss(
    spec: Any,
    plantworkerpassiveskill_result: HandlerResult,
) -> None:
    plantworkerpassiveskill_result.check(spec)


def test_a_skill_lists_one_effect_per_type(plantworkerpassiveskill_result: HandlerResult) -> None:
    for record in plantworkerpassiveskill_result.records:
        types = (record["effect_type"], record["second_effect_type"], record["third_effect_type"])
        assert [effect["effect_type"] for effect in record["effects"]] == [
            kind for kind in types if kind != NO_EFFECT_TYPE
        ]


def test_both_effects_of_adept_worker_show(plantworkerpassiveskill_result: HandlerResult) -> None:
    (skill,) = [r for r in plantworkerpassiveskill_result.records if r["skill_id"] == _ADEPT_WORKER]
    html = PlantWorkerPassiveSkillBssHandler().render_records_page([skill], 0, 1)
    assert "Move Speed<br>Work Speed" in html


def test_packing_skill_targets_its_category(plantworkerpassiveskill_result: HandlerResult) -> None:
    (skill,) = [r for r in plantworkerpassiveskill_result.records if r["skill_id"] == 1910]
    assert [effect["effect_target"] for effect in skill["effects"]] == [9001]


# (effect_type, effect_target, effect_value_a, effect_value_b) -> (Target, Effect A, Effect B)
# as shown; the values match the skills' English descriptions.
@pytest.mark.parametrize(
    ("params", "shown"),
    [
        ((0, 0, 2_000_000, 1), ("Work Speed", "+2", "-")),  # 1006 Masterly
        ((0, 0, 70_000, 0), ("Move Speed", "+7%", "-")),  # 1302
        ((0, 0, 7_000, 2), ("Luck", "+0.7", "-")),  # 1502
        ((0, 9, 5_000_000, 1), ("Cannon/Siege Weapon Work Speed", "+5", "-")),  # 1009 Siege Knowledge
        ((1, 7_000, 1_000_000, 1_000_000), ("-", "0.7%", "100%")),  # 1203 Thrifty C
        ((2, 1, 200_000, 0), ("Work Speed", "+0.2", "-")),  # 1902 Craftsmanship
        ((2, 0, 5_000, 0), ("Move Speed", "+0.5%", "-")),  # 1901 Leg Work
        ((6, 5004, 3, 0), ("Siege Weapons", "+3", "-")),  # 1923
        ((6, 9999, 3, 0), ("9999", "+3", "-")),  # a category not seen yet
    ],
)
def test_effect_cells_show_in_game_units(
    params: tuple[int, int, int, int], shown: tuple[str, str, str]
) -> None:
    assert tuple(format_effect(*params)) == shown


# Each column sorts by the raw number its cell shows; a dash cell sorts by None.
@pytest.mark.parametrize(
    ("params", "sorted_by"),
    [
        ((0, 9, 5_000_000, 1), (9, 5_000_000, None)),  # 1009 Siege Knowledge
        ((1, 7_000, 1_000_000, 1_000_000), (None, 7_000, 1_000_000)),  # 1203 Thrifty C
        ((2, 1, 200_000, 0), (1, 200_000, None)),  # 1902 Craftsmanship
        ((6, 5004, 3, 0), (5004, 3, None)),  # 1923
        ((9, 4, 5, 6), (4, 5, 6)),  # a type not seen yet shows every raw value
    ],
)
def test_effect_sort_values_match_cells(
    params: tuple[int, int, int, int], sorted_by: tuple[int | None, int, int | None]
) -> None:
    assert tuple(effect_sort_values(*params)) == sorted_by


@pytest.mark.parametrize(
    ("effect_type", "label"),
    [(0, "Flat Stats"), (1, "Full Refund"), (2, "Stats per Level Up"), (6, "Extra Work"), (9, "9")],
)
def test_effect_type_names(effect_type: int, label: str) -> None:
    assert format_effect_type(effect_type) == label


_TEXTS = ("이름", "a.dds", "설명")
_NO_EFFECT = NO_EFFECT_TYPE


def _skill_file(layout: SkillLayout, types: tuple[int, int, int], effects: list[tuple[int, int, int, int]]) -> bytes:
    """A file of `layout` with one skill, 1012, whose texts are `_TEXTS`."""
    texts = [text.encode("utf-16-le") for text in _TEXTS]
    row = struct.pack("<HH", 1012, 1012)
    if layout.is_pabr:
        row += struct.pack("<III", 0, 1, 2)
    else:
        row += b"".join(struct.pack("<Q", len(text)) + raw for text, raw in zip(_TEXTS, texts))
    row += struct.pack("<II", 30, 0)
    if layout.has_effects:
        row += struct.pack("<III", *types) + b"".join(struct.pack("<IIII", *effect) for effect in effects)
    if layout.has_tail:
        row += struct.pack("<I", 0)
    if not layout.is_pabr:
        return struct.pack("<I", 1) + row
    strings = struct.pack("<I", len(texts)) + b"".join(struct.pack("<BI", 1, len(raw)) + raw for raw in texts)
    return b"PABR" + struct.pack("<I", 1) + row + strings + struct.pack("<II", 8 + len(row), 0)


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout {layout.number}")
def test_every_layout_reads_the_same_skill(layout: SkillLayout) -> None:
    effects = [(0, 0, 70_000, 0), (0, 0, 2_000_000, 1)]

    (skill,) = parse_plantworkerpassiveskill_records(_skill_file(layout, (0, 0, _NO_EFFECT), effects))

    assert (skill["skill_id"], skill["acquisition_weight"]) == (1012, 30)
    assert (skill["inline_name"], skill["icon_path"], skill["inline_description"]) == _TEXTS
    expected = effects if layout.has_effects else []
    assert [tuple(effect.values()) for effect in skill["effects"]] == expected


def test_an_effect_of_another_type_than_the_row_gives_raises() -> None:
    data = _skill_file(LAYOUTS[0], (0, _NO_EFFECT, _NO_EFFECT), [(1, 0, 70_000, 0)])
    with pytest.raises(ValueError, match="skill 1012 has an effect of type 1, not 0"):
        parse_plantworkerpassiveskill_records(data)
