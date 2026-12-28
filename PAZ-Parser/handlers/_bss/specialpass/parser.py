"""`specialpass.bss`: the Special Pass events and the reward steps of each.

    PABR | u32 row_count | row_count x row
    | u32 track_count | track_count x (u32 step_count | step_count x step)
    | u32 unknown_after_tracks[..table_start] | string table
    | u32 table_start | u32 0
    row (75 bytes): u16 pass_key | u64 start_time | u64 end_time
         | u64 sale_end_time | u32 title_index | u32 period_index
         | u32 description_index | u32[8] texture_indices | u32 content_type
         | u8 unknown_4a
    step (34 bytes): u16 pass_key | u32 basic_item_key | u64 basic_item_count
         | u32 pass_item_key | u64 pass_item_count | u64 reward_point

The indices point into the string table. Client 3537 adds the eight texture
indices (Layout 3); clients 2844 to 3483 have a 43-byte row without them
(Layout 2). A file is read with the first layout, in client order, whose
counts end where the string table starts. Clients 2059 to 2834 have a
42-byte row, which ends in `u32 unknown_26` in place of `content_type` and
`unknown_4a`, and a 26-byte step without `reward_point` (Layout 1). A field its
layout does not have is None. Full layouts in
docs/file-formats/bss/specialpass_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from typing import NamedTuple

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_structs
from _common.pabr_strings import HEADER_SIZE, U32_SIZE, checked_string_table_start, read_string_table, string_at
from _common.record_reader import RecordReader


FILE_NAME = "specialpass.bss"
KEY_FIELD = "pass_key"
# ToClient_GetSpecialPassTextureID(key, __eSpecialPassTextureIDType_*): one
# string index per type, in this order (specialpass_bss.md).
TEXTURE_TYPES = (
    "MainBg",
    "Title",
    "DecoLine",
    "PearlShopButton",
    "PearlShopButton_On",
    "PearlShopButton_Click",
    "ItemSlotNormal",
    "ItemSlotNoticeLine",
)

_COUNT = struct.Struct("<I")
_TEXTURE_FIELDS = tuple(f"texture_index_{number}" for number in range(len(TEXTURE_TYPES)))
_HEAD_FIELDS = (KEY_FIELD, "start_time", "end_time", "sale_end_time", "title_index", "period_index", "description_index")
_TAIL_FIELDS = ("content_type", "unknown_4a")
# Layout 1 ends its row with this in place of `_TAIL_FIELDS`.
_OLD_TAIL_FIELD = "unknown_26"
_STEP = struct.Struct("<HIQIQQ")
_OLD_STEP = struct.Struct("<HIQIQ")
_STEP_FIELDS = (KEY_FIELD, "basic_item_key", "basic_item_count", "pass_item_key", "pass_item_count", "reward_point")
_TEXT_FIELDS = ("title_kr", "period_kr", "description_kr")
_ROW_FIELDS = (*_HEAD_FIELDS, "texture_indices", *_TAIL_FIELDS, _OLD_TAIL_FIELD)
# The row fields of a step whose pass_key has no row.
_NO_ROW: dict = {**dict.fromkeys(_ROW_FIELDS), **dict.fromkeys(_TEXT_FIELDS, ""), "texture_keys": None}


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    fields: tuple[str, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    # Whether a step ends in `reward_point`.
    has_reward_point: bool = True


# Newest first. Client 3537 adds the texture indices after description_index.
LAYOUTS = (
    RowLayout(
        3,
        struct.Struct(f"<HQQQIII{len(TEXTURE_TYPES)}IIB"),
        (*_HEAD_FIELDS, *_TEXTURE_FIELDS, *_TAIL_FIELDS),
        (ClientRange(3537),),
    ),
    RowLayout(2, struct.Struct("<HQQQIIIIB"), (*_HEAD_FIELDS, *_TAIL_FIELDS), (ClientRange(2844, 3483),)),
    RowLayout(
        1,
        struct.Struct("<HQQQIIII"),
        (*_HEAD_FIELDS, _OLD_TAIL_FIELD),
        (ClientRange(2059, 2834),),
        has_reward_point=False,
    ),
)
assert [layout.row.size for layout in LAYOUTS] == [75, 43, 42]


class SpecialPassFile(NamedTuple):
    rows: list[dict]
    # One list of steps per reward track, in file order.
    tracks: list[list[dict]]
    unknown_after_tracks: list[int]
    strings: list[str]


def _row(values: dict) -> dict:
    """A row with the texture indices as one list. A field its layout does not have is None."""
    textures = [values[field] for field in _TEXTURE_FIELDS if field in values]
    return {
        **{field: values[field] for field in _HEAD_FIELDS},
        "texture_indices": textures or None,
        **{field: values.get(field) for field in (*_TAIL_FIELDS, _OLD_TAIL_FIELD)},
    }


def _read_steps(reader: RecordReader, layout: RowLayout) -> list[dict]:
    if layout.has_reward_point:
        return read_counted_structs(reader, _STEP, _STEP_FIELDS, f"{FILE_NAME} step")
    steps = read_counted_structs(reader, _OLD_STEP, _STEP_FIELDS[:-1], f"{FILE_NAME} step")
    return [{**step, _STEP_FIELDS[-1]: None} for step in steps]


def _parse_with(data: bytes, end: int, layout: RowLayout) -> SpecialPassFile:
    reader = RecordReader(data, HEADER_SIZE - U32_SIZE, end, FILE_NAME)
    rows = [_row(values) for values in read_counted_structs(reader, layout.row, layout.fields, f"{FILE_NAME} row")]
    (track_count,) = reader.unpack(_COUNT)
    # One track per row on every client checked: a row size that misreads
    # the rows (an older file under Layout 3) lands on another count here.
    if track_count != len(rows):
        raise ValueError(f"{FILE_NAME} has {track_count:,} reward tracks for {len(rows):,} rows")
    tracks = [_read_steps(reader, layout) for _ in range(track_count)]
    if reader.remaining() % U32_SIZE:
        raise ValueError(f"{FILE_NAME} has {reader.remaining()} bytes after the tracks, not whole u32 values")
    unknown = list(reader.unpack(struct.Struct(f"<{reader.remaining() // U32_SIZE}I")))
    return SpecialPassFile(rows, tracks, unknown, read_string_table(data))


def parse_specialpass_file(data: bytes) -> SpecialPassFile:
    """The rows, the reward tracks, the u32 values after them and the string table.

    Raises ValueError on a bad magic or trailer, or when under no layout the
    track count equals the row count and the counts stay inside the string
    table and leave whole u32 values before it.
    """
    end = checked_string_table_start(data, FILE_NAME)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_with(data, end, layout))


def _row_texts(row: dict, strings: list[str]) -> dict:
    """The row with its title, period, description and texture keys resolved."""
    textures = row["texture_indices"]
    return {
        **row,
        "title_kr": string_at(strings, row["title_index"]),
        "period_kr": string_at(strings, row["period_index"]),
        "description_kr": string_at(strings, row["description_index"]),
        "texture_keys": None if textures is None else [string_at(strings, index) for index in textures],
    }


def parse_specialpass_records(data: bytes) -> list[dict]:
    """One record per reward step, in file order, with its pass row's fields and texts.

    `step_no` is the step's 1-based position in its track. A step whose
    `pass_key` has no row gets None row fields and empty texts. Raises
    ValueError like `parse_specialpass_file`.
    """
    parsed = parse_specialpass_file(data)
    rows = {row[KEY_FIELD]: _row_texts(row, parsed.strings) for row in parsed.rows}
    return [
        {**rows.get(step[KEY_FIELD], _NO_ROW), **step, "step_no": step_no}
        for track in parsed.tracks
        for step_no, step in enumerate(track, start=1)
    ]
