"""`form.dbss`: the forms (looks) of horses and other mounts.

    u32 count | count x row
    row: u16 index | u16 index_dup | u8 type | u32 action_index | u16 tier
         | str16 icon_1 | str16 icon_2
         | u32 character_key_count | character_key_count x u16 character_keys

That is Layout 2 (client 1996 on). A Layout 1 row (clients 1346 to 1991)
ends after `icon_2`, and its `character_keys` is None. Nothing in the file
names its layout, so it is read with the first layout, in client order, whose
rows end at the last byte. `formoffset.dbss` (u32 count, then u16 index,
offset and size per row) points 2 bytes into a row, at `index_dup`. Full
layout in docs/file-formats/dbss/form_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, client_order
from _common.counted_rows import read_counted_records
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "form.dbss"
OFFSET_FILE = "formoffset.dbss"
KEY_FIELD = "index"

_HEAD = struct.Struct("<HHBIH")
_HEAD_FIELDS = (KEY_FIELD, "index_dup", "type", "action_index", "tier")
_U32 = struct.Struct("<I")
_CHARACTER_KEY_SIZE = 2


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # The row ends with the u32-counted character key list.
    has_character_keys: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 1996 added the character key list.
LAYOUTS = (
    RowLayout(2, True, (ClientRange(1996),)),
    RowLayout(1, False, (ClientRange(1346, 1991),)),
)


def _read_character_keys(reader: RecordReader) -> list[int]:
    (count,) = reader.unpack(_U32)
    if count * _CHARACTER_KEY_SIZE > reader.remaining():
        raise ValueError(f"{FILE_NAME} character key count {count:,} at 0x{reader.pos - _U32.size:X} runs past the end")
    return list(reader.unpack(struct.Struct(f"<{count}H")))


def _read_row(reader: RecordReader, layout: RowLayout) -> dict:
    head: dict[str, object] = dict(zip(_HEAD_FIELDS, reader.unpack(_HEAD), strict=True))
    icon_1 = reader.text(wide=True)
    icon_2 = reader.text(wide=True)
    character_keys = _read_character_keys(reader) if layout.has_character_keys else None
    return {**head, "icon_1": icon_1, "icon_2": icon_2, "character_keys": character_keys}


def parse_form_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout (in client order)
    whose rows end at the last byte of the file.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    breaks: list[str] = []
    for layout in client_order(LAYOUTS, lambda layout: layout.clients):
        try:
            return read_counted_records(data, lambda reader: _read_row(reader, layout), FILE_NAME)
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
    raise ValueError(f"{FILE_NAME} fits no known layout ({'; '.join(breaks)})")


def parse_formoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return parse_bare_offset_rows(data)
