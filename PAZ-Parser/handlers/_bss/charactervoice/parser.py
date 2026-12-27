"""`charactervoice.bss`: the voices a character can pick, per appearance type.

    PABR | u32 record_count | record_count x row | String Table
    | u32 string_table_start | u32 0
    row: character_key | 2 x (u32 voice_type_count | voice_type_count x u32 voice_types)
         | u32 voice_count[2]

Each `voice_types` entry indexes the string table (`PC_VCE_1Warrior_1`).
The two lists and counts are appearance types 0 and 1. `character_key`
is a u32 in Layout 3 (client 3561 on) and a u16 before. Layout 1 (clients 435
to 794) is the row count and the rows of Layout 2 (clients 805 to 3537) without
the PABR frame, and its lists hold each voice name as a str8. Layouts in
docs/file-formats/bss/charactervoice_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_u32s
from _common.pabr_frame import LAST_BARE_CLIENT, PABR_CLIENT, read_framed_records
from _common.pabr_strings import check_pabr, read_string_table, string_at
from _common.record_reader import RecordReader


FILE_NAME = "charactervoice.bss"
KEY_FIELD = "character_key"
APPEARANCE_TYPES = 2

_U32 = struct.Struct("<I")
_VOICE_COUNTS = struct.Struct(f"<{APPEARANCE_TYPES}I")


@dataclass(frozen=True)
class VoiceLayout:
    """One documented file shape. `number` is its Layout N in the doc."""

    number: int
    character_key: struct.Struct
    # The PABR frame with a string table. Without it the lists hold the names.
    is_pabr: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    VoiceLayout(3, _U32, True, (ClientRange(WIDE_KEY_CLIENT),)),
    VoiceLayout(2, struct.Struct("<H"), True, (ClientRange(PABR_CLIENT, LAST_NARROW_KEY_CLIENT),)),
    VoiceLayout(1, struct.Struct("<H"), False, (ClientRange(435, LAST_BARE_CLIENT),)),
)


def _read_names(reader: RecordReader) -> list[str]:
    (count,) = reader.unpack(_U32)
    return [reader.text(wide=False) for _ in range(count)]


def _read_row(reader: RecordReader, key: struct.Struct, strings: list[str] | None) -> dict:
    """One row. `strings` is the string table, None where the lists hold the names."""
    (character_key,) = reader.unpack(key)
    if strings is None:
        voice_types = None
        voice_names = [_read_names(reader) for _ in range(APPEARANCE_TYPES)]
    else:
        voice_types = [read_counted_u32s(reader, "voice types") for _ in range(APPEARANCE_TYPES)]
        voice_names = [[string_at(strings, index) for index in indexes] for indexes in voice_types]
    return {
        KEY_FIELD: character_key,
        "voice_types": voice_types,
        "voice_names": voice_names,
        "voice_count": list(reader.unpack(_VOICE_COUNTS)),
    }


def _read_rows(data: bytes, layout: VoiceLayout) -> list[dict]:
    strings: list[str] | None = None
    if layout.is_pabr:
        check_pabr(data, FILE_NAME)
        strings = read_string_table(data)
    return read_framed_records(
        data, lambda reader: _read_row(reader, layout.character_key, strings), FILE_NAME, layout.is_pabr
    )


def parse_charactervoice_records(data: bytes) -> list[dict]:
    """Every row in file order, with its voice names.

    `voice_types`, the string table indexes of the names, is None in Layout 1.
    Raises ValueError when under no layout the rows end where the string table
    or the file does.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))
