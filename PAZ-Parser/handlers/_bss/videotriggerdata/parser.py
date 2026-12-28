"""`videotriggerdata.bss`: where a video plays when the player walks in, and the scripts it runs.

    PABR | u32 row_count | row_count x row | String Table
    | u32 string_table_start | u32 0
    row (Layout 3, 49 bytes): u32 video_name_hash | u32 video_name | u32 folder
         | u32 start_condition | u32 start_execute | u32 end_execute | f32[3] position
         | u32 video_name_hash_dup | f32 radius | u32 contents_group_open
         | u8 unknown_30

The text fields are indexes into the string table
(`_bss/sequence_scripts/reader.py`). Client 3537 adds `folder` after
`video_name` (Layout 3); clients 3458 to 3483 have a 45-byte row without
it (Layout 2), and client 3454 a 44-byte row that also lacks `unknown_30`
(Layout 1). A file is read with the first layout, in client order, under
which every string index is in range and the rows end where the string table
starts. Clients 3454 to 3474 store the folder in front of the name
(`Intro/Intro`), and the records split it off into `folder`. The two hashes
are those of the stored text. Full layouts in
docs/file-formats/bss/videotriggerdata_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _bss.sequence_scripts.reader import SCRIPT_FIELDS, check_rows_end, open_table, read_position, read_string_refs
from _common.client_versions import ClientRange, parse_with_layouts


FILE_NAME = "videotriggerdata.bss"

_HASH = struct.Struct("<I")
_AREA = struct.Struct("<If")
_FLAG = struct.Struct("<B")
_FOLDER_SEPARATOR = "/"
_TAIL_TEXT = ("contents_group_open",)


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # The string indices between the name hash and the position.
    head_text: tuple[str, ...]
    has_unknown_30: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 3537 adds the folder of the video.
LAYOUTS = (
    RowLayout(3, ("video_name", "folder", *SCRIPT_FIELDS), True, (ClientRange(3537),)),
    RowLayout(2, ("video_name", *SCRIPT_FIELDS), True, (ClientRange(3458, 3483),)),
    RowLayout(1, ("video_name", *SCRIPT_FIELDS), False, (ClientRange(3454, 3454),)),
)


def _name_and_folder(head: dict[str, str]) -> dict[str, str | None]:
    """`video_name` and `folder` of a row. Without a folder field, `Intro/Intro` is video `Intro` in folder `Intro`."""
    if "folder" in head:
        return {"video_name": head["video_name"], "folder": head["folder"]}
    folder, _, video_name = head["video_name"].rpartition(_FOLDER_SEPARATOR)
    return {"video_name": video_name, "folder": folder or None}


def _parse_with(data: bytes, layout: RowLayout) -> list[dict]:
    table = open_table(data, FILE_NAME)
    records: list[dict] = []
    for index in range(table.row_count):
        label = f"{FILE_NAME} row {index}"
        (video_name_hash,) = table.reader.unpack(_HASH)
        head = read_string_refs(table, layout.head_text, label)
        position = read_position(table.reader)
        video_name_hash_dup, radius = table.reader.unpack(_AREA)
        tail = read_string_refs(table, _TAIL_TEXT, label)
        unknown_30 = table.reader.unpack(_FLAG)[0] if layout.has_unknown_30 else None
        records.append({
            "video_name_hash": video_name_hash,
            **head,
            **_name_and_folder(head),
            "position": position,
            "video_name_hash_dup": video_name_hash_dup,
            "radius": radius,
            **tail,
            "unknown_30": unknown_30,
        })
    check_rows_end(table, FILE_NAME)
    return records


def parse_videotriggerdata_records(data: bytes) -> list[dict]:
    """Every row in file order, its text fields resolved. `folder` is None
    where the file has none, and `unknown_30` in Layout 1.

    Raises ValueError on a bad magic, or when under no layout every string
    index is in range and the rows end where the string table starts.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_with(data, layout))
