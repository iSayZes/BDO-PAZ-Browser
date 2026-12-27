"""`buffsimply.bss`: a compact copy of `buff.dbss`, one fixed row per buff.

    PABR | u32 count | count x row | string table | u32 string_table_start | u32 0

Each row holds the buff ID, string-table indices for the icon path and
`effect_name`, `is_shown` and a few bytes copied from the `buff.dbss` stats and
tail blocks, among them `is_debuff`, `remove_on_dead` and the equipment type and
slot the buff needs. Rows are 32 bytes with a u32 `buff_id` in Layout 2 (client
3464 on) and 30 bytes with a u16 one in Layout 1 (clients 1311 to 3458); a file
is read with the first layout, in client order, whose rows end where the string
table starts. Full layout in docs/file-formats/bss/buffsimply_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.buff import buff_icon_path
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import fixed_row_offsets, read_string_table, string_at

FILE_NAME = "buffsimply.bss"


# After buff_id: u8 need_equip_type | u8 is_weapon | u8 is_sub_weapon
# | u8 is_extractable | u8 is_use_avatar_mesh | u8 range_type | u8 is_two_handed
# | u8 equip_slot | u8 enchant_fail_type | u32 effect_name_ref
# | u8 is_debuff | u32 unknown_12_ref | u8 remove_on_dead | u8 is_shown
# | u32 display_order | u32 icon_ref
# The eight bytes after need_equip_type follow from it (itemenchant_dbss.md,
# Equip Type Bytes); 46 (47 from client 3561 on) is the `equip_slot` of no slot. unknown_12_ref is a string-table index like icon_ref (the client
# 1784 reader reads both with its 8-bit string reader).
_AFTER_BUFF_ID = "BBBBBBBBBIBIBBII"


@dataclass(frozen=True)
class RowLayout:
    """One documented Buff Row shape. `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 3464 widened buff_id from u16 to u32.
LAYOUTS = (
    RowLayout(2, struct.Struct("<I" + _AFTER_BUFF_ID), (ClientRange(3464),)),
    RowLayout(1, struct.Struct("<H" + _AFTER_BUFF_ID), (ClientRange(1311, 3458),)),
)
assert [layout.row.size for layout in LAYOUTS] == [32, 30]


def _layout_offsets(data: bytes) -> tuple[RowLayout, range]:
    """The first layout, in client order, whose rows end where the string table starts."""
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: (layout, fixed_row_offsets(data, layout.row.size, FILE_NAME)),
    )


def parse_buffsimply_records(data: bytes) -> list[dict]:
    """Every buff row in file order, with its strings resolved.

    Raises ValueError on a bad magic, or when no layout's rows end where the
    string table starts: then the row size has changed and every field is suspect.
    """
    layout, offsets = _layout_offsets(data)
    strings = read_string_table(data)
    records: list[dict] = []
    for offset in offsets:
        (
            buff_id, need_equip_type, is_weapon, is_sub_weapon, is_extractable, is_use_avatar_mesh,
            range_type, is_two_handed, equip_slot, enchant_fail_type, effect_name_ref, is_debuff,
            unknown_12_ref, remove_on_dead, is_shown, display_order, icon_ref,
        ) = layout.row.unpack_from(data, offset)
        records.append({
            "buff_id": buff_id,
            "icon_path": buff_icon_path(string_at(strings, icon_ref)),
            "is_shown": bool(is_shown),
            "is_debuff": bool(is_debuff),
            "remove_on_dead": bool(remove_on_dead),
            "effect_name": string_at(strings, effect_name_ref),
            "need_equip_type": need_equip_type,
            "is_weapon": bool(is_weapon),
            "is_sub_weapon": bool(is_sub_weapon),
            "is_extractable": bool(is_extractable),
            "is_use_avatar_mesh": bool(is_use_avatar_mesh),
            "range_type": range_type,
            "is_two_handed": bool(is_two_handed),
            "equip_slot": equip_slot,
            "enchant_fail_type": enchant_fail_type,
            "unknown_12": string_at(strings, unknown_12_ref),
            # 0 buff, 1 debuff, 2 character buff.
            "display_order": display_order,
        })
    return records


def build_buff_icon_index(data: bytes) -> dict[int, str]:
    """Icon path by buff ID, for `IndexKind.BUFF_ICON`.

    Buffs without an icon, or with the `UNKNOWN` placeholder, are left out.
    """
    return {
        record["buff_id"]: record["icon_path"]
        for record in parse_buffsimply_records(data)
        if record["icon_path"]
    }
