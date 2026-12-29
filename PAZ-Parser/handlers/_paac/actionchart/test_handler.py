from __future__ import annotations

from dataclasses import replace
from typing import Any

import re

import pytest

from _common.string_hash import ascii_key_hash
from _paac.parser import SHARED_TABLES_NAME
from tests.framework import HandlerCase, HandlerResult, SchemaTest, TargetTest, case_id, run_case

_REQUIRED = [
    "action_hash", "action_name", "package_hash", "package_path", "animation",
    "transitions", "transition_indexes", "frame_event_indexes", "unknown_third_values", "unknown_fourth_rows",
    "unknown_fifth_rows", "unknown_sixth_rows", "unknown_first_data", "unknown_second_data",
]

# A cash shop object: one package with elements, so the action names come from the file itself.
CASH_CASE = HandlerCase(
    handler_name="c0000_pearl_active.paac",
    data_file="c0000_pearl_active.paac",
    companion_files={},
    loc_file=None,
    uses_loc=False,
    loc_fields=[],
    internal_path="character/binaryactionchart/cash/c0000_pearl_active.paac",
    tests=[
        SchemaTest(required_keys=[*_REQUIRED, "unknown_parameters"]),
        TargetTest(col="action_name", value="WAIT", expected={"package_path": "cash/c0000_pearl_active"}),
        TargetTest(col="action_hash", value=ascii_key_hash("WAIT"), expected={"action_name": "WAIT"}),
    ],
)

# A class chart without the shared tables file: names stay mostly empty, every package reads.
CLASS_CASE = HandlerCase(
    handler_name="elfaction_noweapon.paac",
    data_file="elfaction_noweapon.paac",
    companion_files={},
    loc_file=None,
    uses_loc=False,
    loc_fields=[],
    internal_path="character/binaryactionchart/pc/3_pew/elfaction_noweapon.paac",
    tests=[
        SchemaTest(required_keys=_REQUIRED),
        TargetTest(
            col="package_hash",
            value=ascii_key_hash("pc/vehicle/riding_ground/horse/elfaction_ridinghorse"),
            expected={"package_path": "pc/vehicle/riding_ground/horse/elfaction_ridinghorse"},
        ),
    ],
)


# A class chart with the shared tables file: each action takes the element its Element Link names.
CLASS_SHARED_CASE = replace(CLASS_CASE, companion_files={SHARED_TABLES_NAME: SHARED_TABLES_NAME}, tests=[])

# A family job chart: Model Animation frame events and elements with Element Records.
FAMILYJOB_CASE = HandlerCase(
    handler_name="familyjob_pew_normal.paac",
    data_file="familyjob_pew_normal.paac",
    companion_files={},
    loc_file=None,
    uses_loc=False,
    loc_fields=[],
    internal_path="character/binaryactionchart/creature/familyjob/familyjob_pew_normal.paac",
    tests=[
        SchemaTest(required_keys=[*_REQUIRED, "records", "guard_items", "unknown_parameters"]),
        TargetTest(col="action_name", value="WALK", expected={"package_path": "creature/familyjob/familyjob_pew_normal"}),
    ],
)


def _result(request: Any, case: HandlerCase, slot: str) -> HandlerResult:
    result = getattr(request.module, slot, None)
    if result is None:
        result = run_case(replace(case, tests=[]))
        setattr(request.module, slot, result)
    return result


@pytest.fixture(scope="module")
def cash_result(request: Any) -> HandlerResult:
    return _result(request, CASH_CASE, "_CASH_RESULT")


@pytest.fixture(scope="module")
def class_result(request: Any) -> HandlerResult:
    return _result(request, CLASS_CASE, "_CLASS_RESULT")


@pytest.fixture(scope="module")
def class_shared_result(request: Any) -> HandlerResult:
    return _result(request, CLASS_SHARED_CASE, "_CLASS_SHARED_RESULT")


