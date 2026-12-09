"""`worldmapmonster.dbss`: the monster markers of the world map.

Layout 3, `worldmapmonsterstaticstatusmanager.bss` from client 3537 on, with
no offset file:

    u32 count | count x record

Layout 2, up to client 3483:

    worldmapmonsteroffset.dbss: u32 count | count x (u16 key, u32 offset, u32 size)
    worldmapmonster.dbss:       u32 count | (u16 key copy | record) ...

Each record holds two Korean label lines and a name, the world position, the
marker illustration and an optional condition script. Layout 3 drops the key
copy and `unknown_str` and reorders the tail. Full layouts in
docs/file-formats/dbss/worldmapmonster_dbss.md.
"""

from __future__ import annotations

import struct

from _common.counted_rows import read_counted_records
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows
from _common.record_reader import RecordReader
from _common.ui_texture import ui_texture_path


FILE_NAME = "worldmapmonster.dbss"
OFFSET_FILE_NAME = "worldmapmonsteroffset.dbss"
# The name from client 3537 on, in Layout 3 with no offset file.
MANAGER_FILE_NAME = "worldmapmonsterstaticstatusmanager.bss"

_KEY = struct.Struct("<H")
_POSITION = struct.Struct("<3f")
# Layout 2: i32 unknown_ref | u8 unknown_kind | u8 unknown_flag | u8 unknown_end
_LAYOUT_2_TAIL = struct.Struct("<iBBx")
# Layout 3: i32 unknown_ref | u8 unknown_flag | u8 unknown_condition_05 | u8 unknown_kind | u32 unknown_end
_LAYOUT_3_TAIL = struct.Struct("<iBBBI")


def parse_worldmapmonster_offset_rows(data: bytes) -> list[PabrOffsetRow]:
    return parse_bare_offset_rows(data)


def _read_marker_text(reader: RecordReader) -> dict:
    """The fields both layouts share, from `line1_kr` to `condition`."""
    line1_kr = reader.text(wide=True)
    line2_kr = reader.text(wide=True)
    name_kr = reader.text(wide=True)
    pos_x, pos_y, pos_z = reader.unpack(_POSITION)
    icon = reader.text(wide=False)
    condition = reader.text(wide=True)
    return {
        "line1_kr": line1_kr,
        "line2_kr": line2_kr,
        "name_kr": name_kr,
        "pos_x": pos_x,
        "pos_y": pos_y,
        "pos_z": pos_z,
        "icon_path": ui_texture_path(icon),
        "condition": condition,
    }


def _parse_layout_2_record(data: bytes, row: PabrOffsetRow) -> dict:
    reader = RecordReader(data, row.offset, row.offset + row.size, f"marker {row.entry_id}")
    (key,) = reader.unpack(_KEY)
    if key != row.entry_id:
        raise ValueError(f"marker {row.entry_id} stores key {key}")

    text = _read_marker_text(reader)
    unknown_str = reader.text(wide=True)
    unknown_ref, unknown_kind, unknown_flag = reader.unpack(_LAYOUT_2_TAIL)
    if not reader.at_end():
        raise ValueError(f"marker {key} has {reader.remaining()} bytes past its last field")

    return {
        "key": key,
        **text,
        "unknown_str": unknown_str,
        "unknown_ref": unknown_ref,
        "unknown_kind": unknown_kind,
        "unknown_flag": unknown_flag,
    }


def _read_layout_3_record(reader: RecordReader) -> dict:
    (key,) = reader.unpack(_KEY)
    text = _read_marker_text(reader)
    unknown_ref, unknown_flag, unknown_condition_05, unknown_kind, unknown_end = reader.unpack(_LAYOUT_3_TAIL)
    return {
        "key": key,
        **text,
        "unknown_ref": unknown_ref,
        "unknown_flag": unknown_flag,
        "unknown_condition_05": unknown_condition_05,
        "unknown_kind": unknown_kind,
        "unknown_end": unknown_end,
    }


def parse_worldmapmonster_records(data: bytes, offset_data: bytes) -> list[dict]:
    """Layout 2: every marker in offset-table order.

    Raises ValueError when a record runs past its size, ends early, or stores a
    key other than its offset row's: then the layout has changed.
    """
    return [_parse_layout_2_record(data, row) for row in parse_worldmapmonster_offset_rows(offset_data)]


def parse_worldmapmonster_manager_records(data: bytes) -> list[dict]:
    """Layout 3: every marker in file order, the records back to back after the count.

    Raises ValueError when a record runs past the file or the records end before it.
    """
    return read_counted_records(data, _read_layout_3_record, MANAGER_FILE_NAME)


def parse_marker_records(data: bytes, offset_data: bytes | None) -> list[dict]:
    """Layout 2 with its `worldmapmonsteroffset.dbss`, Layout 3 without one."""
    if offset_data is None:
        return parse_worldmapmonster_manager_records(data)
    return parse_worldmapmonster_records(data, offset_data)


def build_worldmap_marker_icon_index(data: bytes, offset_data: bytes | None = None) -> dict[int, str]:
    """Marker illustration by key, for `IndexKind.WORLDMAP_MARKER_ICON`.

    `data` is `worldmapmonsterstaticstatusmanager.bss`, or `worldmapmonster.dbss`
    with its `offset_data` before client 3537. The Abyssal Wells store no icon
    and are left out.
    """
    return {record["key"]: record["icon_path"] for record in parse_marker_records(data, offset_data) if record["icon_path"]}
