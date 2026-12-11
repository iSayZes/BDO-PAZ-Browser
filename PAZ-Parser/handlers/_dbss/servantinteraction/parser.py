"""`servantinteraction.dbss`: the Horse Communion actions each servant offers.

    u32 count | count x Record, back to back up to EOF
    Record: u16 character_id | u16 character_id_dup | u64 cool_time
            | u64 buff_count | u32 buff_keys x buff_count

`buff_keys` are `servantbuff.dbss` keys. That is Layout 2 (client 3464 on).
Layout 1 (clients 1346 to 3458) stores the buff keys as u16, as
`servantbuff.dbss` does its keys there. Nothing in the file names its layout,
so it is read with the first layout, in client order, that reads it to the
last byte. Full layout in docs/file-formats/dbss/servantinteraction_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, client_order
from _common.record_reader import RecordReader


FILE_NAME = "servantinteraction.dbss"

_COUNT = struct.Struct("<I")
# u16 character_id | u16 character_id_dup | u64 cool_time | u64 buff_count
_HEAD = struct.Struct("<HHQQ")


@dataclass(frozen=True)
class BuffKeyLayout:
    """One documented buff key width. `number` is its Layout N in the doc."""

    number: int
    # The struct format character of one buff key.
    buff_key: str
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 3464 widened the buff keys from u16 to u32.
LAYOUTS = (
    BuffKeyLayout(2, "I", (ClientRange(3464),)),
    BuffKeyLayout(1, "H", (ClientRange(1346, 3458),)),
)


def _parse_record(reader: RecordReader, layout: BuffKeyLayout, index: int) -> dict:
    character_id, character_id_dup, cool_time, buff_count = reader.unpack(_HEAD)
    if character_id_dup != character_id:
        raise ValueError(
            f"{FILE_NAME} record {index} at 0x{reader.pos - _HEAD.size:X} repeats "
            f"character {character_id_dup}, expected {character_id}"
        )
    if buff_count * struct.calcsize(layout.buff_key) > reader.remaining():
        raise ValueError(f"{FILE_NAME} record {index}: {buff_count:,} buff keys run past the file")
    buff_keys = reader.unpack(struct.Struct(f"<{buff_count}{layout.buff_key}"))
    return {
        "character_id": character_id,
        "cool_time": cool_time,
        "buff_keys": list(buff_keys),
    }


def _parse_layout(data: bytes, layout: BuffKeyLayout) -> list[dict]:
    reader = RecordReader(data, 0, len(data), FILE_NAME)
    (count,) = reader.unpack(_COUNT)
    records = [_parse_record(reader, layout, index) for index in range(count)]
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME}: {reader.remaining():,} bytes follow record {count}")
    return records


def parse_servantinteraction_records(data: bytes) -> list[dict]:
    """Every record in file order, read with the first layout (in client order)
    that reads the file to its last byte.

    Raises ValueError, naming where each layout broke, when none fits: a
    record runs past the file, a record's `character_id_dup` differs from its
    `character_id`, or bytes follow the last declared record.
    """
    breaks: list[str] = []
    for layout in client_order(LAYOUTS, lambda layout: layout.clients):
        try:
            return _parse_layout(data, layout)
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
    raise ValueError(f"{FILE_NAME} fits no known layout ({'; '.join(breaks)})")
