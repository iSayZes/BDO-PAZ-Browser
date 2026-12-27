"""`letter.bss`: the letter window an item opens (text key, background, alignment).

    PABR | u32 row_count | row_count x row | string table
    | u32 table_start | u32 0
    row: u32 item_key | u32 main_desc_string_index | u32 texture_path_index
         | u8 is_center_alignment

Both string indexes point into the PABR string table at the end of the
file. Layout 1 (clients 1524 to 1685) has no `is_center_alignment`, which is
None there. The files of clients 1504 to 1519 have no rows, so both layouts
read them. Layouts in docs/file-formats/bss/letter_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import fixed_row_offsets, read_string_table, string_at


FILE_NAME = "letter.bss"
KEY_FIELD = "item_key"


@dataclass(frozen=True)
class LetterLayout:
    """One documented row. `number` is its Layout N in the doc."""

    number: int
    # item_key and the two string indexes, then is_center_alignment where the row has it.
    row: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    LetterLayout(2, struct.Struct("<IIIB"), (ClientRange(1504, 1519), ClientRange(1690))),
    LetterLayout(1, struct.Struct("<III"), (ClientRange(1524, 1685),)),
)


def _read_rows(data: bytes, layout: LetterLayout) -> list[dict]:
    starts = fixed_row_offsets(data, layout.row.size, FILE_NAME)
    strings = read_string_table(data)
    records = []
    for start in starts:
        item_key, desc_index, texture_index, *alignment = layout.row.unpack_from(data, start)
        records.append(
            {
                KEY_FIELD: item_key,
                "main_desc_string_index": desc_index,
                "main_desc_string_key": string_at(strings, desc_index),
                "texture_path_index": texture_index,
                "texture_path": string_at(strings, texture_index),
                "is_center_alignment": alignment[0] if alignment else None,
            }
        )
    return records


def parse_letter_records(data: bytes) -> list[dict]:
    """Every row in file order, with its two strings read from the string table,
    read with the first layout, in client order, that fits.

    Raises ValueError on a bad magic, a string that runs past the string table,
    or when under no layout the rows end where it starts.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))
