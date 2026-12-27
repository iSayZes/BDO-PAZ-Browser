"""`audioinfo.bss`: the world's background music and ambience by audio map colour.

    PABR | u32 row_count | row_count x row | 10 x state entry
    | u32 radio_count | radio_count x radio entry
    | u32 unknown_tail_count | unknown_tail_count x u8 unknown_tail
    | String Table | u32 string_table_start | u32 0
    row: u32 color | u32 color_dup | u32 bgm_states[4] | u32 bank_no_environment
    state entry: u8 unknown_00 | u8 unknown_01 | u32 state_group | u32 state_name
    radio entry: u32 unknown_00 | u32 unknown_04 | u32 channel_name | u32 event_name | u8 unknown_10

That is Layout 11 (client 2665 on) of docs/file-formats/bss/audioinfo_bss.md.
No field counts the state entries, so each count is a layout:

- Layout 10 (clients 2000 to 2657): the radio entry has no `unknown_00`
  (None in its records).
- Layout 9 (1958 to 1996): 9 state entries.
- Layout 8 (1945 to 1950): 8 state entries.
- Layout 7 (1914 to 1937): 8 state entries, no radio entries or tail.
- Layout 6 (1866 to 1908): 5 state entries, no radio entries or tail.
- Layout 5 (1069 to 1862): the sound bank row before Wwise
  (u32 color | u32 color_dup | u32 bank_nos[18] | u32 music_indexes[18]
  | u8 unknown_98 | 3 padding bytes | u32 bank_no_environment), no state
  entries, radio entries or tail.
- Layout 4 (1064): 17 banks and music numbers.
- Layout 3 (979 to 1058): 15 banks and music numbers.
- Layout 2 (805 to 972): 14 banks and music numbers.
- Layout 1 (435 to 794): 13 of each, and the file is only the u32 row count
  and the rows, without `PABR` and a string table.

Nothing in the file names its layout, so it is read with the first layout,
in client order, whose parts end where the string table starts (Layout 1: at the
last byte). Every string field indexes the string table. The record carries its text as
`<field>_text`. Each record has a `section`: an area row, a state entry or
a radio entry.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, checked_string_table_start, read_string_table, string_at
from _common.record_reader import RecordReader
from .bgm_states import BGM_TAIL, bgm_fields


FILE_NAME = "audioinfo.bss"
SECTION_AREA = "area"
SECTION_STATE = "state"
SECTION_RADIO = "radio"
# The sheet's situations (its `BankNo_` and `MusicIdx_` pairs) and, for the
# older layouts, the ones each `bank_nos` / `music_indexes` slot holds.
SITUATION_COUNT = 18
_UNDERSEA = 17
_SITUATIONS = tuple(range(SITUATION_COUNT))
_SITUATIONS_TO_1064 = (*range(16), _UNDERSEA)
_SITUATIONS_TO_1058 = (*range(14), _UNDERSEA)
_SITUATIONS_TO_972 = (*range(13), _UNDERSEA)
_SITUATIONS_TO_794 = (*range(12), _UNDERSEA)

_COLORS = struct.Struct("<II")
_STATE_ENTRY = struct.Struct("<BBII")
# u32 unknown_04 | u32 channel_name | u32 event_name | u8 unknown_10
_RADIO_FIELDS = struct.Struct("<IIIB")
_U32 = struct.Struct("<I")

AreaReader = Callable[[RecordReader, list[str]], dict]


def _read_area(reader: RecordReader, strings: list[str]) -> dict:
    """A Layout 6 to 11 row: four Wwise BGM states and the ambience state."""
    color, color_dup = reader.unpack(_COLORS)
    return {
        "section": SECTION_AREA,
        "color": color,
        "color_dup": color_dup,
        **bgm_fields(reader.unpack(BGM_TAIL), strings),
    }


def _read_sound_bank_area(reader: RecordReader, situations: tuple[int, ...]) -> dict:
    """A Layout 1 to 5 row: a sound bank and music number per situation of the layout."""
    count = len(situations)
    color, color_dup = reader.unpack(_COLORS)
    values = reader.unpack(struct.Struct(f"<{2 * count}IB3xI"))
    return {
        "section": SECTION_AREA,
        "color": color,
        "color_dup": color_dup,
        "situations": list(situations),
        "bank_nos": list(values[:count]),
        "music_indexes": list(values[count : 2 * count]),
        "unknown_98": values[-2],
        "bank_no_environment": values[-1],
    }


def _sound_bank_reader(situations: tuple[int, ...]) -> AreaReader:
    return lambda reader, _strings: _read_sound_bank_area(reader, situations)


@dataclass(frozen=True)
class AudioLayout:
    """One documented file shape. `number` is its Layout N in the doc."""

    number: int
    read_area: AreaReader
    state_count: int
    # Radio entries and the unknown tail follow the state entries.
    has_radio: bool
    # A radio entry starts with the u32 unknown_00.
    radio_has_index: bool
    # The file starts with PABR and ends with a string table.
    has_string_table: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. The state entries grew from 5 to 10 and the radio entries
# gained a leading index on client 2665. The sound bank rows of Layouts 1 to 5
# grew from 13 to 18 situations.
LAYOUTS = (
    AudioLayout(11, _read_area, 10, True, True, True, (ClientRange(2665),)),
    AudioLayout(10, _read_area, 10, True, False, True, (ClientRange(2000, 2657),)),
    AudioLayout(9, _read_area, 9, True, False, True, (ClientRange(1958, 1996),)),
    AudioLayout(8, _read_area, 8, True, False, True, (ClientRange(1945, 1950),)),
    AudioLayout(7, _read_area, 8, False, False, True, (ClientRange(1914, 1937),)),
    AudioLayout(6, _read_area, 5, False, False, True, (ClientRange(1866, 1908),)),
    AudioLayout(5, _sound_bank_reader(_SITUATIONS), 0, False, False, True, (ClientRange(1069, 1862),)),
    AudioLayout(4, _sound_bank_reader(_SITUATIONS_TO_1064), 0, False, False, True, (ClientRange(1064, 1064),)),
    AudioLayout(3, _sound_bank_reader(_SITUATIONS_TO_1058), 0, False, False, True, (ClientRange(979, 1058),)),
    AudioLayout(2, _sound_bank_reader(_SITUATIONS_TO_972), 0, False, False, True, (ClientRange(805, 972),)),
    AudioLayout(1, _sound_bank_reader(_SITUATIONS_TO_794), 0, False, False, False, (ClientRange(435, 794),)),
)


def _read_state(reader: RecordReader, strings: list[str]) -> dict:
    unknown_00, unknown_01, state_group, state_name = reader.unpack(_STATE_ENTRY)
    return {
        "section": SECTION_STATE,
        "unknown_00": unknown_00,
        "unknown_01": unknown_01,
        "state_group": state_group,
        "state_group_text": string_at(strings, state_group),
        "state_name": state_name,
        "state_name_text": string_at(strings, state_name),
    }


def _read_radio(reader: RecordReader, layout: AudioLayout, strings: list[str]) -> dict:
    unknown_00 = reader.unpack(_U32)[0] if layout.radio_has_index else None
    unknown_04, channel_name, event_name, unknown_10 = reader.unpack(_RADIO_FIELDS)
    return {
        "section": SECTION_RADIO,
        "unknown_00": unknown_00,
        "unknown_04": unknown_04,
        "unknown_04_text": string_at(strings, unknown_04),
        "channel_name": channel_name,
        "channel_name_text": string_at(strings, channel_name),
        "event_name": event_name,
        "event_name_text": string_at(strings, event_name),
        "unknown_10": unknown_10,
    }


def _read_radios(reader: RecordReader, layout: AudioLayout, strings: list[str]) -> list[dict]:
    """The radio entries, then skip the unknown tail bytes after them."""
    (radio_count,) = reader.unpack(_U32)
    radios = [_read_radio(reader, layout, strings) for _ in range(radio_count)]
    (tail_count,) = reader.unpack(_U32)
    reader.skip(tail_count)
    return radios


def _read_layout(data: bytes, layout: AudioLayout) -> list[dict]:
    """Every part under `layout`. Raises ValueError when they do not end where the layout says."""
    if layout.has_string_table:
        rows_start, rows_end = HEADER_SIZE, checked_string_table_start(data, FILE_NAME)
        strings = read_string_table(data)
    else:
        rows_start, rows_end, strings = _U32.size, len(data), []
    reader = RecordReader(data, rows_start, rows_end, FILE_NAME)
    records = [layout.read_area(reader, strings) for _ in range(u32(data, rows_start - _U32.size))]
    records += [_read_state(reader, strings) for _ in range(layout.state_count)]
    if layout.has_radio:
        records += _read_radios(reader, layout, strings)
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME} parts end at 0x{reader.pos:X}, not at 0x{rows_end:X}")
    return records


def parse_audioinfo_records(data: bytes) -> list[dict]:
    """The area rows, then the state entries, then the radio entries, each in
    file order, read with the first layout (in client order) whose parts end
    where the string table starts, or in Layout 1 where the file ends.

    Raises ValueError naming where each layout broke when none fits.
    """
    if len(data) < HEADER_SIZE:
        raise ValueError(f"{FILE_NAME} is too short to hold its row count")
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_layout(data, layout))
