"""`mansionlandinfo.bss`: the rentable manors, one fixed row per manor land.

    PABR | u32 count | count x row | string table | u32 table_start | u32 0
    row: u32 land_character_key | u32 building_character_key | u16 need_point
         | u16 region_key | i32[3] sector_start | i32[3] sector_end
         | i32[3] unknown_20 | i32[3] unknown_2c
         | u16 condition_quest_chain_id | u16 condition_quest_id | i64 day_pay
         | f32 unknown_44 | f32 unknown_48 | f32 unknown_4c
         | u8 unknown_50 | f32[3] unknown_51

That is the 97-byte row of Layout 6 (client 3561 on). Layout 5 (clients 1602
to 1731 and 2644 to 3537) holds both character keys as u16, 93 bytes, and so do
the older layouts. They end earlier: Layout 4 (clients 2602 to 2637) after
`unknown_50`, 81 bytes, Layout 3 (clients 2189 to 2601) there too without
`unknown_48`, 77 bytes, Layout 2 (clients 2171 to 2183) after `unknown_4c`,
also without `unknown_48`, 76 bytes, and Layout 1 (clients 1737 to 2163) after
`day_pay`, 68 bytes. A file is read with the first layout, in client order,
whose rows end where the
string table starts. Full layouts in docs/file-formats/bss/mansionlandinfo_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import whole_float
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import fixed_row_offsets


FILE_NAME = "mansionlandinfo.bss"

# land, building, need_point, region_key, sector_start, sector_end, unknown_20,
# unknown_2c, condition_quest_chain_id, condition_quest_id, day_pay
_HEAD = "<IIHH3i3i3i3iHHq"
_HEAD_U16_KEYS = "<HHHH3i3i3i3iHHq"
_HEAD_VALUES = 19
# The fields after day_pay, in file order. Layouts 6 and 5 store all of them, the
# older ones some or none. unknown_50 is a u8, unknown_51 an f32[3].
_TAIL_FIELDS = ("unknown_44", "unknown_48", "unknown_4c", "unknown_50", "unknown_51")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    # The fields after day_pay this layout stores, in file order.
    tail: tuple[str, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. The clients 1602 to 1731 files hold no row, so every layout fits them.
LAYOUTS = (
    RowLayout(6, struct.Struct(_HEAD + "fffB3f"), _TAIL_FIELDS, (ClientRange(3561),)),
    RowLayout(
        5, struct.Struct(_HEAD_U16_KEYS + "fffB3f"), _TAIL_FIELDS, (ClientRange(1602, 1731), ClientRange(2644, 3537))
    ),
    RowLayout(4, struct.Struct(_HEAD_U16_KEYS + "fffB"), _TAIL_FIELDS[:-1], (ClientRange(2602, 2637),)),
    RowLayout(
        3, struct.Struct(_HEAD_U16_KEYS + "ffB"), ("unknown_44", "unknown_4c", "unknown_50"), (ClientRange(2189, 2601),)
    ),
    RowLayout(2, struct.Struct(_HEAD_U16_KEYS + "ff"), ("unknown_44", "unknown_4c"), (ClientRange(2171, 2183),)),
    RowLayout(1, struct.Struct(_HEAD_U16_KEYS), (), (ClientRange(1737, 2163),)),
)
assert [layout.row.size for layout in LAYOUTS] == [97, 93, 81, 77, 76, 68]


def _floats(values: tuple[float, ...]) -> list[float | int]:
    return [whole_float(value) for value in values]


def _tail(layout: RowLayout, values: tuple) -> dict:
    """The fields after day_pay, None where the layout does not store them."""
    stored: dict = {}
    position = _HEAD_VALUES
    for field in layout.tail:
        if field == "unknown_51":
            stored[field] = _floats(values[position : position + 3])
            position += 3
        elif field == "unknown_50":
            stored[field] = values[position]
            position += 1
        else:
            stored[field] = whole_float(values[position])
            position += 1
    return {field: stored.get(field) for field in _TAIL_FIELDS}


def _record(layout: RowLayout, values: tuple) -> dict:
    land, building, need_point, region_key = values[0:4]
    sector_start, sector_end, unknown_20, unknown_2c = (list(values[i : i + 3]) for i in range(4, 16, 3))
    quest_chain_id, quest_id, day_pay = values[16:_HEAD_VALUES]
    return {
        "land_character_key": land,
        "building_character_key": building,
        "need_point": need_point,
        "region_key": region_key,
        "sector_start": sector_start,
        "sector_end": sector_end,
        "unknown_20": unknown_20,
        "unknown_2c": unknown_2c,
        "condition_quest_chain_id": quest_chain_id,
        "condition_quest_id": quest_id,
        "day_pay": day_pay,
        **_tail(layout, values),
    }


def _layout_offsets(data: bytes) -> tuple[RowLayout, range]:
    """The first layout, in client order, whose rows end where the string table starts."""
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: (layout, fixed_row_offsets(data, layout.row.size, FILE_NAME)),
    )


def parse_mansionlandinfo_records(data: bytes) -> list[dict]:
    """Every manor land row in file order.

    Raises ValueError on a bad magic, or when no layout's rows end where the
    string table starts: then the row size has changed and every field is suspect.
    """
    layout, offsets = _layout_offsets(data)
    return [_record(layout, layout.row.unpack_from(data, offset)) for offset in offsets]
