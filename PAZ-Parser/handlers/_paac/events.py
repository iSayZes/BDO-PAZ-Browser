"""Frame events of an action chart: a u8 type, a common base, then the type's fields.

Each kind below is one of the `... Fields` structures of
docs/file-formats/other/actionchart_paac.md, written as a list of reads, and
`event_types.py` has the kind of each type per layout. A number at the end of a
kind is the last client that reads it. `read_events()` keeps the blocks of the
attack events, which `attacks.py` decodes, and the effects and effect switches
of `effects.py`. It walks past everything else.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field

from .attacks import AttackBlocks
from .effects import Effect, EffectSwitch, read_effect_data, read_effect_switch
from .reader import ChartReader

# One read each: "string" (u32 table index), "u8" / "u16" / "u32", "block" (u64
# size + bytes), "rawN" (N bytes), "effect" (Effect Data), "names" (u8 count +
# string indexes), "bytes" (u8 count + bytes), "u16s" / "u32s" (u16 count + u16 or
# u32 values), "lists" (u64 count of U32 Lists).
_ATTACK = ("string", "string", "string", "u32", "block")
_ATTACK_ARROW = (*_ATTACK, *("string",) * 7, "block")
_SWITCH = ("names", "u8", "u8")
_ATTACK_CATCH = (*_ATTACK, "string", "string", "u8")
_BATTLE_FX = ("raw12", "u32")
_MODEL_ANIMATION = ("string", "string") + ("u32",) * 5

KINDS: Mapping[str, tuple[str, ...]] = {
    "base": (),
    "attack": _ATTACK,
    "attack_skill": (*_ATTACK, "block", "u8"),
    "attack_arrow": _ATTACK_ARROW,
    "attack_arrow_skill": (*_ATTACK_ARROW, "block", "u8", "u8"),
    "attack_arrow_skill_1183": (*_ATTACK_ARROW, "block", "u8"),
    "attack_catch_1381": (*_ATTACK, "string", "string"),
    "attack_catch_1784": _ATTACK_CATCH,
    "attack_catch": (*_ATTACK_CATCH, "u16"),
    "attack_skill_simple": (*_ATTACK, "block", "lists"),
    "attack_arrow_skill_simple": (*_ATTACK_ARROW, "block", "lists"),
    "attack_throw": ("u16",) * 5,
    "effect_1784": ("effect", "u8", "u8"),
    "effect": ("effect", "u8", "u8", "u8"),
    "effect_ground_1114": ("effect", "u8", "u8", "u8", "string", "u32"),
    "effect_ground_1784": ("effect", "u8", "u8", "string", "u32"),
    "effect_ground": ("effect", "u8", "u8", "u8", "string", "u32", "u8"),
    "switch": _SWITCH,
    "switch_chain": (*_SWITCH, "string", "string", "string", "block", "u8"),
    "switch_target": (*_SWITCH, "u8"),
    "switch_change": ("string", "string", "u8", "u8"),
    "data": ("block",),
    "camera_motion": ("raw12",),
    "camera_pulse": ("raw84",),
    "name": ("string",),
    "order_narrow": ("string", "u16s"),
    "order": ("string", "u32s"),
    "bubble": ("string", "u8"),
    "value": ("u32",),
    "two_values": ("u32", "u32"),
    "name_data": ("string", "block"),
    "sword_trail": ("string", "string", "block", "block"),
    "mesh": ("names", "u32", "u8"),
    "value_byte": ("u32", "u8"),
    "jump": ("u32", "u8"),
    "weapon": ("bytes",),
    "weapon_mesh": ("bytes", "u8"),
    "glitter": ("raw12", "string", "u8"),
    "sound_external": ("block", "string"),
    "camera": ("block", "u8"),
    "byte": ("u8",),
    "additive": ("string", "u32"),
    "two_bytes": ("u8", "u8"),
    "lua_event": ("u32", "u32", "u32", "u8", "u8"),
    "lua_event_1749": ("u32", "u32", "u8", "u8"),
    "decal": ("string", "block", "u8"),
    "light": ("raw12", "u32", "string", "u8"),
    "weather": ("raw16", "u32"),
    "pose": ("u32",) * 6 + ("u8",),
    "cannon_predict": ("string", "string", "string", "u8", "raw16", "u32", "block"),
    "cannon_predict_1280": ("string", "string", "string", "raw36", "u8"),
    "wave": ("u32",) * 6,
    "model_animation_1784": _MODEL_ANIMATION,
    "model_animation": (*_MODEL_ANIMATION, "u8"),
    "client_attack": ("u8", "u32", "raw24", "raw8", "u8"),
    "grenade": ("string", "raw12", "u32", "u32", "u32", "raw12", "u32", "u32"),
    "grenade_path": ("string", "u32", "u32", "u32", "raw12", "u8"),
    "grenade_path_1036": ("string", "u32", "u32", "u32", "raw12"),
    "battle_fx_1784": _BATTLE_FX,
    "battle_fx": (*_BATTLE_FX, "u32"),
    "cutscene": ("u8", "string", "u32"),
    "play_animation": ("u32",) * 5,
    "sound": ("string", "block"),
    "sound_kill": ("u8",),
    "casting": ("u32", "u32", "u8"),
    "attack_bounds": ("block", "raw33"),
}


def skip_condition_set(reader: ChartReader) -> None:
    """A Condition Set: two u32 flags, then a u16 list and a 16-byte list when they are set."""
    has_list, has_wide_list = reader.u32(), reader.u32()
    if has_list:
        reader.raw(2 * reader.count())
    if has_wide_list:
        reader.raw(16 * reader.count())


@dataclass(frozen=True)
class FrameEvents:
    """How many events a list has, and by event index the blocks of its attacks, its effects and its switches."""

    count: int = 0
    attacks: Mapping[int, AttackBlocks] = field(default_factory=dict)
    effects: Mapping[int, Effect] = field(default_factory=dict)
    switches: Mapping[int, EffectSwitch] = field(default_factory=dict)


def _read_blocks(reader: ChartReader, reads: tuple[str, ...]) -> AttackBlocks:
    """Walk an event's fields and keep its sized blocks."""
    blocks = []
    for read in reads:
        if read == "block":
            blocks.append(reader.block())
        else:
            _skip_read(reader, read)
    return tuple(blocks)


