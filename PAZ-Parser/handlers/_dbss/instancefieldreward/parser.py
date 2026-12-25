"""`instancefieldreward.dbss`: the rewards of an instance dungeon.

    u32 count | count x Row
    Row: u16 instance_dungeon_no | u16 instance_dungeon_no_dup | u32 learn_skill
         | u32 item_groups[5] | u32 push_item_count | push_item_count x 12 bytes
         | u32 related_region_count | u16 related_regions[related_region_count]

That is Layout 2 (client 2726 on). Layout 1 (clients 1346 to 2717) stores
the item groups as u16. Nothing in the file names its layout, so it is read
with the first layout, in client order, whose rows end at the last byte.
`instancefieldrewardoffset.dbss` (u32 count, then u16 key, offset and size per
row) points 2 bytes into each row, at `instance_dungeon_no_dup`. Layouts in
docs/file-formats/dbss/instancefieldreward_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "instancefieldreward.dbss"
OFFSET_FILE = "instancefieldrewardoffset.dbss"
KEY_FIELD = "instance_dungeon_no"

ITEM_GROUP_COUNT = 5
_U32 = struct.Struct("<I")
_PUSH_ITEM = struct.Struct("<Iq")
_REGION = struct.Struct("<H")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row head. `number` is its Layout N in the doc."""

    number: int
    head: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 2726 widened item_groups from u16 to u32.
LAYOUTS = (
    RowLayout(2, struct.Struct(f"<HHI{ITEM_GROUP_COUNT}I"), (ClientRange(2726),)),
    RowLayout(1, struct.Struct(f"<HHI{ITEM_GROUP_COUNT}H"), (ClientRange(1346, 2717),)),
)


def _read_row(reader: RecordReader, layout: RowLayout) -> dict:
    key, key_dup, learn_skill, *item_groups = reader.unpack(layout.head)
    (push_item_count,) = reader.unpack(_U32)
    push_items = [list(reader.unpack(_PUSH_ITEM)) for _ in range(push_item_count)]
    (region_count,) = reader.unpack(_U32)
    regions = [reader.unpack(_REGION)[0] for _ in range(region_count)]
    return {
        KEY_FIELD: key,
        "instance_dungeon_no_dup": key_dup,
        "learn_skill": learn_skill,
        "item_groups": item_groups,
        "push_item_count": push_item_count,
        "push_items": push_items,
        "related_region_count": region_count,
        "related_regions": regions,
    }


def parse_instancefieldreward_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout (in client order)
    whose rows end at the last byte of the file.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_counted_records(data, lambda reader: _read_row(reader, layout), FILE_NAME),
    )


def parse_instancefieldrewardoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return parse_bare_offset_rows(data)
