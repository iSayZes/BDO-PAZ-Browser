"""`midiinstrument.bss`: the instruments of the music composer.

    PABR | u32 row_count | row_count x row | u32 action_hash_count
    | action_hash_count x u32 | String Table | u32 string_table_start | u32 0
    row: u8 index | u32 bank_name | u32 event_name | u32 ingame_name
         | u64 articulation_count | articulation_count x u8 articulations
         | u32 start_action_hash | u32 end_action_hash | u8 advanced_type
         | u32 instrument_name_type | u8 is_opened | u32 ing_action_count
         | ing_action_count x u32 ing_action_hashes | u8 is_provided
         | u8 unknown_ing_action_hashes_01 | u8 unknown_ing_action_hashes_02
         | u8 unknown_ing_action_hashes_03

That row is Layout 4 (client 1846 on). Older rows lack fields, which are
None in their records:

- Layout 3 (clients 1547 to 1838) ends the row with `is_provided`.
- Layout 2 (1504 to 1537) also has no `is_opened`.
- Layout 1 (1409 to 1500) also has no `advanced_type` or
  `instrument_name_type`.

Nothing in the file names its layout, so it is read with the first layout,
in client order, whose action hash list ends where the string table starts.
`bank_name`, `event_name`, `ingame_name` and `instrument_name_type` index
the string table; the record carries their text as `<field>_text`. The
action hashes are `ascii_key_hash` of action names. Full layout in
docs/file-formats/bss/midiinstrument_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_u32s
from _common.pabr_strings import HEADER_SIZE, checked_string_table_start, read_string_table, string_at
from _common.record_reader import RecordReader


FILE_NAME = "midiinstrument.bss"
KEY_FIELD = "index"
STRING_FIELDS = ("bank_name", "event_name", "ingame_name", "instrument_name_type")

_COUNT_OFFSET = 4
_HEAD = struct.Struct("<BIIIQ")
_HASHES = struct.Struct("<II")
_TAB = struct.Struct("<BI")
_U8 = struct.Struct("<B")
_U32 = struct.Struct("<I")
_TAIL = struct.Struct("<4B")
_LAST_BYTES = ("unknown_ing_action_hashes_01", "unknown_ing_action_hashes_02", "unknown_ing_action_hashes_03")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # advanced_type and instrument_name_type follow end_action_hash.
    has_tab: bool
    # is_opened follows instrument_name_type.
    has_is_opened: bool
    # Three unknown bytes follow is_provided.
    has_last_bytes: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Clients 1504, 1547 and 1846 each added fields.
LAYOUTS = (
    RowLayout(4, True, True, True, (ClientRange(1846),)),
    RowLayout(3, True, True, False, (ClientRange(1547, 1838),)),
    RowLayout(2, True, False, False, (ClientRange(1504, 1537),)),
    RowLayout(1, False, False, False, (ClientRange(1409, 1500),)),
)


def _read_row(reader: RecordReader, layout: RowLayout, strings: list[str]) -> dict:
    index, bank_name, event_name, ingame_name, articulation_count = reader.unpack(_HEAD)
    if articulation_count > reader.remaining():
        raise ValueError(f"{FILE_NAME} row {index}: {articulation_count:,} articulations run past the rows")
    articulations = list(reader.unpack(struct.Struct(f"<{articulation_count}B")))
    start_hash, end_hash = reader.unpack(_HASHES)
    advanced_type, instrument_name_type = reader.unpack(_TAB) if layout.has_tab else (None, None)
    is_opened = reader.unpack(_U8)[0] if layout.has_is_opened else None
    (ing_count,) = reader.unpack(_U32)
    if ing_count * _U32.size > reader.remaining():
        raise ValueError(f"{FILE_NAME} row {index}: {ing_count:,} loop actions run past the rows")
    ing_hashes = list(reader.unpack(struct.Struct(f"<{ing_count}I")))
    if layout.has_last_bytes:
        is_provided, *last_bytes = reader.unpack(_TAIL)
    else:
        (is_provided,) = reader.unpack(_U8)
        last_bytes = [None] * len(_LAST_BYTES)
    record = {
        KEY_FIELD: index,
        "bank_name": bank_name,
        "event_name": event_name,
        "ingame_name": ingame_name,
        "articulation_count": articulation_count,
        "articulations": articulations,
        "start_action_hash": start_hash,
        "end_action_hash": end_hash,
        "advanced_type": advanced_type,
        "instrument_name_type": instrument_name_type,
        "is_opened": is_opened,
        "ing_action_count": ing_count,
        "ing_action_hashes": ing_hashes,
        "is_provided": is_provided,
        **dict(zip(_LAST_BYTES, last_bytes, strict=True)),
    }
    texts = {
        f"{field}_text": "" if record[field] is None else string_at(strings, record[field])
        for field in STRING_FIELDS
    }
    return {**record, **texts}


def _read_layout(data: bytes, layout: RowLayout, table_start: int, strings: list[str]) -> tuple[list[dict], list[int]]:
    reader = RecordReader(data, HEADER_SIZE, table_start, FILE_NAME)
    records = [_read_row(reader, layout, strings) for _ in range(u32(data, _COUNT_OFFSET))]
    hashes = read_counted_u32s(reader, f"{FILE_NAME} action hashes")
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME} action hashes end at 0x{reader.pos:X}, the string table starts at 0x{table_start:X}")
    return records, hashes


def parse_midiinstrument(data: bytes) -> tuple[list[dict], list[int]]:
    """Every instrument in file order, with the text of its string indexes,
    and the action hash list, read with the first layout (in client order)
    whose action hash list ends where the string table starts.

    Raises ValueError on a missing magic, or naming where each layout broke
    when none fits.
    """
    table_start = checked_string_table_start(data, FILE_NAME)
    strings = read_string_table(data)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_layout(data, layout, table_start, strings))


def parse_midiinstrument_records(data: bytes) -> list[dict]:
    """The instruments of `parse_midiinstrument()`."""
    return parse_midiinstrument(data)[0]
