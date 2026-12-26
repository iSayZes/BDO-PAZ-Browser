"""`petexp.dbss`: pet EXP curves, one fixed-capacity record per EXP table ID.

    u32 count | count x (u16 key_prefix | Data Payload)
    Data Payload: u16 exp_table_id | u32 max_level | u64[capacity] level_exp

`petexpoffset.dbss` (u32 count, then u16 key, offset and size per row) points
at each payload, past its key prefix. Layout 3 (client 1964 on) holds 50
`level_exp` slots, Layout 2 (clients 1346 to 1958) 40. Layout 1 (clients 1261
to 1341) holds 40 and has no key prefix. The payload size in the offset rows
and the file size tell them apart. Full layouts in
docs/file-formats/dbss/petexp_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import PabrOffsetRow, check_payloads_fill_file, key_prefix_size, parse_bare_offset_rows


_FILE_NAME = "petexp.dbss"
# petexp.dbss opens with a u32 record count.
_DATA_HEADER_SIZE = 4
# The copy of the EXP table ID in front of a payload.
_KEY = struct.Struct("<H")
# u16 exp_table_id | u32 max_level
_PAYLOAD_HEAD = struct.Struct("<HI")
_EXP_SIZE = 8


@dataclass(frozen=True)
class ExpLayout:
    """One documented payload. `number` is its Layout N in the doc."""

    number: int
    level_capacity: int
    # A copy of exp_table_id sits in front of the payload.
    has_key_prefix: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()

    @property
    def payload_size(self) -> int:
        return _PAYLOAD_HEAD.size + self.level_capacity * _EXP_SIZE

    @property
    def prefix_size(self) -> int:
        return _KEY.size if self.has_key_prefix else 0


# Newest first. Client 1346 added the key prefix, client 1964 raised the
# level capacity from 40 to 50.
LAYOUTS = (
    ExpLayout(3, 50, True, (ClientRange(1964),)),
    ExpLayout(2, 40, True, (ClientRange(1346, 1958),)),
    ExpLayout(1, 40, False, (ClientRange(1261, 1341),)),
)
assert [layout.payload_size for layout in LAYOUTS] == [406, 326, 326]


def parse_petexpoffset_records(data: bytes) -> list[dict]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    rows = parse_bare_offset_rows(data)
    prefix_size = key_prefix_size(rows, _DATA_HEADER_SIZE)
    return [
        {
            "exp_table_id": row.entry_id,
            "data_offset": row.offset,
            "data_size": row.size,
            "record_start": row.offset - prefix_size,
        }
        for row in rows
    ]


def _read_table(data: bytes, row: int, offset_row: PabrOffsetRow, layout: ExpLayout) -> list[dict]:
    """One level record per populated `level_exp` slot of the payload `offset_row` points at."""
    data_offset = offset_row.offset
    data_size = offset_row.size
    record_start = data_offset - layout.prefix_size
    if record_start < _DATA_HEADER_SIZE or data_offset + data_size > len(data):
        raise ValueError(f"pet exp record {row} exceeds file size")
    if data_size != layout.payload_size:
        raise ValueError(f"pet exp record {row} payload is {data_size} bytes, expected {layout.payload_size}")

    prefix_id: int | None = _KEY.unpack_from(data, record_start)[0] if layout.has_key_prefix else None
    exp_table_id, max_level = _PAYLOAD_HEAD.unpack_from(data, data_offset)
    if max_level > layout.level_capacity:
        raise ValueError(f"pet exp record {row} max_level exceeds capacity")

    level_exp = struct.unpack_from(f"<{layout.level_capacity}Q", data, data_offset + _PAYLOAD_HEAD.size)
    return [
        {
            "row": row,
            "exp_table_id": exp_table_id,
            "prefix_exp_table_id": prefix_id,
            "offset_exp_table_id": offset_row.entry_id,
            "key_match": exp_table_id == offset_row.entry_id and prefix_id in (None, exp_table_id),
            "max_level": max_level,
            "level": level,
            "required_exp": required_exp,
            "data_offset": data_offset,
            "data_size": data_size,
        }
        for level, required_exp in enumerate(level_exp[:max_level], start=1)
    ]


def _read_layout(data: bytes, offset_rows: list[PabrOffsetRow], layout: ExpLayout) -> list[dict]:
    check_payloads_fill_file(
        offset_rows, data, _FILE_NAME, header_size=_DATA_HEADER_SIZE, prefix_size=layout.prefix_size
    )
    return [
        record
        for row, offset_row in enumerate(offset_rows)
        for record in _read_table(data, row, offset_row, layout)
    ]


def parse_petexp_records(data: bytes, offset_data: bytes) -> list[dict]:
    """One record per populated level of every EXP table, in offset row order.

    `prefix_exp_table_id` is None on a layout without the key prefix. Raises
    ValueError, naming where each layout broke, when no layout's payload fits
    every offset row or the payloads do not fill the file.
    """
    offset_rows = parse_bare_offset_rows(offset_data)
    return parse_with_layouts(LAYOUTS, _FILE_NAME, lambda layout: _read_layout(data, offset_rows, layout))
