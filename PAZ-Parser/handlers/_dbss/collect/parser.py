"""`collect.dbss`: gathering rules per Collect character.

A u32 row count, then rows back to back to the end of the file: the u16
character key, the name as a u64-prefixed UTF-16 string (empty on every
row), the key again, the gathering kind, time and HP, the product drop
group, three tool slots with a drop group each, 12 unknown bytes, the action
point and two spawn times. That is Layout 2 (client 2726 on). Layout 1
(clients 1346 to 2039) stores the drop groups as u16 and has no 12 unknown
bytes. Nothing in the file names its layout, so it is read with the first
layout, in client order, whose rows end at the last byte.
`collectoffset.dbss` points 2 bytes into a row, at the name, so the walk
from the start needs no index. Layouts in docs/file-formats/dbss/collect_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, client_order
from _common.counted_rows import read_counted_records
from _common.record_reader import RecordReader


FILE_NAME = "collect.dbss"
OFFSET_FILE = "collectoffset.dbss"
SLOT_COUNT = 3
# The tool type of an empty slot on the live client; its drop key is 0.
# Client 1784 writes 15 there.
EMPTY_TOOL_TYPE = 19

_CHARACTER_KEY = struct.Struct("<H")
_TOOL_TYPES = struct.Struct(f"<{SLOT_COUNT}B")
# action_point, spawn_delay_time, spawn_variable_time
_TAIL = struct.Struct("<III")


@dataclass(frozen=True)
class CollectLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # character_key_dup, product_data_type, product_time, product_hp,
    # product_decrease_hp, product_item_drop_key
    product: struct.Struct
    drop_keys: struct.Struct
    # The unknown bytes after the drop keys, None where the layout has none.
    unknown: struct.Struct | None
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 2726 widened the drop groups to u32 and added the
# 12 unknown bytes.
LAYOUTS = (
    CollectLayout(
        2, struct.Struct("<HBIffI"), struct.Struct(f"<{SLOT_COUNT}I"), struct.Struct("<12s"), (ClientRange(2726),)
    ),
    CollectLayout(1, struct.Struct("<HBIffH"), struct.Struct(f"<{SLOT_COUNT}H"), None, (ClientRange(1346, 2039),)),
)


def parse_collect_records(data: bytes) -> list[dict]:
    """Every row, in file order, read with the first layout (in client order)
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


def _read_row(reader: RecordReader, layout: CollectLayout) -> dict:
    (character_key,) = reader.unpack(_CHARACTER_KEY)
    name = reader.text(wide=True)
    (
        character_key_dup,
        product_data_type,
        product_time,
        product_hp,
        product_decrease_hp,
        product_item_drop_key,
    ) = reader.unpack(layout.product)
    tool_types = reader.unpack(_TOOL_TYPES)
    drop_keys = reader.unpack(layout.drop_keys)
    unknown = None if layout.unknown is None else reader.unpack(layout.unknown)[0].hex()
    action_point, spawn_delay_time, spawn_variable_time = reader.unpack(_TAIL)
    return {
        "character_key": character_key,
        "name": name,
        "character_key_dup": character_key_dup,
        "product_data_type": product_data_type,
        "product_time": product_time,
        "product_hp": product_hp,
        "product_decrease_hp": product_decrease_hp,
        "product_item_drop_key": product_item_drop_key,
        "collect_tool_types": list(tool_types),
        "collect_item_drop_keys": list(drop_keys),
        "unknown_name_22": unknown,
        "action_point": action_point,
        "spawn_delay_time": spawn_delay_time,
        "spawn_variable_time": spawn_variable_time,
    }
