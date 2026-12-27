"""`floatfishing.dbss`: the fish drop groups of the floating fishing points.

    u32 count | count x 70-byte row:
    u16 fishing_group_key | seven u32 that are 0 in the client | u32 drop_ids[5] | u32 drop_rates[5]

The five slots are treasure, rare, large, general and junk; a rate is on the
1,000,000 = 100% scale, `0` with an empty slot. That is Layout 2 (client
2726 on). Layout 1 (clients 1267 to 2717) stores the drop ids as u16, so a
row is 60 bytes. Nothing in the file names its layout, so it is read with
the first layout, in client order, whose rows end at the last byte.
`floatfishingoffset.dbss` (u32 count, then u16 key, u32 offset and u32 size
per row) points at the row start. Layouts in
docs/file-formats/dbss/floatfishing_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import counted_row_values
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows


FILE_NAME = "floatfishing.dbss"
OFFSET_FILE = "floatfishingoffset.dbss"
KEY_FIELD = "fishing_group_key"
DROP_SLOT_COUNT = 5
# Columns of the FloatFishing_Table sheet that a client build writes as 0.
_SERVER_FIELDS = (
    "min_wait_time",
    "max_wait_time",
    "point_remain_time",
    "min_fish_count",
    "max_fish_count",
    "available_fishing_level",
    "observe_fishing_level",
)
_SERVER_FIELD_COUNT = len(_SERVER_FIELDS)


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 2726 widened drop_ids from u16 to u32.
LAYOUTS = (
    RowLayout(2, struct.Struct(f"<H{_SERVER_FIELD_COUNT}I{DROP_SLOT_COUNT}I{DROP_SLOT_COUNT}I"), (ClientRange(2726),)),
    RowLayout(1, struct.Struct(f"<H{_SERVER_FIELD_COUNT}I{DROP_SLOT_COUNT}H{DROP_SLOT_COUNT}I"), (ClientRange(1267, 2717),)),
)


def _record(values: tuple) -> dict:
    key, *rest = values
    server_values, drops = rest[:_SERVER_FIELD_COUNT], rest[_SERVER_FIELD_COUNT:]
    return {
        KEY_FIELD: key,
        **dict(zip(_SERVER_FIELDS, server_values, strict=True)),
        "drop_ids": list(drops[:DROP_SLOT_COUNT]),
        "drop_rates": list(drops[DROP_SLOT_COUNT:]),
    }


def parse_floatfishing_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout (in client order)
    whose rows fill the file.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: [_record(values) for values in counted_row_values(data, layout.row, FILE_NAME)],
    )


def parse_floatfishingoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return parse_bare_offset_rows(data)
