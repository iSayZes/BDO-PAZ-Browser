from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from _common.lookup_index import IndexKind
from tests.framework import (
    HandlerCase,
    HandlerResult,
    RangeTest,
    SchemaTest,
    TargetTest,
    case_id,
    run_case,
)

from .parser import LAYOUTS, FileLayout, SkillCell, Tab, parse_ui_skillgroup

_COMPANIONS = {"skillgroup.bss": "skillgroup.bss", "stringtable.bss": "stringtable.bss"}
_CLASS_TYPE_DRAKANIA = 7
# Granted by Taebaek's Belt; every class lists it in the Ascension Skill tab.
_BLESSING_OF_TAEBAEK_GROUP = 186
# Drakania awakening: the Main Skills entry usable with the Elvia weapon buff,
# and the two Tip of the Scale groups, one per blood tab.
_ELVIA_EDICT_UNBOUND_GROUP = 12607
_HEXEBLOOD_TIP_OF_THE_SCALE_GROUP = 12568
_DRAGONBLOOD_TIP_OF_THE_SCALE_GROUP = 12583
_BLESSING_OF_TAEBAEK_SKILL = 10189
_BLESSING_OF_TAEBAEK_ICON = "ui_texture/icon/new_icon/04_pc_skill/01_pc_skill/00_common/common_skill_10189.dds"
_SUBGROUP_MAIN = 0
_SUBGROUP_HEXEBLOOD = 1
_SUBGROUP_DRAGONBLOOD = 2

_REQUIRED_KEYS = [
    "class_type", "class", "subgroup", "tab", "card_column", "card_column_label",
    "row", "column", "group_no", "skill_no", "icon_path", "skill", "root_skill_group_no",
]


def _window_case(window: str, tests: list) -> HandlerCase:
    name = f"ui_skillgroup_{window}.bss"
    return HandlerCase(
        handler_name=name,
        data_file=name,
        companion_files=_COMPANIONS,
        loc_file="languagedata_en.loc",
        uses_loc=True,
        loc_fields=["Class", "Tab", "Skill"],
        internal_path=f"gamecommondata/binary/{name}",
        lookup_indexes={IndexKind.SKILL_ICON: {_BLESSING_OF_TAEBAEK_SKILL: _BLESSING_OF_TAEBAEK_ICON}},
        tests=tests,
    )


COMBAT_CASE = _window_case("combat", [
    SchemaTest(required_keys=_REQUIRED_KEYS),
    RangeTest(col="card_column", min_val=0, max_val=2),
    RangeTest(col="class_type", min_val=0, max_val=100),
    TargetTest(
        col="group_no",
        value=_BLESSING_OF_TAEBAEK_GROUP,
        expected={"tab": "Ascension Skill", "skill": "Blessing of Taebaek", "icon_path": _BLESSING_OF_TAEBAEK_ICON},
    ),
])

AWAKENING_CASE = _window_case("awakening", [
    SchemaTest(required_keys=_REQUIRED_KEYS),
    RangeTest(col="card_column", min_val=0, max_val=2),
    TargetTest(
        col="group_no",
        value=_ELVIA_EDICT_UNBOUND_GROUP,
        expected={"class_type": _CLASS_TYPE_DRAKANIA, "subgroup": _SUBGROUP_MAIN, "tab": "Main Skills"},
    ),
    TargetTest(
        col="group_no",
        value=_HEXEBLOOD_TIP_OF_THE_SCALE_GROUP,
        expected={"class_type": _CLASS_TYPE_DRAKANIA, "subgroup": _SUBGROUP_HEXEBLOOD},
    ),
    TargetTest(
        col="group_no",
        value=_DRAGONBLOOD_TIP_OF_THE_SCALE_GROUP,
        expected={"class_type": _CLASS_TYPE_DRAKANIA, "subgroup": _SUBGROUP_DRAGONBLOOD},
    ),
])


def _result(request: Any, attr: str, case: HandlerCase) -> HandlerResult:
    result = getattr(request.module, attr, None)
    if result is None:
        result = run_case(replace(case, tests=[]))
        setattr(request.module, attr, result)
    return result


