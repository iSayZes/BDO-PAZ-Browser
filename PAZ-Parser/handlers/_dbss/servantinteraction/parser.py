"""`servantinteraction.dbss`: the Horse Communion actions each servant offers.

    u32 count | count x Record, back to back up to EOF
    Record: u32 character_id | u32 character_id_dup | u64 cool_time
            | u64 buff_count | u32 buff_keys x buff_count

`buff_keys` are `servantbuff.dbss` keys. That is Layout 3 (client 3561 on).
Layout 2 (clients 3464 to 3537) stores the two character IDs as u16. Layout 1
(clients 1346 to 3458) stores the buff keys as u16 as well, as
`servantbuff.dbss` does its keys there. Nothing in the file names its layout,
so it is read with the first layout, in client order, that reads it to the
last byte. Full layout in docs/file-formats/dbss/servantinteraction_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.record_reader import RecordReader


FILE_NAME = "servantinteraction.dbss"

_COUNT = struct.Struct("<I")


@dataclass(frozen=True)
class InteractionLayout:
    """One documented Record shape. `number` is its Layout N in the doc."""

    number: int
    # character_id | character_id_dup | u64 cool_time | u64 buff_count
    head: struct.Struct
    # The struct format character of one buff key.
    buff_key: str
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 3464 widened the buff keys from u16 to u32, client 3561 the character IDs.
LAYOUTS = (
    InteractionLayout(3, struct.Struct("<IIQQ"), "I", (ClientRange(3561),)),
    InteractionLayout(2, struct.Struct("<HHQQ"), "I", (ClientRange(3464, 3537),)),
    InteractionLayout(1, struct.Struct("<HHQQ"), "H", (ClientRange(1346, 3458),)),
)


def _parse_record(reader: RecordReader, layout: InteractionLayout, index: int) -> dict:
    character_id, character_id_dup, cool_time, buff_count = reader.unpack(layout.head)
    if character_id_dup != character_id:
        raise ValueError(
            f"{FILE_NAME} record {index} at 0x{reader.pos - layout.head.size:X} repeats "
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


def _parse_layout(data: bytes, layout: InteractionLayout) -> list[dict]:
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
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_layout(data, layout))
