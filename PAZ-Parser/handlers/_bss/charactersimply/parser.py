"""`charactersimply.bss`: one fixed row per character template.

    PABR | u32 count | count x row | string table | u32 string_table_start | u32 0

Each row repeats a subset of the character's `characterstatic.dbss` fields
in another order and points into the string table for the model path, the
voice bank, the Korean name and title and the two scripts. Rows are 121
bytes in Layout 3 (client 3561 on, with a u32 character ID), 119 in Layout 2
(clients 3464 to 3537) and 121 in Layout 1 (clients 1762 to 2553). A file is
read with the first layout, in client order, whose rows end where the string
table starts and whose indexes point into it. The second check tells the two
121-byte rows apart. Full layout in
docs/file-formats/bss/charactersimply_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import whole_float
from _common.client_versions import ClientRange, parse_with_layouts
from _common.knowledge_script import knowledge_id_of
from _common.pabr_strings import check_pabr, fixed_row_offsets, read_string_table, string_at
from _common.vehicle_type import NO_VEHICLE_TYPE, NO_VEHICLE_TYPE_65, NO_VEHICLE_TYPE_OLD

FILE_NAME = "charactersimply.bss"

# (record key, struct code) in Layout 2 row order; None skips bytes that are
# always 0. A key ending in `_ref` is a string-table index, stored as the text
# under the key without `_ref`.
_LAYOUT_2_FIELDS: tuple[tuple[str | None, str], ...] = (
    ("character_id", "H"),
    ("is_giant", "B"),
    ("spawn_start_hour", "h"),
    ("spawn_end_hour", "h"),
    ("is_fixed", "B"),
    ("collect_drop_id", "H"),
    ("is_siege_tent", "B"),
    ("unknown_0b", "B"),
    ("is_client_ai", "B"),
    ("model_path_ref", "I"),
    ("model_path_hash", "I"),
    ("npc_kind", "B"),
    ("class_type", "B"),
    ("body_height", "f"),
    ("body_size", "f"),
    ("max_hp", "f"),
    ("attribute_type_mask", "Q"),
    ("loads_ai_script", "B"),
    ("is_talkable", "B"),
    ("is_tamable", "B"),
    ("is_opti_monster", "I"),
    ("is_render_shadow", "B"),
    ("use_default_audio", "B"),
    ("voice_bank_ref", "I"),
    ("has_char_navigation", "B"),
    ("is_carrier", "B"),
    ("vehicle_type", "B"),
    ("team_no", "h"),
    ("is_canon", "B"),
    ("is_hidden_name", "B"),
    ("is_live_collect", "i"),
    ("has_ai_script", "B"),
    ("name_kr_ref", "I"),
    ("title_kr_ref", "I"),
    ("has_condition", "B"),
    ("grade", "B"),
    ("is_hidden_hp", "B"),
    ("level", "I"),
    ("character_group", "h"),
    ("fusion_group_key", "I"),
    ("is_talk_to_die", "B"),
    ("character_siege_using_type", "B"),
    ("is_cannon", "B"),
    ("mini_game_type", "B"),
    ("action_script_ref", "I"),
    ("steal_drop_id", "H"),
    # unknown_63
    (None, "2x"),
    ("inventory_max", "B"),
    ("absolute_interaction", "B"),
    ("is_attacked_pvp_mode_only", "B"),
    ("vehicle_driver_ridable", "B"),
    ("vehicle_seat_count", "B"),
    ("condition_script_ref", "I"),
    ("vehicle_sub_type", "B"),
    ("is_guild_vehicle", "B"),
    ("use_item_target_condition_type", "B"),
    ("carriage_type", "B"),
    # text_no
    (None, "4x"),
    ("unknown_76", "B"),
)
# Layout 2 and 3 fields that Layout 1 rows do not store; their records hold None.
_LAYOUT_2_ONLY = ("unknown_76",)


def _layout_1_fields() -> tuple[tuple[str | None, str], ...]:
    """Layout 2 with a u32 after model_path_hash, no `unknown_63` after
    steal_drop_id, a zero byte after absolute_interaction and no `unknown_76`."""
    fields: list[tuple[str | None, str]] = []
    for key, code in _LAYOUT_2_FIELDS:
        follows_steal_drop_id = bool(fields) and fields[-1][0] == "steal_drop_id"
        if key in _LAYOUT_2_ONLY or (key is None and follows_steal_drop_id):
            continue
        fields.append((key, code))
        if key == "model_path_hash":
            fields.append(("simple_model_path_hash", "I"))
        elif key == "absolute_interaction":
            fields.append((None, "x"))
    return tuple(fields)


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    keys: tuple[str, ...]
    # vehicle_type of a character that is not a vehicle (`_common/vehicle_type.py`).
    no_vehicle_type: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


def _row_layout(
    number: int,
    fields: tuple[tuple[str | None, str], ...],
    no_vehicle_type: int,
    clients: tuple[ClientRange, ...],
) -> RowLayout:
    return RowLayout(
        number,
        struct.Struct("<" + "".join(code for _, code in fields)),
        tuple(key for key, _ in fields if key is not None),
        no_vehicle_type,
        clients,
    )


# Layout 2 with a u32 character ID.
_LAYOUT_3_FIELDS = (("character_id", "I"), *_LAYOUT_2_FIELDS[1:])

# Newest first.
LAYOUTS = (
    _row_layout(3, _LAYOUT_3_FIELDS, NO_VEHICLE_TYPE, (ClientRange(3561),)),
    _row_layout(2, _LAYOUT_2_FIELDS, NO_VEHICLE_TYPE_65, (ClientRange(3464, 3537),)),
    _row_layout(1, _layout_1_fields(), NO_VEHICLE_TYPE_OLD, (ClientRange(1762, 2553),)),
)
assert [layout.row.size for layout in LAYOUTS] == [121, 119, 121]

_REF_SUFFIX = "_ref"
_FLOAT_KEYS = frozenset({"body_height", "body_size", "max_hp"})


def _record(values: tuple, strings: list[str], layout: RowLayout) -> dict:
    record: dict = dict.fromkeys(_LAYOUT_2_ONLY)
    for key, value in zip(layout.keys, values):
        if key.endswith(_REF_SUFFIX):
            record[key.removesuffix(_REF_SUFFIX)] = string_at(strings, value)
        elif key in _FLOAT_KEYS:
            record[key] = whole_float(value)
        else:
            record[key] = value
    # None where the layout's value means "not a vehicle".
    if record["vehicle_type"] == layout.no_vehicle_type:
        record["vehicle_type"] = None
    record["knowledge_id"] = knowledge_id_of(record["action_script"])
    return record


def _checked_rows(data: bytes, string_count: int, layout: RowLayout) -> tuple[RowLayout, list[tuple]]:
    """`layout` and the values of every row. Raises ValueError when the rows do not fit it."""
    rows = [layout.row.unpack_from(data, offset) for offset in fixed_row_offsets(data, layout.row.size, FILE_NAME)]
    ref_positions = [index for index, key in enumerate(layout.keys) if key.endswith(_REF_SUFFIX)]
    for row in rows:
        if any(row[position] >= string_count for position in ref_positions):
            raise ValueError(f"character {row[0]} points past the {string_count:,} strings")
    return layout, rows


def parse_charactersimply_records(data: bytes) -> list[dict]:
    """Every row in file order, its string-table indexes resolved to text.

    Raises ValueError on a bad magic, or when no layout's rows end where the
    string table starts and point into it: then the row has changed and every
    field is suspect.
    """
    check_pabr(data, FILE_NAME)
    strings = read_string_table(data)
    layout, rows = parse_with_layouts(
        LAYOUTS, FILE_NAME, lambda layout: _checked_rows(data, len(strings), layout)
    )
    return [_record(row, strings, layout) for row in rows]
