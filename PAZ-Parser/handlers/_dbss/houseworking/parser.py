"""`houseworking.dbss`: the work a worker can do at a house installation (a crafting tool).

    u32 count | count x row
    row: u32 work_count | work_count x (u32 exchange_key, u32 unit_production)
         | install_object_key

The row key sits after the work list. It is a character key, a u32 in Layout 3
(client 3561 on) and a u16 in Layout 2 (clients 2726 to 3537) and Layout 1.
Layout 1 (clients 1267 to 2717) stores the exchange key as a u16, so a work
entry is 6 bytes. Nothing in the file names its layout, so it is read with
the first layout, in client order, whose rows end at the last byte.
`houseworkingoffset.dbss` (u32 count, then key, offset and size per row)
points at the row start. Full layout in docs/file-formats/dbss/houseworking_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "houseworking.dbss"
OFFSET_FILE = "houseworkingoffset.dbss"
KEY_FIELD = "install_object_key"

_U32 = struct.Struct("<I")


@dataclass(frozen=True)
class WorkLayout:
    """One documented Work shape. `number` is its Layout N in the doc."""

    number: int
    work: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    # install_object_key
    key: struct.Struct = struct.Struct("<H")


# Newest first. Client 3561 widened install_object_key from u16 to u32, client 2726 exchange_key from u16 to u32.
LAYOUTS = (
    WorkLayout(3, struct.Struct("<II"), (ClientRange(WIDE_KEY_CLIENT),), struct.Struct("<I")),
    WorkLayout(2, struct.Struct("<II"), (ClientRange(2726, LAST_NARROW_KEY_CLIENT),)),
    WorkLayout(1, struct.Struct("<HI"), (ClientRange(1267, 2717),)),
)


def _read_row(reader: RecordReader, layout: WorkLayout) -> dict:
    (work_count,) = reader.unpack(_U32)
    works = [
        dict(zip(("exchange_key", "unit_production"), reader.unpack(layout.work)))
        for _ in range(work_count)
    ]
    (install_object_key,) = reader.unpack(layout.key)
    return {KEY_FIELD: install_object_key, "works": works}


def parse_houseworking_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout (in client order)
    whose rows end at the last byte of the file.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_counted_records(data, lambda reader: _read_row(reader, layout), FILE_NAME),
    )


def parse_houseworkingoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return parse_bare_offset_rows(data)
