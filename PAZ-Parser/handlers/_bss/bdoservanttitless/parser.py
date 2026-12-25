"""`bdoservanttitless.bss`: the breed title (Base Coat) of each horse.

    PABR | u32 record_count | record_count x Row | String Table
    | u32 string_table_start | u32 0
    Row (Layout 4, 8 bytes):  u32 character_id | u32 title_name
    Row (Layout 3, 6 bytes):  u16 character_id | u32 title_name
    Row (Layout 2, 10 bytes): u16 character_id | u32 title_name | u32 contents_option
    Row (Layout 1, 12 bytes): u16 character_id | u16 character_id_dup | u32 title_name
                              | u32 contents_option

`title_name` indexes the string table (`품종 1번` to `품종 24번`). Client 2468
drops `character_id_dup` (Layout 2), client 3537 `contents_option` (Layout
3), and client 3561 widens `character_id` to a u32 (Layout 4).
A file is read with the first layout, in client order, whose rows end where
the string table starts. Full layout in
docs/file-formats/bss/bdoservanttitless_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import fixed_row_offsets, read_string_table, string_at


FILE_NAME = "bdoservanttitless.bss"
# The Layout 2 field client 3537 dropped.
CONTENTS_OPTION = "contents_option"


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    # The row repeats character_id after it (Layout 1).
    has_id_dup: bool = False
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    RowLayout(4, struct.Struct("<II"), clients=(ClientRange(3561),)),
    RowLayout(3, struct.Struct("<HI"), clients=(ClientRange(3537, 3537),)),
    RowLayout(2, struct.Struct("<HII"), clients=(ClientRange(2468, 3483),)),
    RowLayout(1, struct.Struct("<HHII"), has_id_dup=True, clients=(ClientRange(1762, 2460),)),
)
assert [layout.row.size for layout in LAYOUTS] == [8, 6, 10, 12]


def _layout_offsets(data: bytes) -> tuple[RowLayout, range]:
    """The first layout, in client order, whose rows end where the string table starts."""
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: (layout, fixed_row_offsets(data, layout.row.size, FILE_NAME)),
    )


def parse_bdoservanttitless_records(data: bytes) -> list[dict]:
    """Every row in file order, with its title text.

    A record of Layout 3 or 4 has no `contents_option` key: the row stores no
    such field. Raises ValueError on a missing magic, when no layout's rows end
    where the string table starts, on a Layout 1 `character_id_dup` that
    differs from its `character_id`, or on a string table that runs past the
    trailer.
    """
    layout, offsets = _layout_offsets(data)
    strings = read_string_table(data)
    records = []
    for pos in offsets:
        character_id, *values = layout.row.unpack_from(data, pos)
        if layout.has_id_dup:
            character_id_dup, *values = values
            if character_id_dup != character_id:
                raise ValueError(
                    f"{FILE_NAME} row at 0x{pos:X} repeats character {character_id_dup}, expected {character_id}"
                )
        title_name, *rest = values
        records.append(
            {
                "character_id": character_id,
                "title_name": title_name,
                "title_kr": string_at(strings, title_name),
                **({CONTENTS_OPTION: rest[0]} if rest else {}),
            }
        )
    return records
