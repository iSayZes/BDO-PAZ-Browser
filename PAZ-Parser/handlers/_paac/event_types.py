"""Frame event type -> kind per layout, each table as its changes to another one.

The kinds are the `KINDS` of events.py. The number in a name is a client the
table reads. The doc's Frame Event Types section names the classes.
"""

from __future__ import annotations

from collections.abc import Mapping

# Type id -> kind on client 1784, in id order (0x00 to 0xAB).
_TYPES_1784 = (
    "attack", "attack_skill", "attack_arrow", "attack_arrow_skill", "attack_catch_1784", "attack_throw",
    "effect_1784", "effect_ground_1784", "switch", "switch_chain", "switch_target", "base",
    "switch_change", "base", "data", "data", "data", "data", "camera_motion", "camera_pulse",
    "name", "name", "name", "bubble", "value", "two_values", "two_values", "data", "name_data",
    "sword_trail", "value", "value", "base", "mesh", "mesh", "jump", "weapon", "weapon",
    "weapon_mesh", "weapon_mesh", "data", "data", "data", "data", "data", "data", "glitter",
    "name_data", "data", "data", "data", "data", "sound_external", "data", "data", "data", "data",
    "data", "data", "data", "data", "data", "data", "data", "data", "data", "name_data", "name_data",
    "two_values", "two_values", "base", "base", "base", "base", "name", "data", "data", "value",
    "camera", "value", "camera", "value", "byte", "additive", "byte", "data", "base", "data", "data",
    "data", "data", "base", "data", "data", "data", "base", "base", "base", "base", "value", "value",
    "two_bytes", "base", "base", "base", "base", "base", "base", "value", "base", "base", "lua_event",
    "decal", "base", "base", "value", "byte", "value", "value", "two_values", "light", "weather",
    "base", "light", "byte", "data", "base", "base", "byte", "pose", "data", "base", "base", "base",
    "data", "cannon_predict", "base", "wave", "two_values", "two_values", "model_animation_1784", "base",
    "light", "base", "data", "attack_skill_simple", "attack_arrow_skill_simple", "base", "base",
    "base", "base", "base", "client_attack", "base", "grenade", "attack", "grenade_path", "byte",
    "value", "value", "base", "battle_fx_1784", "two_bytes", "base", "name_data", "data", "data", "data",
    "value", "cutscene", "base", "play_animation",
)
TYPES_1784: Mapping[int, str] = dict(enumerate(_TYPES_1784))

# The twelve types after 0xAB, which have no 1784 class.
_NEW_TYPES: Mapping[int, str] = {
    0xAC: "value",
    0xAD: "two_values",
    0xAE: "base",
    0xAF: "wave",
    0xB0: "two_values",
    0xB1: "two_values",
    0xB2: "value",
    0xB3: "name",
    0xB4: "two_values",
    0xB5: "byte",
    0xB6: "data",
    0xB7: "base",
}

# Layout 39 (client 3561 and later): the 1784 kinds with ten changed readers, and
# the types after 0xAB. 0x34 is Sound External.
TYPES_LIVE: Mapping[int, str] = {
    **TYPES_1784,
    0x04: "attack_catch",
    0x06: "effect",
    0x07: "effect_ground",
    **{kind: "order" for kind in range(0x14, 0x17)},
    0x30: "sound_kill",
    **{kind: "sound" for kind in range(0x31, 0x42) if kind != 0x34},
    0x6C: "casting",
    0x86: "attack_bounds",
    0x8C: "model_animation",
    0xA1: "battle_fx",
    **_NEW_TYPES,
}

# Layout 38 (clients 3454 to 3537): u16 character keys in the Order readers.
TYPES_3537: Mapping[int, str] = {
    **TYPES_LIVE,
    **{kind: "order_narrow" for kind in range(0x14, 0x17)},
}

# Layout 37 (clients 3387 to 3444): the 1784 Attack Catch reader.
TYPES_3444: Mapping[int, str] = {**TYPES_3537, 0x04: "attack_catch_1784"}

# Layout 36 (clients 3169 to 3381): the 1784 sound readers.
TYPES_3258: Mapping[int, str] = {
    **TYPES_3444,
    **{kind: "data" for kind in range(0x31, 0x42) if kind != 0x34},
}

