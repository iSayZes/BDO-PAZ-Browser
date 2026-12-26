"""`producttool.dbss`: the AutofishingTimePercents value of fishing rods and floats.

    u32 count | count x 28-byte record
    record = u32 item_key | u32 item_key_dup | u32 param_0 | u32 param_1
             | u32 param_2 | u32 param_3 | u32 autofishing_time_percents

`item_key` packs `enchant_level << 24 | item_id` (`_common/item_key.py`).
`producttooloffset.dbss` holds bare u32-keyed index rows that point at
`item_key_dup`, just past each record's first key. The records fill the file,
so the parser reads them in order without the index. That is Layout 2 (client
1346 on). Layout 1 (clients 1267 to 1341) holds the key once, 24 bytes. Layouts
in docs/file-formats/dbss/producttool_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from functools import cached_property

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import parse_counted_rows
from _common.item_key import split_item_key
from _common.pabr_offset import parse_bare_u32_offset_rows


FILE_NAME = "producttool.dbss"
OFFSET_FILE = "producttooloffset.dbss"

_KEY = "item_key"
_KEY_COPY = "item_key_dup"
_VALUES = ("param_0", "param_1", "param_2", "param_3", "autofishing_time_percents")


@dataclass(frozen=True)
class RecordLayout:
    """One documented Record shape, all u32. `number` is its Layout N in the doc."""

    number: int
    fields: tuple[str, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]

    @cached_property
    def record(self) -> struct.Struct:
        return struct.Struct(f"<{len(self.fields)}I")


# Newest first. Client 1346 added the copy of the key.
LAYOUTS = (
    RecordLayout(2, (_KEY, _KEY_COPY, *_VALUES), (ClientRange(1346),)),
    RecordLayout(1, (_KEY, *_VALUES), (ClientRange(1267, 1341),)),
)


def parse_producttool_records(data: bytes) -> list[dict]:
    """Every record in file order, with its item key split into item and level.

    `item_key_dup` is None on Layout 1. Raises ValueError when no layout's
    records fill the file, or when a record's two keys differ: then the record
    size has changed and every field is suspect.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: [
            _record(index, values)
            for index, values in enumerate(parse_counted_rows(data, layout.record, layout.fields, FILE_NAME))
        ],
    )


def _record(index: int, values: dict[str, int]) -> dict:
    item_key, item_key_dup = values[_KEY], values.get(_KEY_COPY)
    if item_key_dup is not None and item_key != item_key_dup:
        raise ValueError(f"{FILE_NAME} record {index}: item_key {item_key} differs from item_key_dup {item_key_dup}")
    item_id, enchant_level = split_item_key(item_key)
    return {_KEY: item_key, _KEY_COPY: item_key_dup, **values, "item_id": item_id, "enchant_level": enchant_level}


def parse_producttooloffset_records(data: bytes) -> list[dict]:
    """Every index row in file order, its key split into item and level.

    Raises ValueError on a count the file cannot hold.
    """
    return [_offset_record(row.entry_id, row.offset, row.size) for row in parse_bare_u32_offset_rows(data)]


def _offset_record(item_key: int, data_offset: int, data_size: int) -> dict:
    item_id, enchant_level = split_item_key(item_key)
    return {
        "item_key": item_key,
        "item_id": item_id,
        "enchant_level": enchant_level,
        "data_offset": data_offset,
        "data_size": data_size,
    }