def _skip_read(reader: ChartReader, read: str) -> None:
    if read in ("string", "u32"):
        reader.raw(4)
    elif read == "u8":
        reader.raw(1)
    elif read == "u16":
        reader.raw(2)
    elif read == "block":
        reader.block()
    elif read.startswith("raw"):
        reader.raw(int(read[3:]))
    elif read == "effect":
        read_effect_data(reader)
    elif read == "names":
        reader.raw(4 * reader.u8())
    elif read == "bytes":
        reader.raw(reader.u8())
    elif read == "u16s":
        reader.raw(2 * reader.u16())
    elif read == "u32s":
        reader.raw(4 * reader.u16())
    elif read == "lists":
        for _ in range(reader.count()):
            reader.raw(4 * reader.count())
    else:
        raise ValueError(f"unknown frame event read {read!r}")


def read_events(reader: ChartReader, types: Mapping[int, str], base_size: int) -> FrameEvents:
    """Walk a u32-counted list of frame events, keeping its attacks, effects and effect switches.

    The last byte of an event's `base_size` bytes counts its Condition Sets.
    """
    count = reader.short_count()
    attacks: dict[int, AttackBlocks] = {}
    effects: dict[int, Effect] = {}
    switches: dict[int, EffectSwitch] = {}
    for index in range(count):
        start = reader.pos
        event_type = reader.u8()
        kind = types.get(event_type)
        if kind is None:
            raise ValueError(f"frame event type 0x{event_type:02X} at 0x{start:X} is unknown")
        reader.raw(4)
        base = reader.block()
        if len(base) != base_size:
            raise ValueError(f"frame event at 0x{start:X} has a {len(base)}-byte base, not {base_size}")
        for _ in range(base[-1]):
            skip_condition_set(reader)
        reads = KINDS[kind]
        if reads[: len(_ATTACK)] == _ATTACK:
            attacks[index] = _read_blocks(reader, reads)
            continue
        if reads[:1] == ("effect",):
            effects[index] = read_effect_data(reader)
            reads = reads[1:]
        elif reads[: len(_SWITCH)] == _SWITCH:
            switches[index] = read_effect_switch(reader)
            reads = reads[len(_SWITCH):]
        for read in reads:
            _skip_read(reader, read)
    return FrameEvents(count, attacks, effects, switches)