# Layout 35 (clients 3133 to 3158): the 1784 Effect and Effect Ground readers.
TYPES_3158: Mapping[int, str] = {**TYPES_3258, 0x06: "effect_1784", 0x07: "effect_ground_1784"}

# Layouts 33 and 34 (clients 2834 to 3125): the 1784 StartCasting reader.
TYPES_2919: Mapping[int, str] = {**TYPES_3158, 0x6C: "value"}

# Layout 32 (clients 2703 to 2825): the 1784 Attack Bounds reader.
TYPES_2825: Mapping[int, str] = {**TYPES_2919, 0x86: "data"}

# Layouts 26 to 31 (clients 2407 to 2695): the 1784 Model Animation reader.
TYPES_2695: Mapping[int, str] = {**TYPES_2825, 0x8C: "model_animation_1784"}

# Layouts 24 and 25 (clients 2372 to 2401): 0xB4 without fields.
TYPES_2401: Mapping[int, str] = {**TYPES_2695, 0xB4: "base"}

# Layouts 18 to 20 (clients 1754 to 1933): the 1784 kinds and the types after 0xAB, seen from client 1790 on.
TYPES_1790: Mapping[int, str] = {**TYPES_1784, **_NEW_TYPES}

# Layout 21 (clients 1937 to 1980): the Order readers of Layout 38.
TYPES_1937: Mapping[int, str] = {**TYPES_1790, **{kind: "order_narrow" for kind in range(0x14, 0x17)}}

# Layouts 22 and 23 (clients 1985 to 2358): the Sound Kill reader of Layout 38.
TYPES_1985: Mapping[int, str] = {**TYPES_1937, 0x30: "sound_kill"}

# Layouts 16 and 17 (clients 1565 to 1749): a CallLuaEvent with one u32 less.
TYPES_1749: Mapping[int, str] = {**TYPES_1784, 0x6F: "lua_event_1749"}

# Clients up to 1559 had three more types below ResetUpper, so every type from there on is three higher.
_FIRST_MOVED_TYPE = 0x99
_MOVED_BY = 3
# Layouts 14 and 15 (clients 1504 to 1559).
TYPES_1559: Mapping[int, str] = {
    kind + (_MOVED_BY if kind >= _FIRST_MOVED_TYPE else 0): name for kind, name in TYPES_1749.items()
}

# Layouts 12 and 13 (clients 1439 to 1500): ShowBubbleBox is its string alone.
TYPES_1500: Mapping[int, str] = {**TYPES_1559, 0x17: "name"}

# Layout 11 (client 1433) and Layout 10 (clients 1421 to 1430): DecreaseSubResourcePoint before its data block.
TYPES_1433: Mapping[int, str] = {**TYPES_1500, 0xAA: "value_byte"}
TYPES_1430: Mapping[int, str] = {**TYPES_1500, 0xAA: "value"}

# Layout 8 (clients 1346 to 1381): an Attack Catch without its last u8. Layout 9 (1386 to 1417) has TYPES_1500.
TYPES_1381: Mapping[int, str] = {**TYPES_1500, 0x04: "attack_catch_1381"}

# Layout 7 (clients 1286 to 1341): CannonAttackBounds without its string.
TYPES_1341: Mapping[int, str] = {**TYPES_1381, 0xA7: "data"}

# Layout 6 (clients 1187 to 1280): 37 fixed bytes after the strings of PredictCannonAtkPos.
TYPES_1280: Mapping[int, str] = {**TYPES_1341, 0x87: "cannon_predict_1280"}

# Layout 5 (clients 1118 to 1183): one u8 less at the end of AttackArrowSkill.
TYPES_1183: Mapping[int, str] = {**TYPES_1280, 0x03: "attack_arrow_skill_1183"}

# Layouts 2 to 4 (clients 1044 to 1114): a third u8 after the Effect Data of Effect and EffectGround.
TYPES_1114: Mapping[int, str] = {**TYPES_1183, 0x06: "effect", 0x07: "effect_ground_1114"}

# Layout 1 (clients 979 to 1036): shorter UnsafenGrenade and PredGrenadePath.
TYPES_1036: Mapping[int, str] = {**TYPES_1114, 0x9E: "value", 0x9F: "grenade_path_1036"}
