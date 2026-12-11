"""`charactertrigger.bss`: the trigger objects, characters that run a trigger script.

    PABR | u32 row_count | row_count x Row | String Table
    | u32 table_start | u32 0
    Row: u16 character_key | u8 trigger_type | u32 trigger_script_class_name_index
         | u8 not_delete_far_from_self

`trigger_script_class_name_index` points into the string table. That is the
8-byte row of Layout 2 (clients 822 to 927 and 963 on). Layout 1 (clients
814 and 938 to 955) rows are 7 bytes and end before
`not_delete_far_from_self`, which then reads as None. Nothing in the file
names its layout, so it is read with the first layout, in client order,
whose rows end where the string table starts. The live client ships the file
with no rows. Layouts in docs/file-formats/bss/charactertrigger_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import fixed_row_offsets, read_string_table, string_at


FILE_NAME = "charactertrigger.bss"
KEY_FIELD = "character_key"

_FIELDS = (KEY_FIELD, "trigger_type", "trigger_script_class_name_index", "not_delete_far_from_self")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # The fields it unpacks, in file order: the first ones of `_FIELDS`.
    row: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 963 added not_delete_far_from_self. Clients 822 to 927
# ship the file with no rows, which both layouts read.
LAYOUTS = (
    RowLayout(2, struct.Struct("<HBIB"), (ClientRange(822, 927), ClientRange(963))),
    RowLayout(1, struct.Struct("<HBI"), (ClientRange(814, 814), ClientRange(938, 955))),
)


def parse_charactertrigger_records(data: bytes) -> list[dict]:
    """Every row in file order, with its script class name read from the
    string table, read with the first layout (in client order) whose rows
    end where the string table starts.

    Raises ValueError, naming where each layout broke, when none fits, and
    on a bad magic or a string that runs past the table.
    """
    strings = read_string_table(data)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, strings, layout))


def _read_rows(data: bytes, strings: list[str], layout: RowLayout) -> list[dict]:
    records = []
    for start in fixed_row_offsets(data, layout.row.size, FILE_NAME):
        row = {**dict.fromkeys(_FIELDS), **dict(zip(_FIELDS, layout.row.unpack_from(data, start)))}
        script = string_at(strings, row["trigger_script_class_name_index"])
        records.append({**row, "trigger_script_class_name": script})
    return records
