"""`plantworker.bss`: the workers with their stats, icon, next grade and garden exchanges.

    PABR | u32 count | count x row | string table | u32 table_start | u32 0
    row: worker_id | next_worker_id | u16 unknown_04 | lop_exchange_key
         | pest_control_exchange_key | u32 move_speed | u32 stamina | u32 luck
         | u8 unknown_1a | u32 icon_index | bytes unknown_1f | u32 base_work_speed
         | bytes unknown_173 | u8 worker_species

`icon_index` indexes the string table. That is Layout 8 (client 3561 on), whose
worker IDs are u32. The older layouts narrow a field or shorten the unknown
blocks, and Layout 4 (clients 805 to 2138) has no `worker_species`. Layouts 1 to
3 (clients 435 to 794) have no PABR frame: a u32 count, then rows that hold
their icon path as text. The unknown fields are skipped. Layouts in
docs/file-formats/bss/plantworker_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_strings import fixed_row_offsets, read_string_table
from _common.record_reader import RecordReader


FILE_NAME = "plantworker.bss"

# The fields every row stores, in file order. The icon and worker_species differ by layout.
_FIELDS = (
    "worker_id", "next_worker_id", "lop_exchange_key", "pest_control_exchange_key",
    "move_speed", "stamina", "luck", "base_work_speed",
)
# Where the icon index sits in a table row's values: after luck.
_ICON_INDEX_AT = 7


@dataclass(frozen=True)
class RowLayout:
    """One documented Worker Record shape. `number` is its Layout N in the doc.

    The structs skip the unknown fields and the worker ID copy.
    """

    number: int
    # A PABR row, or the part of an inline-icon row before the icon path.
    row: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]
    # Layouts 1 to 3: the part of the row after the icon path.
    after_icon: struct.Struct | None = None


# Newest first. Client 3561 widened the worker IDs, 2726 the exchange keys,
# 2215 lengthened both unknown blocks, 2142 added worker_species.
LAYOUTS = (
    RowLayout(8, struct.Struct("<II2xIIIIIxI336xI540xB"), (ClientRange(3561),)),
    RowLayout(7, struct.Struct("<HH2xIIIIIxI336xI540xB"), (ClientRange(2726, 3537),)),
    RowLayout(6, struct.Struct("<HH2xHHIIIxI336xI540xB"), (ClientRange(2215, 2717),)),
    RowLayout(5, struct.Struct("<HH2xHHIIIxI256xI420xB"), (ClientRange(2142, 2207),)),
    RowLayout(4, struct.Struct("<HH2xHHIIIxI256xI420x"), (ClientRange(805, 2138),)),
    RowLayout(3, struct.Struct("<HH2xHHIIIx"), (ClientRange(526, 794),), struct.Struct("<256xI420x")),
    RowLayout(2, struct.Struct("<H2xH2xHHIIIx"), (ClientRange(478, 521),), struct.Struct("<256xI420x")),
    RowLayout(1, struct.Struct("<H2xH2xHHIIIx256xI272x"), (ClientRange(435, 472),), struct.Struct("<148x")),
)


def parse_plantworker_records(data: bytes) -> list[dict]:
    """Every worker in file order, read with the first layout, in client
    order, whose rows end where the string table starts, or on Layouts 1 to 3
    where the file does.

    `icon_index` is None on Layouts 1 to 3, `worker_species` on Layouts 1 to 4.
    Raises ValueError on an icon index past the string table, or when no layout
    fits.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))


def _read_rows(data: bytes, layout: RowLayout) -> list[dict]:
    after_icon = layout.after_icon
    if after_icon is None:
        return _read_table_rows(data, layout.row)
    rows = read_counted_records(data, lambda reader: _read_inline_row(reader, layout.row, after_icon), FILE_NAME)
    return [{"slot": slot, **row} for slot, row in enumerate(rows)]


def _read_table_rows(data: bytes, row: struct.Struct) -> list[dict]:
    offsets = fixed_row_offsets(data, row.size, FILE_NAME)
    icon_paths = [path.rstrip("\x00") for path in read_string_table(data)]
    return [{"slot": slot, **_table_row(row.unpack_from(data, pos), icon_paths)} for slot, pos in enumerate(offsets)]


def _table_row(values: tuple[int, ...], icon_paths: list[str]) -> dict:
    icon_index = values[_ICON_INDEX_AT]
    if icon_index >= len(icon_paths):
        raise ValueError(f"{FILE_NAME} worker {values[0]} points at icon {icon_index}, past the string table")
    base_work_speed, *species = values[_ICON_INDEX_AT + 1 :]
    return {
        **dict(zip(_FIELDS, (*values[:_ICON_INDEX_AT], base_work_speed), strict=True)),
        "icon_index": icon_index,
        "icon_path": icon_paths[icon_index],
        "worker_species": species[0] if species else None,
    }


def _read_inline_row(reader: RecordReader, before_icon: struct.Struct, after_icon: struct.Struct) -> dict:
    head = reader.unpack(before_icon)
    icon_path = reader.text(wide=False)
    return {
        **dict(zip(_FIELDS, (*head, *reader.unpack(after_icon)), strict=True)),
        "icon_index": None,
        "icon_path": icon_path,
        "worker_species": None,
    }
