"""`specialemployeeinfostaticstatus.dbss`: the special sailors hired with an item.

The file is groups back to back to its end, one per `category`, each a u32 row
count and rows:

    Row: u8 category | u16 type | character_key | u32 need_item_key
         | u64 need_item_count | u32 employ_success_rate
         | str16 employ_success_word_kr | str16 employ_fail_word_kr
         | u32 text_no

`specialemployeeinfostaticstatusoffset.dbss` holds a u32 group count and
the same groups of index rows (u16 type, u32 offset, u32 size), each
pointing at a row start. `character_key` is a u32 in Layout 4 (client 3561 on)
and a u16 in the others. Layout 2 (clients 1280 to 1341) starts with a u32
group count, and Layout 1 (clients 1267 to 1276) also has no `text_no`.
Layouts in
docs/file-formats/dbss/specialemployeeinfostaticstatus_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import PabrOffsetRow
from _common.record_reader import RecordReader


FILE_NAME = "specialemployeeinfostaticstatus.dbss"
OFFSET_FILE = "specialemployeeinfostaticstatusoffset.dbss"
KEY_FIELD = "type"


@dataclass(frozen=True)
class RowLayout:
    """One documented File Layout and Row. `number` is its Layout N in the doc."""

    number: int
    # u8 category | u16 type | character_key | u32 need_item_key | u64 need_item_count | u32 employ_success_rate
    head: struct.Struct
    has_text_no: bool
    has_group_count: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


_WIDE_HEAD = struct.Struct("<BHIIQI")
_NARROW_HEAD = struct.Struct("<BHHIQI")

# Newest first. Client 1280 added text_no, client 1346 dropped the group count, client 3561 widened character_key.
LAYOUTS = (
    RowLayout(4, _WIDE_HEAD, has_text_no=True, has_group_count=False, clients=(ClientRange(3561),)),
    RowLayout(3, _NARROW_HEAD, has_text_no=True, has_group_count=False, clients=(ClientRange(1346, 3537),)),
    RowLayout(2, _NARROW_HEAD, has_text_no=True, has_group_count=True, clients=(ClientRange(1280, 1341),)),
    RowLayout(1, _NARROW_HEAD, has_text_no=False, has_group_count=True, clients=(ClientRange(1267, 1276),)),
)

COUNT_SIZE = 4
_COUNT = struct.Struct("<I")
_HEAD_FIELDS = ("category", KEY_FIELD, "character_key", "need_item_key", "need_item_count", "employ_success_rate")
_TEXT_NO = struct.Struct("<I")
_OFFSET_ROW = struct.Struct("<HII")


def _read_row(reader: RecordReader, layout: RowLayout) -> dict:
    record: dict[str, int | str | None] = dict(zip(_HEAD_FIELDS, reader.unpack(layout.head), strict=True))
    record["employ_success_word_kr"] = reader.text(wide=True)
    record["employ_fail_word_kr"] = reader.text(wide=True)
    record["text_no"] = reader.unpack(_TEXT_NO)[0] if layout.has_text_no else None
    return record


def parse_specialemployeeinfostaticstatus_records(data: bytes) -> list[dict]:
    """Every row of every group, in file order, read with the first layout, in client order, that fits.

    Raises ValueError, naming where each layout broke, when none fits: a
    group or row runs past the file, or the groups do not match the group count.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_groups(data, layout))


def _read_groups(data: bytes, layout: RowLayout) -> list[dict]:
    reader = RecordReader(data, 0, len(data), FILE_NAME)
    declared = reader.unpack(_COUNT)[0] if layout.has_group_count else None
    group_count = 0
    records: list[dict] = []
    while not reader.at_end():
        (count,) = reader.unpack(_COUNT)
        records.extend(_read_row(reader, layout) for _ in range(count))
        group_count += 1
    if declared is not None and group_count != declared:
        raise ValueError(f"{FILE_NAME} holds {group_count:,} groups, not the {declared:,} it declares")
    return records


def parse_specialemployeeinfostaticstatusoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row of every group, in file order.

    Raises ValueError when the groups do not end at the last byte of the file.
    """
    if len(data) < COUNT_SIZE:
        raise ValueError(f"{OFFSET_FILE} is too short to hold its group count")

    group_count = u32(data, 0)
    reader = RecordReader(data, COUNT_SIZE, len(data), OFFSET_FILE)
    rows: list[PabrOffsetRow] = []
    for _ in range(group_count):
        (count,) = reader.unpack(_COUNT)
        rows.extend(PabrOffsetRow(*reader.unpack(_OFFSET_ROW)) for _ in range(count))
    if not reader.at_end():
        raise ValueError(f"{OFFSET_FILE} has {reader.remaining():,} bytes after its {group_count:,} groups")
    return rows
