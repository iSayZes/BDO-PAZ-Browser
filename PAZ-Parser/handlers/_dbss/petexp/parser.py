"""`petexp.dbss`: pet EXP curves, one fixed-capacity record per EXP table ID.

    u32 count | count x (u16 key_prefix | Data Payload)
    Data Payload: u16 exp_table_id | u32 max_level | u64[capacity] level_exp

`petexpoffset.dbss` (u32 count, then u16 key, offset and size per row) points
at each payload, past its key prefix. Layout 2 (client 1964 on) holds 50
`level_exp` slots, Layout 1 (clients 1346 to 1958) 40. The payload size in
the offset rows tells them apart, so the file is read with the first layout,
in client order, whose payload size matches every row. Full layout in
docs/file-formats/dbss/petexp_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, client_order
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows


# petexp.dbss opens with a u32 record count.
_DATA_HEADER_SIZE = 4
# Each offset points just past a u16 copy of the EXP table ID.
_KEY_PREFIX_SIZE = 2
# u16 exp_table_id | u32 max_level
_PAYLOAD_HEAD = struct.Struct("<HI")
_EXP_SIZE = 8


@dataclass(frozen=True)
class ExpLayout:
    """One documented payload. `number` is its Layout N in the doc."""

    number: int
    level_capacity: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()

    @property
    def payload_size(self) -> int:
        return _PAYLOAD_HEAD.size + self.level_capacity * _EXP_SIZE


# Newest first. Client 1964 raised the level capacity from 40 to 50.
LAYOUTS = (
    ExpLayout(2, 50, (ClientRange(1964),)),
    ExpLayout(1, 40, (ClientRange(1346, 1958),)),
)
assert [layout.payload_size for layout in LAYOUTS] == [406, 326]


def parse_petexpoffset_records(data: bytes) -> list[dict]:
    return [
        {
            "exp_table_id": row.entry_id,
            "data_offset": row.offset,
            "data_size": row.size,
            "record_start": row.offset - _KEY_PREFIX_SIZE,
        }
        for row in parse_bare_offset_rows(data)
    ]


def _read_table(data: bytes, row: int, offset_row: PabrOffsetRow, layout: ExpLayout) -> list[dict]:
    """One level record per populated `level_exp` slot of the payload `offset_row` points at."""
    data_offset = offset_row.offset
    data_size = offset_row.size
    record_start = data_offset - _KEY_PREFIX_SIZE
    if record_start < _DATA_HEADER_SIZE or data_offset + data_size > len(data):
        raise ValueError(f"pet exp record {row} exceeds file size")
    if data_size != layout.payload_size:
        raise ValueError(f"pet exp record {row} payload is {data_size} bytes, expected {layout.payload_size}")

    prefix_id = struct.unpack_from("<H", data, record_start)[0]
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
            "key_match": prefix_id == exp_table_id == offset_row.entry_id,
            "max_level": max_level,
            "level": level,
            "required_exp": required_exp,
            "data_offset": data_offset,
            "data_size": data_size,
        }
        for level, required_exp in enumerate(level_exp[:max_level], start=1)
    ]


def _read_layout(data: bytes, offset_rows: list[PabrOffsetRow], layout: ExpLayout) -> list[dict]:
    return [
        record
        for row, offset_row in enumerate(offset_rows)
        for record in _read_table(data, row, offset_row, layout)
    ]


def parse_petexp_records(data: bytes, offset_data: bytes) -> list[dict]:
    """One record per populated level of every EXP table, in offset row order.

    Raises ValueError, naming where each layout broke, when no layout's
    payload fits every offset row.
    """
    offset_rows = parse_bare_offset_rows(offset_data)
    breaks: list[str] = []
    for layout in client_order(LAYOUTS, lambda layout: layout.clients):
        try:
            return _read_layout(data, offset_rows, layout)
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
    raise ValueError(f"petexp.dbss fits no known layout ({'; '.join(breaks)})")
