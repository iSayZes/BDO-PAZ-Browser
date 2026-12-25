"""`displayexchangeitemnpc.dbss`: the item exchange list each NPC dialog shows.

A u32 row count, then variable rows: the NPC character key and dialog index
(together the `detail_dialog.dbss` key the index stores), a u64 count, that
many u16 `itemexchangebynpc.dbss` keys, and the NPC key and dialog index again.
The pair is two u16 in Layout 1. Layout 2 (client 3561 on) has a u32 NPC key,
with a u32 dialog index before the list and a u16 one after it.
`displayexchangeitemnpcoffset.dbss` points at the count of a row, so the walk
from the start needs no index. Both layouts in
docs/file-formats/dbss/displayexchangeitemnpc_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.quest.dialog_key import DIALOG_KEY_U16, DIALOG_KEY_U32, DialogKeyLayout


FILE_NAME = "displayexchangeitemnpc.dbss"
OFFSET_FILE = "displayexchangeitemnpcoffset.dbss"

_COUNT_SIZE = 4
_LIST_COUNT = struct.Struct("<Q")
_EXCHANGE_KEY_SIZE = 2


@dataclass(frozen=True)
class RowLayout:
    """One documented row. `number` is its Layout N in the doc."""

    number: int
    keys: DialogKeyLayout
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    RowLayout(2, DIALOG_KEY_U32, (ClientRange(3561),)),
    RowLayout(1, DIALOG_KEY_U16, (ClientRange(1346, 3537),)),
)


def _parse_row(data: bytes, offset: int, keys: DialogKeyLayout) -> tuple[dict, int]:
    """One row at `offset` and the offset after it.

    Raises ValueError when the row runs past the end of the file.
    """
    list_offset = offset + keys.key.size + _LIST_COUNT.size
    if list_offset > len(data):
        raise ValueError(f"row at 0x{offset:X} runs past the end of the file")
    npc_character_key, dialog_index = keys.key.unpack_from(data, offset)
    (item_exchange_count,) = _LIST_COUNT.unpack_from(data, offset + keys.key.size)

    tail_offset = list_offset + item_exchange_count * _EXCHANGE_KEY_SIZE
    end = tail_offset + keys.record_key.size
    if end > len(data):
        raise ValueError(
            f"row at 0x{offset:X} lists {item_exchange_count:,} exchanges and runs past the end of the file"
        )
    item_exchange_keys = list(struct.unpack_from(f"<{item_exchange_count}H", data, list_offset))
    npc_character_key_dup, dialog_index_dup = keys.record_key.unpack_from(data, tail_offset)
    record = {
        "npc_character_key": npc_character_key,
        "dialog_index": dialog_index,
        "item_exchange_count": item_exchange_count,
        "item_exchange_keys": item_exchange_keys,
        "npc_character_key_dup": npc_character_key_dup,
        "dialog_index_dup": dialog_index_dup,
    }
    return record, end


def parse_displayexchangeitemnpc_records(data: bytes) -> list[dict]:
    """Every row, in file order.

    Raises ValueError when the file is not the row count followed by exactly
    that many rows of one layout.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_rows(data, layout.keys))


def _parse_rows(data: bytes, keys: DialogKeyLayout) -> list[dict]:
    if len(data) < _COUNT_SIZE:
        raise ValueError(f"{FILE_NAME} is too short to hold its row count")

    count = u32(data, 0)
    records = []
    offset = _COUNT_SIZE
    for _ in range(count):
        record, offset = _parse_row(data, offset, keys)
        records.append(record)
    if offset != len(data):
        raise ValueError(f"{count:,} rows end at 0x{offset:X}, the file is {len(data):,} bytes")
    return records
