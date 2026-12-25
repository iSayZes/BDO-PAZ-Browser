"""`monstergroup.dbss`: monster character keys per hunting zone group.

    monstergroupoffset.dbss: u32 count | count x (u16 key, u32 offset, u32 size)
    monstergroup.dbss:       u32 count | (u16 key copy | u16 group_key, u32 member_count,
                                          member_count x (character_key, u32 percent)) ...

`character_key` is a u32 in Layout 2 (client 3561 on) and a u16 in Layout 1.
Full layouts in docs/file-formats/dbss/monstergroup_dbss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows


FILE_NAME = "monstergroup.dbss"

LAYOUTS = character_key_layouts(2, first_client=1346)

_KEY = struct.Struct("<H")
_HEAD = struct.Struct("<HI")


def parse_monstergroup_offset_rows(data: bytes) -> list[PabrOffsetRow]:
    return parse_bare_offset_rows(data)


def _parse_group(data: bytes, row: PabrOffsetRow, member: struct.Struct) -> dict:
    end = row.offset + row.size
    if row.offset < _KEY.size or end > len(data):
        raise ValueError(f"group {row.entry_id} lies outside the file")
    (key_prefix,) = _KEY.unpack_from(data, row.offset - _KEY.size)
    group_key, member_count = _HEAD.unpack_from(data, row.offset)
    if key_prefix != row.entry_id or group_key != row.entry_id:
        raise ValueError(f"group {row.entry_id} stores keys {key_prefix} and {group_key}")
    if _HEAD.size + member_count * member.size != row.size:
        raise ValueError(f"group {group_key} has {member_count} members in {row.size} bytes")

    members = [
        {"character_key": character_key, "percent": percent}
        for character_key, percent in member.iter_unpack(data[row.offset + _HEAD.size : end])
    ]
    return {"group_key": group_key, "member_count": member_count, "members": members}


def parse_monstergroup_records(data: bytes, offset_data: bytes) -> list[dict]:
    """Every group in offset-table order, read with the first layout, in
    client order, that fits every group.

    Raises ValueError when under both layouts a group lies outside the file,
    stores a key other than its offset row's, or has members that do not fill
    its size.
    """
    rows = parse_monstergroup_offset_rows(offset_data)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_groups(data, rows, layout.code))


def _parse_groups(data: bytes, rows: list[PabrOffsetRow], key_code: str) -> list[dict]:
    member = struct.Struct(f"<{key_code}I")
    return [_parse_group(data, row, member) for row in rows]
