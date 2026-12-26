"""`zodiacsign.dbss`: the 12 zodiac signs, walked record by record from the counts.

    u32 count | count x record

    record: u8 zodiac_id | u32 float_count | f32[float_count][3] star_positions
            | u32 pairs_count | u16[pairs_count][2] star_pairs
            | str16 name_kr | str16 trait_text | str16 icon_small | str16 icon_large
            | u8 zodiac_id_dup | u16 month_begin | u16 month_end | u16 day_begin
            | u16 day_end | u32 unknown_end

Every string is a u64 UTF-16 code-unit count plus UTF-16LE text. The records
run back to back and the last one ends at end of file. That is Layout 2
(client 1346 on). A Layout 1 record (clients 1250 to 1341) has no leading
`zodiac_id`, only the one after the icons. Layouts in
docs/file-formats/dbss/zodiacsign_dbss.md.
"""
from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.record_reader import RecordReader
from .model import ZodiacSignRecord

_U8 = struct.Struct("<B")
_U32 = struct.Struct("<I")

_STAR_POSITION_SIZE = 12  # f32 x, y and a constant 1.0
_STAR_PAIR_SIZE = 4  # u16 a, u16 b
# The sign's id, month_begin, month_end, day_begin, day_end and unknown_end.
_TAIL = struct.Struct("<B4HI")

FILE_NAME = "zodiacsign.dbss"


@dataclass(frozen=True)
class RecordLayout:
    """One documented Record shape. `number` is its Layout N in the doc."""

    number: int
    # The record starts with its zodiac_id and repeats it after the icons.
    has_leading_id: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    RecordLayout(2, True, (ClientRange(1346),)),
    RecordLayout(1, False, (ClientRange(1250, 1341),)),
)


def _read_record(reader: RecordReader, row: int, layout: RecordLayout) -> ZodiacSignRecord:
    if layout.has_leading_id:
        reader.skip(_U8.size)
    (float_count,) = reader.unpack(_U32)
    reader.skip(float_count * _STAR_POSITION_SIZE)
    (pairs_count,) = reader.unpack(_U32)
    reader.skip(pairs_count * _STAR_PAIR_SIZE)
    constellation_name = reader.text(wide=True)
    trait_text = reader.text(wide=True)
    icon_small = reader.text(wide=True)
    icon_large = reader.text(wide=True)
    zodiac_id, month_begin, month_end, day_begin, day_end, _ = reader.unpack(_TAIL)
    return ZodiacSignRecord(
        row=row,
        zodiac_id=zodiac_id,
        float_count=float_count,
        pairs_count=pairs_count,
        constellation_name=constellation_name,
        trait_text=trait_text,
        icon_small=icon_small,
        icon_large=icon_large,
        month_begin=month_begin,
        month_end=month_end,
        day_begin=day_begin,
        day_end=day_end,
    )


def parse_zodiacsign_records(data: bytes) -> list[ZodiacSignRecord]:
    """Every record in file order, read with the first layout, in client order, that fits.

    Raises ValueError when under both layouts a record runs past the file or
    bytes are left after the last one.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_records(data, layout))


def _read_records(data: bytes, layout: RecordLayout) -> list[ZodiacSignRecord]:
    reader = RecordReader(data, 0, len(data), FILE_NAME)
    (count,) = reader.unpack(_U32)
    records = [_read_record(reader, row, layout) for row in range(count)]
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME} has {reader.remaining()} bytes after its {count} records")
    return records
