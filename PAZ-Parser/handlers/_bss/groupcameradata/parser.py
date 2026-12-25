"""`groupcameradata.bss`: the summaries shown when a story cutscene is skipped.

    PABR | u32 count | count x row | Layout 1 only: line groups
    | string table | u32 string_table_start | u32 0
    row: u32 scene_id | u32 title_ref | u32 description_ref | u32 quote_ref
         | u32 icon_ref | unknown fields
    line groups: u32 line_group_count
         | line_group_count x (u32 line_count | line_count x 16-byte line)

The refs index the string table: the Korean title, recap and quote and the
icon. The row grew from 20 bytes to 24 (Layout 3, client 1886) and 28
(Layout 4, client 2142). Layout 1 (clients 1579 to 1784) has a table of
timed voice lines between the rows and the string table, Layout 2 (1790 to
1881) does not. The parser checks the lines reach the string table but keeps
only the rows. Nothing in the file names its layout, so it is read with the
first layout, in client order, whose rows end where the string table starts.
Full layout in docs/file-formats/bss/groupcameradata_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, check_pabr, check_rows_end, read_string_table, string_at
from _common.record_reader import RecordReader
from _common.ui_texture import ui_texture_path


FILE_NAME = "groupcameradata.bss"

_COUNT_OFFSET = 4
_U32 = struct.Struct("<I")
# u32 scene_id | u32 title_ref | u32 description_ref | u32 quote_ref | u32 icon_ref
_ROW_FIELDS = struct.Struct("<5I")
# u32 unknown_00 | u32 unknown_04 | u32 voice_ref | u32 line_ref
_LINE_SIZE = 16


@dataclass(frozen=True)
class CutsceneLayout:
    """One documented file shape. `number` is its Layout N in the doc."""

    number: int
    # Bytes per Cutscene Row: the five u32 fields read here and the unknown fields after them.
    row_size: int
    # A Line Group table follows the rows.
    has_lines: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 1790 dropped the voice lines, clients 1886 and 2142
# each added a u32 to the row.
LAYOUTS = (
    CutsceneLayout(4, 28, False, (ClientRange(2142),)),
    CutsceneLayout(3, 24, False, (ClientRange(1886, 2138),)),
    CutsceneLayout(2, 20, False, (ClientRange(1790, 1881),)),
    CutsceneLayout(1, 20, True, (ClientRange(1579, 1784),)),
)


def _row_offsets(data: bytes, layout: CutsceneLayout) -> range:
    """Start of every Cutscene Row."""
    rows_end = HEADER_SIZE + _U32.unpack_from(data, _COUNT_OFFSET)[0] * layout.row_size
    return range(HEADER_SIZE, rows_end, layout.row_size)


def _line_groups_end(data: bytes, start: int) -> int:
    """Where the Layout 1 line groups that start at `start` end."""
    reader = RecordReader(data, start, len(data), f"{FILE_NAME} line groups")
    (group_count,) = reader.unpack(_U32)
    for _ in range(group_count):
        (line_count,) = reader.unpack(_U32)
        reader.skip(line_count * _LINE_SIZE)
    return reader.pos


def _read_rows(data: bytes, layout: CutsceneLayout) -> list[dict]:
    offsets = _row_offsets(data, layout)
    rows_end = _line_groups_end(data, offsets.stop) if layout.has_lines else offsets.stop
    check_rows_end(data, rows_end, f"{FILE_NAME} rows")
    strings = read_string_table(data)
    records: list[dict] = []
    for offset in offsets:
        scene_id, title_ref, description_ref, quote_ref, icon_ref = _ROW_FIELDS.unpack_from(data, offset)
        records.append({
            "scene_id": scene_id,
            "icon_path": ui_texture_path(string_at(strings, icon_ref)),
            "title_kr": string_at(strings, title_ref),
            "description_kr": string_at(strings, description_ref),
            "quote_kr": string_at(strings, quote_ref),
        })
    return records


def parse_groupcameradata_records(data: bytes) -> list[dict]:
    """Every cutscene row in file order, with its strings resolved, read with
    the first layout (in client order) whose rows end where the string table starts.

    Raises ValueError on a bad magic, or naming where each layout broke when
    none fits: then the row shape has changed and every field is suspect.
    """
    check_pabr(data, FILE_NAME)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))


def build_cutscene_icon_index(data: bytes) -> dict[int, str]:
    """Region symbol path by scene ID, for `IndexKind.CUTSCENE_ICON`."""
    return {
        record["scene_id"]: record["icon_path"]
        for record in parse_groupcameradata_records(data)
        if record["icon_path"]
    }
