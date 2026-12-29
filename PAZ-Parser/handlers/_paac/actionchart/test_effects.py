"""The effect fields of an action's record, from synthetic effect and switch events."""

from __future__ import annotations

import struct

import pytest

from _paac.actionchart.test_synthetic import _ANI_WAIT, _EMPTY, _FUNC, _PATH, _WAIT, _chart, _event
from _paac.effects import EFFECT_FIELDS, Effect, EffectSwitch, effect_fields
from _paac.layouts import LAYOUT_39
from _paac.parser import parse_chart


@pytest.mark.parametrize(("size", "count_index"), [(116, 0x70), (115, 0x70), (106, 0x67)])
def test_an_effect_event_gives_its_file_and_the_bone_of_each_attachment(size: int, count_index: int) -> None:
    parameters = bytearray(size)
    parameters[count_index] = 2
    attachments = b"".join(bytes(0x30) + struct.pack("<If", bone, 1.0) for bone in (_WAIT, _EMPTY))
    effect = struct.pack("<IIQ", _PATH, _FUNC, size) + bytes(parameters) + attachments + bytes(3)
    chart = parse_chart(_chart(LAYOUT_39, events=[_event(0x18, bytes(4)), _event(0x06, effect)]), "test.paac")
    assert chart.events.effects == {1: Effect("Test_Func", ("WAIT", ""))}


@pytest.mark.parametrize(("event_type", "rest"), [
    (0x08, b""),
    (0x0A, bytes(1)),
    (0x09, struct.pack("<IIIQ", _EMPTY, _EMPTY, _EMPTY, 0) + bytes(1)),
])
def test_every_kind_of_switch_event_gives_its_switch_ids(event_type: int, rest: bytes) -> None:
    switch = struct.pack("<BIIBB", 2, _WAIT, _ANI_WAIT, 1, 0) + rest
    chart = parse_chart(_chart(LAYOUT_39, events=[_event(event_type, switch)]), "test.paac")
    assert chart.events.switches == {0: EffectSwitch(("WAIT", "Ani_Wait"), 1)}


def test_entries_follow_the_event_order_and_stay_paired() -> None:
    effects = {3: Effect("CO_Empty", ("",)), 7: Effect("vSpark", ("Bip01", "Bip01 Spine1"))}
    switches = {4: EffectSwitch(("Aura_L", "Aura_R"), 0), 5: EffectSwitch(("Rope",), 1), 6: EffectSwitch(("New",), 99)}
    assert effect_fields([7, 5, 3, 4, 6], effects, switches) == {
        "effect_file": ["vSpark", "CO_Empty"],
        "effect_bone": ["Bip01 / Bip01 Spine1", None],
        "effect_switch_id": ["Rope", "Aura_L", "Aura_R", "New"],
        "effect_switch_type": ["off", "on", "on", "99"],
    }


def test_an_action_without_effects_has_every_field_empty() -> None:
    assert effect_fields([1], {}, {}) == {name: [] for name in EFFECT_FIELDS}
