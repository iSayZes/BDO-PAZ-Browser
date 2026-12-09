"""`bdoservanttitless.bss`: the breed title (Base Coat) of each horse.

    PABR | u32 record_count | record_count x Row | String Table
    | u32 string_table_start | u32 0
    Row (Layout 3, 6 bytes):  u16 character_id | u32 title_name
    Row (Layout 2, 10 bytes): u16 character_id | u32 title_name | u32 contents_option

`title_name` indexes the string table (`품종 1번` to `품종 24번`). Client 3537
drops `contents_option` (Layout 3); a file is read with the first layout, in
client order, whose rows end where the string table starts. Full layout in
docs/file-formats/bss/bdoservanttitless_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, client_order
from _common.pabr_strings import fixed_row_offsets, read_string_table, string_at


FILE_NAME = "bdoservanttitless.bss"
# The Layout 2 field client 3537 dropped.
CONTENTS_OPTION = "contents_option"


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape; `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs); they only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Layout 1 (clients 1762 to 2460, a 12-byte row) is not read.
LAYOUTS = (
    RowLayout(3, struct.Struct("<HI"), (ClientRange(3537),)),
    RowLayout(2, struct.Struct("<HII"), (ClientRange(2468, 3483),)),
)
assert [layout.row.size for layout in LAYOUTS] == [6, 10]


def _layout_offsets(data: bytes) -> tuple[RowLayout, range]:
    """The first layout, in client order, whose rows end where the string table starts."""
    breaks: list[str] = []
    for layout in client_order(LAYOUTS, lambda layout: layout.clients):
        try:
            return layout, fixed_row_offsets(data, layout.row.size, FILE_NAME)
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
    raise ValueError(f"{FILE_NAME} fits no known layout ({'; '.join(breaks)})")


def parse_bdoservanttitless_records(data: bytes) -> list[dict]:
    """Every row in file order, with its title text.

    A Layout 3 record has no `contents_option` key: the row stores no such
    field. Raises ValueError on a missing magic, when no layout's rows end
    where the string table starts, or on a string table that runs past the
    trailer.
    """
    layout, offsets = _layout_offsets(data)
    strings = read_string_table(data)
    records = []
    for pos in offsets:
        character_id, title_name, *rest = layout.row.unpack_from(data, pos)
        records.append(
            {
                "character_id": character_id,
                "title_name": title_name,
                "title_kr": string_at(strings, title_name),
                **({CONTENTS_OPTION: rest[0]} if rest else {}),
            }
        )
    return records
