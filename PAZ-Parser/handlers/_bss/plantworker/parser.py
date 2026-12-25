"""`plantworker.bss`: the workers with their stats, icon and next grade.

    PABR | u32 count | count x row | string table | u32 table_start | u32 0
    row: worker_id | next_worker_id | u16 unknown_04 | grade_class | unknown_0a
         | u32 move_speed | u32 stamina | u32 luck | u8 unknown_1a | u32 icon_index
         | bytes unknown_1f | u32 base_work_speed | bytes unknown_173

`icon_index` indexes the string table. The worker IDs are u32 in Layout 3
(client 3561 on, a 916-byte row) and u16 in Layout 2 (clients 2726 to 3537,
912 bytes). Layout 1 (clients 805 to 2138, 707 bytes) also stores
`grade_class` and `unknown_0a` as u16 and has shorter unknown blocks. The two
unknown blocks are skipped. Layouts in docs/file-formats/bss/plantworker_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import fixed_row_offsets, read_string_table


FILE_NAME = "plantworker.bss"


@dataclass(frozen=True)
class RowLayout:
    """One documented Worker Record shape. `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first. Client 2726 widened grade_class and unknown_0a and both unknown blocks, client 3561 the worker IDs.
LAYOUTS = (
    RowLayout(3, struct.Struct("<IIHIIIIIBI336xI541x"), (ClientRange(3561),)),
    RowLayout(2, struct.Struct("<HHHIIIIIBI336xI541x"), (ClientRange(2726, 3537),)),
    RowLayout(1, struct.Struct("<HHHHHIIIBI256xI420x"), (ClientRange(805, 2138),)),
)


def parse_plantworker_records(data: bytes) -> list[dict]:
    """Every worker in file order, read with the first layout, in client
    order, whose rows end where the string table starts.

    Raises ValueError on a bad magic, an icon index past the string table, or
    when no layout fits.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout.row))


def _read_rows(data: bytes, row: struct.Struct) -> list[dict]:
    offsets = fixed_row_offsets(data, row.size, FILE_NAME)
    icon_paths = [path.rstrip("\x00") for path in read_string_table(data)]
    return [_read_row(slot, row.unpack_from(data, pos), icon_paths) for slot, pos in enumerate(offsets)]


def _read_row(slot: int, values: tuple[int, ...], icon_paths: list[str]) -> dict:
    (
        worker_id, next_worker_id, _unknown_04, grade_class, unknown_0a, move_speed,
        stamina, luck, _unknown_1a, icon_index, base_work_speed,
    ) = values
    if icon_index >= len(icon_paths):
        raise ValueError(f"{FILE_NAME} worker {worker_id} points at icon {icon_index}, past the string table")
    return {
        "slot": slot,
        "worker_id": worker_id,
        "next_worker_id": next_worker_id,
        "grade_class": grade_class,
        "unknown_0a": unknown_0a,
        "move_speed": move_speed,
        "stamina": stamina,
        "luck": luck,
        "icon_index": icon_index,
        "icon_path": icon_paths[icon_index],
        "base_work_speed": base_work_speed,
    }
