"""`base_dialog.dbss`: the base record of every NPC dialog.

`base_dialogoffset.dbss` has the layout and keys of `detail_dialogoffset.dbss`
(`_common/quest/dialog_key.py`): a u32, or 8 bytes from client 3561 on.
Records tile the data file from byte 4:

    key | utf16 name_kr | u32 n + n x utf16 line | u32 text_no | u8 is_chatting_text

Clients 1230 to 1500 (Layout 1) lack `is_chatting_text` and end with `text_no`. The u32 key of Layout 2
(clients 1504 to 3537) became 8 bytes in Layout 3 (client 3561 on).

Strings are a u64 UTF-16 code-unit count plus UTF-16LE text. Full layout in
docs/file-formats/dbss/base_dialog_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import PabrOffsetRow
from _common.quest.dialog_key import DIALOG_KEY_U16, DIALOG_KEY_U32, DialogKeyLayout, dialog_key, pabr_dialog_offset_rows, split_dialog_key
from _common.record_reader import RecordReader

_U32 = struct.Struct("<I")
_TEXT_NO_SIZE = 4
_IS_CHATTING_TEXT_SIZE = 1

FILE_NAME = "base_dialog.dbss"


@dataclass(frozen=True)
class BaseDialogLayout:
    """One documented record shape. `number` is its Layout N in the doc."""

    number: int
    key: DialogKeyLayout
    has_is_chatting_text: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]

    @property
    def tail_size(self) -> int:
        """Bytes after the lines."""
        return _TEXT_NO_SIZE + (_IS_CHATTING_TEXT_SIZE if self.has_is_chatting_text else 0)


# Newest first.
LAYOUTS = (
    BaseDialogLayout(3, DIALOG_KEY_U32, True, (ClientRange(WIDE_KEY_CLIENT),)),
    BaseDialogLayout(2, DIALOG_KEY_U16, True, (ClientRange(1504, LAST_NARROW_KEY_CLIENT),)),
    BaseDialogLayout(1, DIALOG_KEY_U16, False, (ClientRange(1230, 1500),)),
)


@dataclass(frozen=True)
class BaseDialogRecord:
    key: int
    name_kr: str
    lines: tuple[str, ...]

    @property
    def character_id(self) -> int:
        return split_dialog_key(self.key)[0]

    @property
    def dialog_index(self) -> int:
        return split_dialog_key(self.key)[1]


def parse_base_dialog_offset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row in file order; `entry_id` is the dialog key."""
    return pabr_dialog_offset_rows(data)[1]


def parse_base_dialog_record(data: bytes, row: PabrOffsetRow, layout: BaseDialogLayout) -> BaseDialogRecord:
    """Walk one record. Raises ValueError when it does not end at its index size."""
    label = f"base dialog 0x{row.entry_id:08X}"
    reader = RecordReader(data, row.offset, row.offset + row.size, label)
    key = dialog_key(*reader.unpack(layout.key.key))
    if key != row.entry_id:
        raise ValueError(f"record at 0x{row.offset:X} holds key 0x{key:08X}, index says 0x{row.entry_id:08X}")

    name_kr = reader.text(wide=True)
    (line_count,) = reader.unpack(_U32)
    lines = tuple(reader.text(wide=True) for _ in range(line_count))
    reader.skip(layout.tail_size)
    if not reader.at_end():
        raise ValueError(f"{label} ends {reader.remaining()} bytes before its index size")
    return BaseDialogRecord(key=key, name_kr=name_kr, lines=lines)


def parse_base_dialog_records(data: bytes, offset_data: bytes) -> list[BaseDialogRecord]:
    """One record per index row, in index order, read with the first layout, in client order, that fits.

    Raises ValueError when no layout reads every record to exactly its index
    size, naming where each layout broke.
    """
    key_layout, rows = pabr_dialog_offset_rows(offset_data)

    def read(layout: BaseDialogLayout) -> list[BaseDialogRecord]:
        if layout.key is not key_layout:
            raise ValueError("the offset file has the other key width")
        return [parse_base_dialog_record(data, row, layout) for row in rows]

    return parse_with_layouts(LAYOUTS, FILE_NAME, read)
