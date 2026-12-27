"""`fieldboss.dbss`: the character IDs listed as field bosses, with their drop groups.

    u32 row_count | row_count x row
    row: key | u8 is_linked | character_id | i64 type_3_rank
         | u32 type_1_count | type_1_count x drop group
         | u32 type_0_count | type_0_count x drop group
         | u32 type_2_count | type_2_count x drop group
    drop group: u32 rank | drop_group_key

No `PABR` magic and no string table. That is Layout 5 (client 3561 on), where
every key is a u32. The older layouts, by client:

- Layout 4 (2726 to 3537): `key` and `character_id` are u16.
- Layout 3 (1636 to 2717): `drop_group_key` is a u16 too.
- Layout 2 (1346 to 1628): no `type_3_rank`.
- Layout 1 (1276 to 1341): no `key` either.

Nothing in the file names its layout, so it is read with the first layout, in
client order, whose rows end at the last byte. A field a layout lacks is None.
`fieldbossoffset.dbss` points at each row's first byte after the key.
Layouts in docs/file-formats/dbss/fieldboss_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records, read_counted_structs
from _common.record_reader import RecordReader


FILE_NAME = "fieldboss.dbss"
OFFSET_FILE = "fieldbossoffset.dbss"

_DROP_GROUP_FIELDS = ("rank", "drop_group_key")
# The sheet's Type of each drop group list, in file order.
_DROP_GROUP_TYPES = (1, 0, 2)


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # The fields before the first drop group list.
    head: struct.Struct
    head_fields: tuple[str, ...]
    drop_group: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


_UNKEYED_HEAD = ("is_linked", "character_id")
_KEYED_HEAD = ("key", *_UNKEYED_HEAD)
_FULL_HEAD = (*_KEYED_HEAD, "type_3_rank")

# Newest first.
LAYOUTS = (
    RowLayout(5, struct.Struct("<IBIq"), _FULL_HEAD, struct.Struct("<II"), (ClientRange(3561),)),
    RowLayout(4, struct.Struct("<HBHq"), _FULL_HEAD, struct.Struct("<II"), (ClientRange(2726, 3537),)),
    RowLayout(3, struct.Struct("<HBHq"), _FULL_HEAD, struct.Struct("<IH"), (ClientRange(1636, 2717),)),
    RowLayout(2, struct.Struct("<HBH"), _KEYED_HEAD, struct.Struct("<IH"), (ClientRange(1346, 1628),)),
    RowLayout(1, struct.Struct("<BH"), _UNKEYED_HEAD, struct.Struct("<IH"), (ClientRange(1276, 1341),)),
)


def _read_row(reader: RecordReader, layout: RowLayout) -> dict:
    head = dict(zip(layout.head_fields, reader.unpack(layout.head), strict=True))
    drop_groups = {
        f"type_{kind}_drop_groups": read_counted_structs(
            reader, layout.drop_group, _DROP_GROUP_FIELDS, f"{FILE_NAME} type {kind} drop group"
        )
        for kind in _DROP_GROUP_TYPES
    }
    return {**dict.fromkeys(_FULL_HEAD), **head, **drop_groups}


def parse_fieldboss_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout (in client order)
    whose rows end at the last byte of the file.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(
        LAYOUTS, FILE_NAME, lambda layout: read_counted_records(data, lambda reader: _read_row(reader, layout), FILE_NAME)
    )
