"""The key of an NPC dialog, as the tables store it and as LOC and the lookups use it.

Up to client 3537 a table stores `dialog_index << 16 | npc_id` in a u32. Client
3561 widened the NPC to a u32: 8 bytes (u32 NPC, u32 index) in the offset files
and before a record, 6 bytes (u32 NPC, u16 index) inside one. LOC types 38 and
39 still hold the 32-bit key on client 3561, so every key leaves the parsers in
that form.

On its own so the parsers `_common/lookup_builders.py` imports can use it
(`dialog.py` reads the lookup indexes).
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.pabr_offset import PABR_MAGIC, PABR_TAIL_SIZE, PabrOffsetRow
from _common.record_reader import RecordReader

_NPC_BITS = 16
_NPC_MASK = 0xFFFF
_COUNT_SIZE = 4


def split_dialog_key(key: int) -> tuple[int, int]:
    """(npc_id, dialog_index) of a 32-bit dialog key."""
    return key & _NPC_MASK, key >> _NPC_BITS


def dialog_key(npc_id: int, dialog_index: int) -> int:
    """The 32-bit key of one NPC dialog.

    Raises ValueError on an NPC ID above 16 bits, which would change the dialog index.
    """
    if npc_id > _NPC_MASK:
        raise ValueError(f"NPC {npc_id} does not fit the 16 bits of a dialog key")
    return dialog_index << _NPC_BITS | npc_id


@dataclass(frozen=True)
class DialogKeyLayout:
    """How one group of clients stores the (npc_id, dialog_index) pair."""

    # The key column of an offset file, repeated before each record.
    key: struct.Struct
    # The copy inside a record.
    record_key: struct.Struct

    @property
    def offset_row_size(self) -> int:
        return self.key.size + _OFFSET_AND_SIZE.size

    def read_record_key(self, reader: RecordReader) -> int:
        return dialog_key(*reader.unpack(self.record_key))


_OFFSET_AND_SIZE = struct.Struct("<II")
DIALOG_KEY_U16 = DialogKeyLayout(struct.Struct("<HH"), struct.Struct("<HH"))
# Client 3561 on.
DIALOG_KEY_U32 = DialogKeyLayout(struct.Struct("<II"), struct.Struct("<IH"))
_KEY_LAYOUTS = (DIALOG_KEY_U32, DIALOG_KEY_U16)


def pabr_dialog_offset_rows(data: bytes) -> tuple[DialogKeyLayout, list[PabrOffsetRow]]:
    """The key layout and the rows of a `PABR` dialog offset file; `entry_id` is the 32-bit key.

    Raises ValueError on a missing magic or a size that fits no key layout.
    """
    if data[: len(PABR_MAGIC)] != PABR_MAGIC:
        raise ValueError("dialog offset table does not start with PABR magic")
    return _offset_rows(data, len(PABR_MAGIC), PABR_TAIL_SIZE)


def bare_dialog_offset_rows(data: bytes) -> tuple[DialogKeyLayout, list[PabrOffsetRow]]:
    """`pabr_dialog_offset_rows` for a file with no magic and no trailer."""
    return _offset_rows(data, 0, 0)


def _offset_rows(data: bytes, count_at: int, tail_size: int) -> tuple[DialogKeyLayout, list[PabrOffsetRow]]:
    start = count_at + _COUNT_SIZE
    if len(data) < start:
        raise ValueError("dialog offset table is too short to hold its row count")

    count = u32(data, count_at)
    rows_size = len(data) - tail_size - start
    for layout in _KEY_LAYOUTS:
        if count * layout.offset_row_size == rows_size:
            break
    else:
        raise ValueError(f"dialog offset table declares {count:,} rows in {rows_size:,} bytes, which fits no key layout")

    return layout, [
        PabrOffsetRow(
            dialog_key(*layout.key.unpack_from(data, row)),
            *_OFFSET_AND_SIZE.unpack_from(data, row + layout.key.size),
        )
        for row in range(start, start + rows_size, layout.offset_row_size)
    ]
