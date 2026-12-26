"""`commandtooltip.dbss`: the key combination text of each skill tooltip, for keyboard and for console pad.

    u32 count | count x (u32 key_hash | str16 pc_command_kr | str16 console_command_kr | u32 text_no)

`key_hash` is `key_hash()` (`_common/string_hash.py`) of the row's string key
(`WARRIOR_01`, a `skilltype.dbss` `pattern_control`); the key itself is not
stored. `commandtooltipoffset.dbss` is a `PABR` index (u32 key hash, offset
and size per row) that points at the row start. That is Layout 3 in
docs/file-formats/dbss/commandtooltip_dbss.md; Layout 2 (clients 1239 to
1524) has no `console_command_kr`, which is then None. Nothing in the file
names which of the two it is, so it is read with the first layout, in client
order, whose rows end at the end of the file.

Client 1230 has a `PABR` file (Layout 1):

    PABR | u32 count | count x (u32 key_hash | u32 pc_command_kr_ref | u32 text_no)
    | string table | u32 string_table_start | u32 0

`pc_command_kr_ref` is the string table index of the text.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_strings import read_pabr_records, read_string_table, string_at
from _common.record_reader import RecordReader


FILE_NAME = "commandtooltip.dbss"
OFFSET_FILE = "commandtooltipoffset.dbss"
KEY_FIELD = "key_hash"

_U32 = struct.Struct("<I")
# key_hash, pc_command_kr_ref, text_no
_PABR_ROW = struct.Struct("<III")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    has_console_command: bool
    # A PABR file with its texts in the string table instead of in the rows.
    is_pabr: bool = False
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    RowLayout(3, has_console_command=True, clients=(ClientRange(1529),)),
    RowLayout(2, has_console_command=False, clients=(ClientRange(1239, 1524),)),
    RowLayout(1, has_console_command=False, is_pabr=True, clients=(ClientRange(1230, 1230),)),
)


def _record(key: int, pc_command_kr: str, console_command_kr: str | None, text_no: int) -> dict:
    return {
        KEY_FIELD: key,
        "pc_command_kr": pc_command_kr,
        "console_command_kr": console_command_kr,
        "text_no": text_no,
    }


def _read_row(reader: RecordReader, layout: RowLayout) -> dict:
    (key,) = reader.unpack(_U32)
    pc_command_kr = reader.text(wide=True)
    console_command_kr = reader.text(wide=True) if layout.has_console_command else None
    (text_no,) = reader.unpack(_U32)
    return _record(key, pc_command_kr, console_command_kr, text_no)


def _read_pabr(data: bytes) -> list[dict]:
    strings = read_string_table(data)

    def read_row(reader: RecordReader) -> dict:
        key, pc_command_kr_ref, text_no = reader.unpack(_PABR_ROW)
        return _record(key, string_at(strings, pc_command_kr_ref), None, text_no)

    return read_pabr_records(data, read_row, FILE_NAME)


def _parse(data: bytes, layout: RowLayout) -> list[dict]:
    if layout.is_pabr:
        return _read_pabr(data)
    return read_counted_records(data, lambda reader: _read_row(reader, layout), FILE_NAME)


def parse_commandtooltip_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout that fits.

    Raises ValueError, naming where each layout broke, when in every layout a
    row runs past the file or the rows do not end at its last byte.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse(data, layout))
