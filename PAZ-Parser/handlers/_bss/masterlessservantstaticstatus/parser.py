"""`masterlessservantstaticstatus.bss`: the Traveler's Horse rows.

    PABR | u32 record_count | record_count x Row | empty String Table
    | u32 string_table_start | u32 0
    Row: u32 probability_sum | u32 action_index | u32 probability | character_id

`character_id` is a u32 in Layout 2 (client 3561 on) and a u16 in Layout 1.
`probability_sum` is the running sum of `probability`, up to 1,000,000. Layouts in
docs/file-formats/bss/masterlessservantstaticstatus_bss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.pabr_strings import fixed_row_offsets


FILE_NAME = "masterlessservantstaticstatus.bss"

LAYOUTS = character_key_layouts(2, first_client=1991)


def parse_masterlessservantstaticstatus_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout, in client order,
    whose rows end where the string table starts.

    Raises ValueError on a missing magic or when neither layout fits.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, struct.Struct(f"<III{layout.code}")))


def _read_rows(data: bytes, row: struct.Struct) -> list[dict]:
    records: list[dict] = []
    for pos in fixed_row_offsets(data, row.size, FILE_NAME):
        probability_sum, action_index, probability, character_id = row.unpack_from(data, pos)
        records.append(
            {
                "character_id": character_id,
                "probability_sum": probability_sum,
                "action_index": action_index,
                "probability": probability,
            }
        )
    return records
