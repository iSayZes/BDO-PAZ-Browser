"""The effects an action shows and switches, read from its effect and switch frame events.

The structures are the Effect Data, Effect Attachment and Switch Fields of
docs/file-formats/other/actionchart_paac.md.
"""

from __future__ import annotations

import struct
from collections.abc import Mapping, Sequence
from dataclasses import dataclass

from .reader import ChartReader

# Where the Effect Data parameters hold the attachment count: byte 0x70, except in the
# 106-byte parameters of the charts older than client 1614.
_COUNT_INDEX = 0x70
_COUNT_INDEX_BY_SIZE: Mapping[int, int] = {0x6A: 0x67}
_ATTACHMENT_SIZE = 56
_BONE_OFFSET = 0x30
_BONE_SEPARATOR = " / "
# By switch type, as in the doc's Effect Switch Types. "turn" switches an effect that is on off, and the reverse.
_SWITCH_TYPES = ("on", "off", "off now", "turn", "play", "freeze", "hide", "visible")

EFFECT_FIELDS = ("effect_file", "effect_bone", "effect_switch_id", "effect_switch_type")


@dataclass(frozen=True)
class Effect:
    """The effect files one Effect Data names, and the bone of each attachment."""

    file: str
    bones: tuple[str, ...]


@dataclass(frozen=True)
class EffectSwitch:
    """The switch IDs one switch event names, and what it does with those effects."""

    switch_ids: tuple[str, ...]
    switch_type: int


def read_effect_data(reader: ChartReader) -> Effect:
    """Effect Data: two strings, the parameters, then the attachments one byte of them counts."""
    reader.raw(4)  # the switch ID, empty on the effect events
    file = reader.string()
    parameters = reader.block()
    index = _COUNT_INDEX_BY_SIZE.get(len(parameters), _COUNT_INDEX)
    count = parameters[index] if len(parameters) > index else 0
    attachments = reader.raw(_ATTACHMENT_SIZE * count)
    bones = (
        reader.string_at(struct.unpack_from("<I", attachments, _ATTACHMENT_SIZE * number + _BONE_OFFSET)[0])
        for number in range(count)
    )
    return Effect(file, tuple(bones))


def read_effect_switch(reader: ChartReader) -> EffectSwitch:
    """The first fields every kind of switch event has: the switch IDs, the type and a flag byte."""
    switch_ids = tuple(reader.string() for _ in range(reader.u8()))
    switch_type = reader.u8()
    reader.raw(1)
    return EffectSwitch(switch_ids, switch_type)


def _switch_type_name(switch_type: int) -> str:
    return _SWITCH_TYPES[switch_type] if switch_type < len(_SWITCH_TYPES) else str(switch_type)


def effect_fields(
    event_indexes: Sequence[int], effects: Mapping[int, Effect], switches: Mapping[int, EffectSwitch]
) -> dict[str, list[str | None]]:
    """The effect files, bones and switches of an action, in event order.

    Entry n of `effect_bone` belongs to effect n and entry n of
    `effect_switch_type` to switch ID n. An effect on no bone has None, and
    `effect_bone` is empty when no effect of the action has one.
    """
    shown = [effects[index] for index in event_indexes if index in effects]
    switched = [
        (switch_id, _switch_type_name(switches[index].switch_type))
        for index in event_indexes if index in switches
        for switch_id in switches[index].switch_ids
    ]
    bones = [_BONE_SEPARATOR.join(bone for bone in effect.bones if bone) or None for effect in shown]
    return {
        "effect_file": [effect.file or None for effect in shown],
        "effect_bone": bones if any(bones) else [],
        "effect_switch_id": [switch_id for switch_id, _ in switched],
        "effect_switch_type": [name for _, name in switched],
    }
