"""`servant.bss` / `servant.dbss`: base data of every servant, one variable-size record per character.

    u32 count | count x Row, back to back up to EOF

A row holds the Korean dev name, servant kind, tier, grade, coat colors,
breeding count, lifespan, prices, flags and two u8 lists of
`vehicleskill.dbss` keys (the skills the servant starts with, and the
stallion skills). The two character IDs a row starts with are u32 in Layout 3
(client 3561 on) and u16 in Layouts 2 and 1. Layout 1 is the `servant.dbss` of
clients 1421 to 2783, whose index points past the first copy of the ID.
Layouts in docs/file-formats/bss/servant_bss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import KeyLayout, character_key_layouts
from _common.client_versions import ClientRange, parse_with_layouts
from _common.record_reader import RecordReader


FILE_NAME = "servant.bss"

# Layout 1 has the rows of Layout 2, in a file named `servant.dbss`.
LAYOUTS = (
    *character_key_layouts(3, first_client=2794),
    KeyLayout(1, "H", (ClientRange(1421, 2783),)),
)

_COUNT = struct.Struct("<I")
# u8 servant_kind | u8 servant_kind_sub | u16 tier | u16 grade | u16 color1..3
# | u8 mating_count | u32 lifespan | i64 base_price | i64 price_per_level
# | u8 is_male | u8 is_display_gender | u8 servant_main_model
# | u8 is_mating_result | u8 is_trade | u8 link_count
# | i32 experience_per_one | u16 form_index | u8 basic_learn_skill_max_count
# | u32 basic_learn_skill_count
_BODY = struct.Struct("<BBHHHHHBIqqBBBBBBiHBI")
_BODY_FIELDS = (
    "servant_kind",
    "servant_kind_sub",
    "tier",
    "grade",
    "color1",
    "color2",
    "color3",
    "mating_count",
    "lifespan",
    "base_price",
    "price_per_level",
    "is_male",
    "is_display_gender",
    "servant_main_model",
    "is_mating_result",
    "is_trade",
    "link_count",
    "experience_per_one",
    "form_index",
    "basic_learn_skill_max_count",
    "basic_learn_skill_count",
)
assert len(_BODY_FIELDS) == len(_BODY.format) - 1
# A u8 and a counted u8 list after the basic skills, 0 and empty so far:
# u8 unknown | u32 count
_UNKNOWN_LIST_HEAD = struct.Struct("<BI")
# u32 reward_money_percent | u8 is_only_pcroom | u32 stallion_skill_count
_MIDDLE = struct.Struct("<IBI")
# u8 can_mix | u8 can_mating | u8 is_hide_equip | u8 servant_tier_upgrade
_TAIL = struct.Struct("<4B")


def _u8_list(reader: RecordReader, count: int) -> list[int]:
    return list(reader.unpack(struct.Struct(f"<{count}B")))


def _parse_row(reader: RecordReader, ids: struct.Struct, index: int) -> dict:
    character_id, character_id_dup = reader.unpack(ids)
    if character_id_dup != character_id:
        raise ValueError(
            f"{FILE_NAME} row {index} at 0x{reader.pos - ids.size:X} repeats "
            f"character {character_id_dup}, expected {character_id}"
        )
    name_kr = reader.text(wide=True)
    body = dict(zip(_BODY_FIELDS, reader.unpack(_BODY), strict=True))
    basic_keys = _u8_list(reader, body["basic_learn_skill_count"])
    unknown_basic_00, unknown_basic_01 = reader.unpack(_UNKNOWN_LIST_HEAD)
    unknown_basic_05 = _u8_list(reader, unknown_basic_01)
    reward_money_percent, is_only_pcroom, stallion_count = reader.unpack(_MIDDLE)
    stallion_keys = _u8_list(reader, stallion_count)
    can_mix, can_mating, is_hide_equip, servant_tier_upgrade = reader.unpack(_TAIL)
    return {
        "character_id": character_id,
        "name_kr": name_kr,
        **body,
        "basic_learn_skill_keys": basic_keys,
        "unknown_basic_learn_skill_keys_00": unknown_basic_00,
        "unknown_basic_learn_skill_keys_01": unknown_basic_01,
        "unknown_basic_learn_skill_keys_05": unknown_basic_05,
        "reward_money_percent": reward_money_percent,
        "is_only_pcroom": is_only_pcroom,
        "stallion_skill_count": stallion_count,
        "stallion_skill_keys": stallion_keys,
        "can_mix": can_mix,
        "can_mating": can_mating,
        "is_hide_equip": is_hide_equip,
        "servant_tier_upgrade": servant_tier_upgrade,
    }


def parse_servant_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout, in client order, that fits.

    Raises ValueError, naming where each layout broke, when none fits: a row
    runs past the file, a row's `character_id_dup` differs from its
    `character_id`, or bytes follow the last declared row.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_rows(data, struct.Struct(f"<2{layout.code}")))


def _parse_rows(data: bytes, ids: struct.Struct) -> list[dict]:
    reader = RecordReader(data, 0, len(data), FILE_NAME)
    (count,) = reader.unpack(_COUNT)
    records = [_parse_row(reader, ids, index) for index in range(count)]
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME}: {reader.remaining():,} bytes follow row {count}")
    return records
