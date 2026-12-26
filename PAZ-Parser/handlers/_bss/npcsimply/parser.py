"""`npcsimply.bss`: compact identity table for service and story NPCs.

    PABR | u32 count | count x row | string table | u32 string_table_start | u32 0

Each row maps a character ID to its primary SpawnType role, its first dialog
and string-table indexes for the action script, Korean name and Korean role text. The character
ID is a u32 from client 3561 on (Layout 2) and a u16 before (Layout 1). Full layout in
docs/file-formats/bss/npcsimply_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.knowledge_script import knowledge_id_of
from _common.pabr_strings import fixed_row_offsets, read_string_table, string_at, string_table_start


FILE_NAME = "npcsimply.bss"

# After the character ID: u16 dialog_index | u32 kind | u32 script_ref
# | u32 lease_item_id | u16 lease_cost | u16 territory_key | u8 has_lease_condition
# | u32 name_ref | u32 role_ref | u32 text_no
_AFTER_KEY_FORMAT = "HIIIHHBIII"
# `territory_key` of a row without a lease.
NO_TERRITORY = 0xFFFF


@dataclass(frozen=True)
class NpcLayout:
    """One documented row. `number` is its Layout N in the doc."""

    number: int
    record: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first. Client 3561 widened the character ID.
LAYOUTS = (
    NpcLayout(2, struct.Struct(f"<I{_AFTER_KEY_FORMAT}"), (ClientRange(3561),)),
    NpcLayout(1, struct.Struct(f"<H{_AFTER_KEY_FORMAT}"), (ClientRange(1220, 3537),)),
)


def parse_npcsimply_records(data: bytes) -> list[dict]:
    """Every NPC row in file order, with its strings resolved.

    Raises ValueError on a bad magic, or when the rows do not end where the
    string table starts: then the row size has changed and every field is suspect.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_layout(data, layout.record))


def _parse_layout(data: bytes, record: struct.Struct) -> list[dict]:
    offsets = fixed_row_offsets(data, record.size, FILE_NAME)
    strings = read_string_table(data)
    records: list[dict] = []
    for offset in offsets:
        (
            character_id, dialog_index, kind, script_ref,
            lease_item_id, lease_cost, territory_key, has_lease_condition,
            name_ref, role_ref, _text_no,
        ) = record.unpack_from(data, offset)
        script = string_at(strings, script_ref)
        records.append({
            "character_id": character_id,
            "dialog_index": dialog_index,
            "kind": kind,
            "name_kr": string_at(strings, name_ref),
            "role_kr": string_at(strings, role_ref),
            "script": script,
            "knowledge_id": knowledge_id_of(script),
            "lease_item_id": lease_item_id,
            "lease_cost": lease_cost,
            "territory_key": territory_key,
            "has_lease_condition": has_lease_condition,
        })
    return records
