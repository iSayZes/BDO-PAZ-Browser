"""`skillclasstypelist.bss`: one row per non-guild skill.

    PABR | u32 skill_count | skill_count x Row | string table
    | u32 table_start | u32 0
    Row (Layout 2, client 1267 on): u32 skill_key | u64 class_mask
    Row (Layout 1, clients 1226 to 1261): u32 skill_key | u8[32] class flags

The keys are the level 1 keys of `publicskill.bss` and `privateskill.bss`
together. The client tests bit `n` of `class_mask` for class type `n` before
it gives a class an item or production skill; the export sets every class
bit on every row. Layout 1 stores one byte per class type, read here into the
same bit mask, as in `privateskill.bss`. Layouts in
docs/file-formats/bss/skillclasstypelist_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _bss.privateskill.parser import class_flags_mask
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import fixed_row_offsets


FILE_NAME = "skillclasstypelist.bss"


@dataclass(frozen=True)
class RowLayout:
    """One documented Row. `number` is its Layout N in the doc."""

    number: int
    # skill_key and the class set, a u64 mask or one byte per class type.
    row: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    RowLayout(2, struct.Struct("<IQ"), (ClientRange(1267),)),
    RowLayout(1, struct.Struct("<I32s"), (ClientRange(1226, 1261),)),
)


def _read_rows(data: bytes, layout: RowLayout) -> list[dict]:
    rows = (layout.row.unpack_from(data, pos) for pos in fixed_row_offsets(data, layout.row.size, FILE_NAME))
    return [
        {"skill_key": skill_key, "class_mask": class_flags_mask(stored) if isinstance(stored, bytes) else stored}
        for skill_key, stored in rows
    ]


def parse_skillclasstypelist_rows(data: bytes) -> list[dict]:
    """Every row in file order, as `skill_key` and `class_mask`,
    read with the first layout, in client order, that fits.

    Raises ValueError on a bad PABR magic, or when under no layout the rows end
    where the string table starts.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))
