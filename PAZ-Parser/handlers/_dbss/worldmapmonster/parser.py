"""`worldmapmonster.dbss`: the monster markers of the world map.

Layout 3, `worldmapmonsterstaticstatusmanager.bss` from client 3537 on, with
no offset file:

    u32 count | count x record

Layouts 1 (clients 1565 to 1908) and 2 (clients 3251 to 3483):

    worldmapmonsteroffset.dbss: u32 count | count x (u16 key, u32 offset, u32 size)
    worldmapmonster.dbss:       u32 count | (u16 key copy | record) ...

Each record holds two Korean label lines and a name, the world position, the
marker illustration and an optional condition script. Layout 1 records hold
one label line and end after the fever quests, with no tail. Layout 3 drops
the key copy and the fever quests and reorders the tail. A file with an offset file
is read with the first of Layouts 2 and 1, in client order, whose records
fill their offset rows. Full layouts in
docs/file-formats/dbss/worldmapmonster_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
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
# Layouts 1 and 2, after the condition: u32 unknown_condition_00 | u32 fever_quest_count
_FEVER_HEAD = struct.Struct("<II")
_QUEST_KEY = struct.Struct("<HH")
# Layout 2: i32 unknown_ref | u8 unknown_kind | u8 unknown_flag | u8 unknown_end
_LAYOUT_2_TAIL = struct.Struct("<iBBx")
# Layout 3: i32 unknown_ref | u8 unknown_flag | u8 unknown_condition_05 | u8 unknown_kind | u32 unknown_end
_LAYOUT_3_TAIL = struct.Struct("<iBBBI")


def parse_worldmapmonster_offset_rows(data: bytes) -> list[PabrOffsetRow]:
    return parse_bare_offset_rows(data)


def _read_position_to_condition(reader: RecordReader) -> dict:
    """The fields every layout holds after the name, from `position` to `condition`."""
    pos_x, pos_y, pos_z = reader.unpack(_POSITION)
    icon = reader.text(wide=False)
    condition = reader.text(wide=True)
    return {
        "pos_x": pos_x,
        "pos_y": pos_y,
        "pos_z": pos_z,
        "icon_path": ui_texture_path(icon),
        "condition": condition,
    }


def _read_marker_text(reader: RecordReader) -> dict:
    """The fields Layouts 2 and 3 share, from `line1_kr` to `condition`."""
    line1_kr = reader.text(wide=True)
    line2_kr = reader.text(wide=True)
    name_kr = reader.text(wide=True)
    return {
        "line1_kr": line1_kr,
        "line2_kr": line2_kr,
        "name_kr": name_kr,
        **_read_position_to_condition(reader),
    }


def _read_fever_quests(reader: RecordReader) -> dict:
    """The quests of Layouts 1 and 2 as (quest group, quest) pairs. No checked client lists one."""
    unknown_condition_00, count = reader.unpack(_FEVER_HEAD)
    if count * _QUEST_KEY.size > reader.remaining():
        raise ValueError(f"a list of {count} fever quests runs past its record")
    return {
        "unknown_condition_00": unknown_condition_00,
        "fever_quests": [reader.unpack(_QUEST_KEY) for _ in range(count)],
    }


def _read_layout_2_fields(reader: RecordReader) -> dict:
    text = _read_marker_text(reader)
    fever_quests = _read_fever_quests(reader)
    unknown_ref, unknown_kind, unknown_flag = reader.unpack(_LAYOUT_2_TAIL)
    return {
        **text,
        **fever_quests,
        "unknown_ref": unknown_ref,
        "unknown_kind": unknown_kind,
        "unknown_flag": unknown_flag,
    }


def _read_layout_1_fields(reader: RecordReader) -> dict:
    """One label line, and no tail after the fever quests."""
    line1_kr = reader.text(wide=True)
    name_kr = reader.text(wide=True)
    return {
        "line1_kr": line1_kr,
        "name_kr": name_kr,
        **_read_position_to_condition(reader),
        **_read_fever_quests(reader),
    }


@dataclass(frozen=True)
class OffsetLayout:
    """One documented Marker Record shape read through the offset file. `number` is its Layout N in the doc."""

    number: int
    # Reads the record's fields after its key.
    read_fields: Callable[[RecordReader], dict]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 1784 records have no line2_kr and no tail.
OFFSET_LAYOUTS = (
    OffsetLayout(2, _read_layout_2_fields, (ClientRange(3251, 3483),)),
    OffsetLayout(1, _read_layout_1_fields, (ClientRange(1565, 1908),)),
)


def _parse_offset_record(data: bytes, row: PabrOffsetRow, layout: OffsetLayout) -> dict:
    reader = RecordReader(data, row.offset, row.offset + row.size, f"marker {row.entry_id}")
    (key,) = reader.unpack(_KEY)
    if key != row.entry_id:
        raise ValueError(f"marker {row.entry_id} stores key {key}")

    fields = layout.read_fields(reader)
    if not reader.at_end():
        raise ValueError(f"marker {key} has {reader.remaining()} bytes past its last field")
    return {"key": key, **fields}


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
    """Layout 2 or 1: every marker in offset-table order, read with the first layout (in client order) that fits.

    Layout 1 records have no `line2_kr`, `unknown_ref`, `unknown_kind` or
    `unknown_flag`. Raises ValueError when in no layout every record fills its
    offset row and stores its offset row's key.
    """
    rows = parse_worldmapmonster_offset_rows(offset_data)
    return parse_with_layouts(
        OFFSET_LAYOUTS,
        FILE_NAME,
        lambda layout: [_parse_offset_record(data, row, layout) for row in rows],
    )


def parse_worldmapmonster_manager_records(data: bytes) -> list[dict]:
    """Layout 3: every marker in file order, the records back to back after the count.

    Raises ValueError when a record runs past the file or the records end before it.
    """
    return read_counted_records(data, _read_layout_3_record, MANAGER_FILE_NAME)


def parse_marker_records(data: bytes, offset_data: bytes | None) -> list[dict]:
    """Layout 2 or 1 with its `worldmapmonsteroffset.dbss`, Layout 3 without one."""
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