@pytest.fixture(scope="module")
def combat_result(request: Any) -> HandlerResult:
    return _result(request, "_COMBAT_RESULT", COMBAT_CASE)


@pytest.fixture(scope="module")
def awakening_result(request: Any) -> HandlerResult:
    return _result(request, "_AWAKENING_RESULT", AWAKENING_CASE)


@pytest.mark.parametrize("spec", COMBAT_CASE.tests, ids=case_id)
def test_ui_skillgroup_combat_bss(spec: Any, combat_result: HandlerResult) -> None:
    combat_result.check(spec)


@pytest.mark.parametrize("spec", AWAKENING_CASE.tests, ids=case_id)
def test_ui_skillgroup_awakening_bss(spec: Any, awakening_result: HandlerResult) -> None:
    awakening_result.check(spec)


def test_records_follow_the_skill_window_order(awakening_result: HandlerResult) -> None:
    order = [
        (r["class_type"], r["subgroup"], r["card_column"], r["row"], r["column"])
        for r in awakening_result.records
    ]
    assert order == sorted(order)


@pytest.mark.parametrize("result_name", ["combat_result", "awakening_result"])
def test_every_placed_group_is_a_skill_group(result_name: str, request: Any) -> None:
    # Every group a grid places is in skillgroup.bss, so each cell has a skill.
    result: HandlerResult = request.getfixturevalue(result_name)
    assert all(r["skill_no"] is not None for r in result.records)


_RANGER = 4
_GROUP = 596
_ROOT_GROUP = 563
_MAIN_SKILLS_KEY = "LUA_SKILLTREE_PANEL_NAME0"
_TAB_SUBGROUP = 1


def _cell(cell_type: int, group_no: int, layout: FileLayout) -> bytes:
    if layout.cell is None:
        return struct.pack("<IBHBB", 1, cell_type, group_no, 0, _TAB_SUBGROUP)
    rest = (0, _TAB_SUBGROUP, 0) if layout.has_shared_tabs else ()
    return layout.cell.pack(cell_type, group_no, *rest)


def _window_file(layout: FileLayout) -> bytes:
    """One Ranger grid of 2 columns and 2 rows as the doc writes `layout`, a skill group in its third cell."""
    grid = struct.pack("<BII", _RANGER, 2, 2) + b"".join(_cell(kind, no, layout) for kind, no in ((1, 0), (12, 0), (2, _GROUP), (1, 0)))
    body = b"PABR" + struct.pack("<I", 1) + grid
    tab = struct.pack("<IB", 0, _TAB_SUBGROUP)
    if layout.has_class_tabs:
        body += struct.pack("<IBQ", 1, _RANGER, 1) + tab
    elif layout.has_shared_tabs:
        body += struct.pack("<I", 1) + tab
    if layout.has_class_table:
        body += struct.pack("<I5H", 5, 0, 0, 0, 0, _ROOT_GROUP)
    key = _MAIN_SKILLS_KEY.encode()
    return body + struct.pack("<IBI", 1, 0, len(key)) + key + struct.pack("<II", len(body), 0)


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout_{layout.number}")
def test_each_layout_reads_its_grid_and_tabs(layout: FileLayout) -> None:
    has_tabs = layout.has_class_tabs or layout.has_shared_tabs

    window = parse_ui_skillgroup(_window_file(layout))

    (grid,) = window.grids
    subgroup = _TAB_SUBGROUP if has_tabs else None
    assert (grid.class_type, grid.cells) == (_RANGER, (SkillCell(row=0, column=1, group_no=_GROUP, subgroup=subgroup),))
    assert window.tabs == ({_RANGER: (Tab(_MAIN_SKILLS_KEY, _TAB_SUBGROUP),)} if has_tabs else {})
    assert window.root_skill_group_nos == ((0, 0, 0, 0, _ROOT_GROUP) if layout.has_class_table else ())


def test_fields_short_of_the_string_table_are_rejected() -> None:
    data = _window_file(LAYOUTS[0])
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_ui_skillgroup(data[:8] + b"\x01" + data[8:])
