"""`servantmating.bss` / `servantmating.dbss`: horse breeding grade bands.

    u32 count | count x Row, ending at EOF
    Row: u32 key | u32 key_dup | u16 average_grade | u16 result_max_grade
         | u16 result_min_grade | imperial_steed_character_id
         | u32 imperial_steed_rate

`imperial_steed_character_id` is a u32 in Layout 3 (client 3561 on, a 22-byte
row) and a u16 in Layout 2 (a 20-byte row). Layout 1 ends at
`result_min_grade` (a 14-byte row). Clients 1346 to 2783 name the file
`servantmating.dbss`. Layouts in docs/file-formats/bss/servantmating_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange, parse_with_layouts


FILE_NAME = "servantmating.bss"

_COUNT = struct.Struct("<I")
_GRADE_FIELDS = ("average_grade", "result_max_grade", "result_min_grade")
_STEED_FIELDS = ("imperial_steed_character_id", "imperial_steed_rate")
_FIELDS = ("key", *_GRADE_FIELDS, *_STEED_FIELDS)


@dataclass(frozen=True)
class MatingLayout:
    """One documented row: its Layout N, the row, the fields after both keys and the test clients it reads."""

    number: int
    row: struct.Struct
    fields: tuple[str, ...]
    clients: tuple[ClientRange, ...]


LAYOUTS = (
    MatingLayout(3, struct.Struct("<IIHHHII"), (*_GRADE_FIELDS, *_STEED_FIELDS), (ClientRange(WIDE_KEY_CLIENT),)),
    MatingLayout(
        2, struct.Struct("<IIHHHHI"), (*_GRADE_FIELDS, *_STEED_FIELDS), (ClientRange(2468, LAST_NARROW_KEY_CLIENT),)
    ),
    MatingLayout(1, struct.Struct("<IIHHH"), _GRADE_FIELDS, (ClientRange(435, 794), ClientRange(1346, 2460))),
)


def parse_servantmating_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout, in client order, that fits.

    The two `imperial_steed_*` fields are None on Layout 1. Raises
    ValueError, naming where each layout broke, when none fits: the rows do
    not end exactly at EOF or a row's `key_dup` differs from its `key`.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))


def _read_rows(data: bytes, layout: MatingLayout) -> list[dict]:
    if len(data) < _COUNT.size:
        raise ValueError(f"{FILE_NAME} is too short to hold its row count")
    (count,) = _COUNT.unpack_from(data)
    rows_end = _COUNT.size + count * layout.row.size
    if rows_end != len(data):
        raise ValueError(f"{FILE_NAME} declares {count} rows ending at 0x{rows_end:X}, the file ends at 0x{len(data):X}")

    records = []
    for pos in range(_COUNT.size, rows_end, layout.row.size):
        key, key_dup, *values = layout.row.unpack_from(data, pos)
        if key_dup != key:
            raise ValueError(f"{FILE_NAME} row at 0x{pos:X} repeats key {key_dup}, expected {key}")
        records.append({**dict.fromkeys(_FIELDS), "key": key, **dict(zip(layout.fields, values, strict=True))})
    return records
