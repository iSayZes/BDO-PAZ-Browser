"""`deliverer.bss`: the wagons and ships that carry the Transport (delivery) window's goods.

    PABR | u32 row_count | row_count x row | string table
    | u32 table_start | u32 0
    row: u32 character_key | u32 character_key_dup | u32 delivery_route
         | u32 load_age | i64 fee | u32 object_file_index
         | u32[20] waypoint_name_indexes | u8 deliverer_type | u8 unknown_69

The object file and waypoint names are indexes into the PABR string table
at the end of the file. An unused waypoint slot points at an empty string.
That is the 110-byte row of Layout 3 (client 3561 on). The older layouts store
the two keys as u16. Layout 2 (clients 2429 to 3537) rows are 106 bytes. Layout 1 (clients 805
to 2421) rows are 104 bytes and end after the waypoints, so `deliverer_type`
and `unknown_69` read as None. Nothing in the file names its layout, so it is
read with the first layout, in client order, whose rows end where the string
table starts. Layouts in docs/file-formats/bss/deliverer_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import fixed_row_offsets, read_string_table, string_at


FILE_NAME = "deliverer.bss"
KEY_FIELD = "character_key"
WAYPOINT_SLOTS = 20

_HEAD_FIELDS = (KEY_FIELD, "character_key_dup", "delivery_route", "load_age", "fee", "object_file_index")
_TAIL_FIELDS = ("deliverer_type", "unknown_69")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 3561 widened the keys, client 2429 added deliverer_type and unknown_69.
LAYOUTS = (
    RowLayout(3, struct.Struct(f"<IIIIqI{WAYPOINT_SLOTS}IBB"), (ClientRange(WIDE_KEY_CLIENT),)),
    RowLayout(2, struct.Struct(f"<HHIIqI{WAYPOINT_SLOTS}IBB"), (ClientRange(2429, LAST_NARROW_KEY_CLIENT),)),
    RowLayout(1, struct.Struct(f"<HHIIqI{WAYPOINT_SLOTS}I"), (ClientRange(805, 2421),)),
)


def parse_deliverer_records(data: bytes) -> list[dict]:
    """Every row in file order, with its strings read from the string table,
    read with the first layout (in client order) whose rows end where the
    string table starts.

    Raises ValueError, naming where each layout broke, when none fits, and
    on a bad magic or a string that runs past the table.
    """
    strings = read_string_table(data)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, strings, layout))


def _read_rows(data: bytes, strings: list[str], layout: RowLayout) -> list[dict]:
    head_size = len(_HEAD_FIELDS)
    records = []
    for start in fixed_row_offsets(data, layout.row.size, FILE_NAME):
        values = layout.row.unpack_from(data, start)
        head = dict(zip(_HEAD_FIELDS, values[:head_size]))
        waypoint_indexes = list(values[head_size : head_size + WAYPOINT_SLOTS])
        tail = values[head_size + WAYPOINT_SLOTS :]
        records.append(
            {
                **head,
                "object_file": string_at(strings, head["object_file_index"]),
                "waypoint_name_indexes": waypoint_indexes,
                # Unused slots point at an empty string. The names keep slot order.
                "waypoint_names": [name for name in (string_at(strings, index) for index in waypoint_indexes) if name],
                **dict.fromkeys(_TAIL_FIELDS),
                **dict(zip(_TAIL_FIELDS, tail)),
            }
        )
    return records