@pytest.fixture(scope="module")
def familyjob_result(request: Any) -> HandlerResult:
    return _result(request, FAMILYJOB_CASE, "_FAMILYJOB_RESULT")


@pytest.mark.parametrize("spec", CASH_CASE.tests, ids=case_id)
def test_c0000_pearl_active_paac(spec: Any, cash_result: HandlerResult) -> None:
    cash_result.check(spec)


@pytest.mark.parametrize("spec", CLASS_CASE.tests, ids=case_id)
def test_elfaction_noweapon_paac(spec: Any, class_result: HandlerResult) -> None:
    class_result.check(spec)


def test_every_package_key_is_the_hash_of_its_path(class_result: HandlerResult) -> None:
    assert all(ascii_key_hash(r["package_path"]) == r["package_hash"] for r in class_result.records)


@pytest.mark.parametrize("spec", FAMILYJOB_CASE.tests, ids=case_id)
def test_familyjob_pew_normal_paac(spec: Any, familyjob_result: HandlerResult) -> None:
    familyjob_result.check(spec)


@pytest.mark.parametrize("slot", ["cash_result", "familyjob_result"])
def test_every_element_names_its_own_action(slot: str, request: Any) -> None:
    result: HandlerResult = request.getfixturevalue(slot)
    assert all(ascii_key_hash(r["action_name"]) == r["action_hash"] for r in result.records)


def test_every_class_chart_action_takes_its_shared_element(class_shared_result: HandlerResult) -> None:
    assert all(ascii_key_hash(r["action_name"]) == r["action_hash"] for r in class_shared_result.records)
    assert all("records" in r for r in class_shared_result.records)


def test_every_class_chart_action_has_the_named_parameters_and_action_data(class_shared_result: HandlerResult) -> None:
    fields = ("skill_no", "apply_sp", "sp_use_type", "action_type", "move_speed", "frame_count")
    assert all(all(field in r for field in fields) for r in class_shared_result.records)


@pytest.mark.parametrize("slot", ["cash_result", "familyjob_result"])
def test_every_transition_names_a_record_and_an_action_of_its_chart(slot: str, request: Any) -> None:
    result: HandlerResult = request.getfixturevalue(slot)
    names = {r["action_name"] for r in result.records}
    assert any(r["transitions"] for r in result.records)
    for r in result.records:
        assert [t["index"] for t in r["transitions"]] == r["transition_indexes"]
        for transition in r["transitions"]:
            target = transition["target_action"]
            assert target in names or any(re.fullmatch(rf"{re.escape(target)}_Idx\d+", name) for name in names)


def test_a_class_chart_without_records_lists_no_transitions(class_result: HandlerResult) -> None:
    assert not any(r["transitions"] for r in class_result.records)


def test_a_class_chart_action_takes_its_attacks_from_the_shared_file(class_shared_result: HandlerResult) -> None:
    attacking = [r for r in class_shared_result.records if r["attack_length"]]
    assert attacking
    assert all(len(r["attack_angle"]) == len(r["attack_length"]) for r in attacking)
    assert any(r["skill_no"] in r["attack_skill_no"] for r in attacking if r["skill_no"])
    assert all(0 <= angle <= 360 for r in attacking for angle in r["attack_angle"])


def test_a_class_chart_action_takes_its_effects_from_the_shared_file(class_shared_result: HandlerResult) -> None:
    records = class_shared_result.records
    assert any(r["effect_file"] for r in records)
    assert any(bone and bone.startswith("Bip01") for r in records for bone in r["effect_bone"])
    assert all(len(r["effect_bone"]) in (0, len(r["effect_file"])) for r in records)
    assert all(len(r["effect_switch_id"]) == len(r["effect_switch_type"]) for r in records)
    assert {"on", "off"} <= {name for r in records for name in r["effect_switch_type"]}


def test_a_class_chart_without_the_shared_file_has_no_attacks(class_result: HandlerResult) -> None:
    assert not any(r["attack_length"] for r in class_result.records)
