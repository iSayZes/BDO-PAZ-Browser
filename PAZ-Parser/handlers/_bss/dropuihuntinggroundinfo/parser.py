"""`dropuihuntinggroundinfo.bss`: the hunting grounds of the drop item window.

    PABR | u32 count | count x variable-length row | string table
    | u32 string_table_start | u32 0

Each row lists the zone's region tab, filter categories, monsters, quests,
drop items, tags, regions and titles (each a u32 count and its values), then
its position, recommended and Total Stat AP / DP, node, Max AP Limit and
monster species. The monster keys are u32 in Layout 2 (client 3561 on) and u16 in
Layout 1. `_bss/dropuimaincategoryinfo/parser.py` maps the region
tab to a territory; `_bss/dropuitaginfo/parser.py` reads the tag colours.
Layouts in docs/file-formats/bss/dropuihuntinggroundinfo_bss.md.
"""

from __future__ import annotations

import struct

from _common.binary import u32
from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.pabr_strings import check_pabr, read_string_table, string_at, string_table_start
from _common.record_reader import RecordReader


FILE_NAME = "dropuihuntinggroundinfo.bss"

LAYOUTS = character_key_layouts(2, first_client=3321)

_HEADER_SIZE = 8

_U32 = struct.Struct("<I")
# u32 key | u32 main_category_key
_HEAD = struct.Struct("<II")
# f32 x 3 position | f32 recommended_ap | f32 recommended_dp | u32 node_key
# | f32 total_ap | f32 total_dp | u32 limited_ap | u32 limited_ap_apply_percent
# | u8 tribe_type
_TAIL = struct.Struct("<3fffIffIIB")


def _list(reader: RecordReader, value_format: str) -> list[int]:
    """A u32 count followed by that many values of `value_format` (`H` or `I`)."""
    (count,) = reader.unpack(_U32)
    return list(reader.unpack(struct.Struct(f"<{count}{value_format}")))


def _parse_row(reader: RecordReader, strings: list[str], monster_code: str) -> dict:
    """One row, whose `monster_ids` are of the struct code `monster_code`."""
    key, main_category_key = reader.unpack(_HEAD)
    sub_category_keys = _list(reader, "I")
    (name_ref,) = reader.unpack(_U32)
    monster_ids = _list(reader, monster_code)
    repeat_quest_keys = _list(reader, "I")
    sudden_quest_keys = _list(reader, "I")
    drop_item_ids = _list(reader, "I")
    tag_keys = _list(reader, "I")
    region_keys = _list(reader, "H")
    title_keys = _list(reader, "I")
    (
        pos_x, pos_y, pos_z,
        recommended_ap, recommended_dp, node_key,
        total_ap, total_dp, limited_ap, limited_ap_apply_percent,
        tribe_type,
    ) = reader.unpack(_TAIL)
    return {
        "key": key,
        "main_category_key": main_category_key,
        "sub_category_keys": sub_category_keys,
        "name_kr": string_at(strings, name_ref),
        "monster_ids": monster_ids,
        "repeat_quest_keys": repeat_quest_keys,
        "sudden_quest_keys": sudden_quest_keys,
        "drop_item_ids": drop_item_ids,
        "tag_keys": tag_keys,
        "region_keys": region_keys,
        "title_keys": title_keys,
        "pos_x": pos_x,
        "pos_y": pos_y,
        "pos_z": pos_z,
        "recommended_ap": recommended_ap,
        "recommended_dp": recommended_dp,
        "node_key": node_key,
        "total_ap": total_ap,
        "total_dp": total_dp,
        "limited_ap": limited_ap,
        "limited_ap_apply_percent": limited_ap_apply_percent,
        "tribe_type": tribe_type,
    }


def parse_hunting_ground_records(data: bytes) -> list[dict]:
    """Every hunting ground row in file order, with its Korean name resolved,
    read with the first layout, in client order, that fits.

    Raises ValueError on a bad magic, or when under both layouts a row runs into
    the string table or the rows end anywhere but where it starts.
    """
    check_pabr(data, FILE_NAME)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_rows(data, layout.code))


def _parse_rows(data: bytes, monster_code: str) -> list[dict]:
    rows_end = string_table_start(data)
    strings = read_string_table(data)

    records: list[dict] = []
    pos = _HEADER_SIZE
    for index in range(u32(data, 4)):
        reader = RecordReader(data, pos, rows_end, f"hunting ground row {index}")
        records.append(_parse_row(reader, strings, monster_code))
        pos = reader.pos
    if pos != rows_end:
        raise ValueError(
            f"{FILE_NAME} rows end at 0x{pos:X} but its string "
            f"table starts at 0x{rows_end:X}"
        )
    return records


def build_character_hunting_ground_index(data: bytes) -> dict[int, tuple[int, ...]]:
    """Map each character in a `monster_ids` list to the hunting ground keys that list it, ascending.

    For `IndexKind.CHARACTER_HUNTING_GROUNDS`: tables that store monster
    character keys (`monstergroup.dbss`) name the zones without opening this file.
    """
    grounds: dict[int, set[int]] = {}
    for record in parse_hunting_ground_records(data):
        for character_key in record["monster_ids"]:
            grounds.setdefault(character_key, set()).add(record["key"])
    return {character_key: tuple(sorted(keys)) for character_key, keys in grounds.items()}


def build_hunting_ground_name_kr_index(data: bytes) -> dict[int, str]:
    """Map each hunting ground key to its Korean name, for `IndexKind.HUNTING_GROUND_NAME_KR`.

    The fallback of `hunting_ground_name()` when LOC type 116 has no name.
    """
    return {record["key"]: record["name_kr"].strip() for record in parse_hunting_ground_records(data)}

