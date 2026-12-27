"""`houseinforeceipe.dbss`: the house uses (receipes) a node house can be set to.

A u32 row count, then the rows back to back with no `PABR` magic and no
string table. A Layout 4 row (client 2726 on) is the receipe key, the
`houseinfoneeditem.dbss` key, a u64-prefixed UTF-16LE Korean name, the use
type, icon type and one unknown byte, five counted u32 lists of item exchange
keys (house levels 1 to 5), a u32 text_no and a counted u8 list of worker
species. Layout 3 (clients 2207 to 2717) lists the exchange keys as u16, and so
do the older ones. Layout 2 (clients 2142 to 2203) holds the use type only, and
Layout 1 (clients 1304 to 2138) also ends after text_no. Nothing in the file
names its layout, so it is read with the first layout, in client order, that
reads every row
to the end of the file. `houseinforeceipeoffset.dbss` points at each row's
key. Layout in docs/file-formats/dbss/houseinforeceipe_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.record_reader import RecordReader


FILE_NAME = "houseinforeceipe.dbss"
OFFSET_FILE = "houseinforeceipeoffset.dbss"
LEVEL_COUNT = 5

_COUNT_SIZE = 4
_HEAD = struct.Struct("<IH")
_U8 = struct.Struct("<B")
_ICON_AND_TAIL = struct.Struct("<BB")
_U32 = struct.Struct("<I")


@dataclass(frozen=True)
class ReceipeLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # icon_type and unknown_tail_02 after house_use_type.
    has_icon: bool
    # The counted worker_species at the end of the row.
    has_species: bool
    # Size and struct code of one level list exchange key.
    key_size: int
    key_code: str
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    ReceipeLayout(4, has_icon=True, has_species=True, key_size=4, key_code="I", clients=(ClientRange(2726),)),
    ReceipeLayout(3, has_icon=True, has_species=True, key_size=2, key_code="H", clients=(ClientRange(2207, 2717),)),
    ReceipeLayout(2, has_icon=False, has_species=True, key_size=2, key_code="H", clients=(ClientRange(2142, 2203),)),
    ReceipeLayout(1, has_icon=False, has_species=False, key_size=2, key_code="H", clients=(ClientRange(1304, 2138),)),
)


def parse_houseinforeceipe_records(data: bytes) -> list[dict]:
    """Every receipe row, in file order, read with the first layout (in client
    order) that reads every row to the end of the file.

    Raises ValueError, naming where each layout broke, when none fits: a row
    runs past the end of the file or bytes are left after the last row.
    """
    if len(data) < _COUNT_SIZE:
        raise ValueError(f"{FILE_NAME} is too short to hold its row count")

    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))


def _read_rows(data: bytes, layout: ReceipeLayout) -> list[dict]:
    count = u32(data, 0)
    cursor = _COUNT_SIZE
    records: list[dict] = []
    for index in range(count):
        record, cursor = _read_row(data, cursor, layout, f"{FILE_NAME} row {index}")
        records.append(record)

    if cursor != len(data):
        raise ValueError(f"{FILE_NAME}: {len(data) - cursor} bytes left after row {count - 1}")
    return records


def _read_row(data: bytes, start: int, layout: ReceipeLayout, label: str) -> tuple[dict, int]:
    """The row at `start` and where the next row starts.

    The fields the layout does not store are None.
    """
    reader = RecordReader(data, start, len(data), label)
    receipe_key, need_item_key = reader.unpack(_HEAD)
    name_kr = reader.text(wide=True)
    (house_use_type,) = reader.unpack(_U8)
    icon_type, unknown_tail_02 = reader.unpack(_ICON_AND_TAIL) if layout.has_icon else (None, None)
    level_exchanges = [_read_list(reader, layout.key_size, layout.key_code) for _ in range(LEVEL_COUNT)]
    (text_no,) = reader.unpack(_U32)
    worker_species = _read_list(reader, 1, "B") if layout.has_species else None
    record = {
        "receipe_key": receipe_key,
        "need_item_key": need_item_key,
        "name_kr": name_kr,
        "house_use_type": house_use_type,
        "icon_type": icon_type,
        "unknown_tail_02": unknown_tail_02,
        "level_exchanges": level_exchanges,
        "text_no": text_no,
        "worker_species": worker_species,
    }
    return record, reader.pos


def _read_list(reader: RecordReader, item_size: int, code: str) -> list[int]:
    """A u32 count, then `count` values of `item_size` bytes.

    Raises ValueError when the count runs past the end of the file.
    """
    (count,) = reader.unpack(_U32)
    if count * item_size > reader.remaining():
        raise ValueError(f"list of {count:,} values runs past the end of {FILE_NAME}")
    return list(reader.unpack(struct.Struct(f"<{count}{code}")))
