"""`instancespawninfo.bss`: the private monster zones of the Personal Field window.

    u32 count | count x Row
    Row: u16 key | i32 max_x | i32 max_z | i32 min_x | i32 min_z | u16 unknown_12
         | f32 x | f32 y | f32 z | f32 radius | str16 area_name_kr
         | f32 offense_point | u16 unknown_area_name_kr_04 | u32 enter_item_key
         | u32 unknown_area_name_kr_0a | u32 unknown_area_name_kr_0e | u8 enter_type
         | u32 unknown_item_key | u8 unknown_area_name_kr_17

The box is in world units, the centre and radius in centimetres. That is Layout 7
(client 3435 on). Layouts 3 to 6 have the recommended AP as a Korean text
(`offense_text_kr`) in place of `offense_point`, and each older layout ends its
row earlier. Layout 2 ends after `radius`, Layout 1 after `unknown_12`. A field its layout does not have is
None. Layouts in docs/file-formats/bss/instancespawninfo_bss.md.
"""

from __future__ import annotations

import re
import struct
from dataclasses import dataclass
from typing import Any

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.record_reader import RecordReader


FILE_NAME = "instancespawninfo.bss"

_HEAD = struct.Struct("<H4iH4f")
_HEAD_FIELDS = ("key", "max_x", "max_z", "min_x", "min_z", "unknown_12", "x", "y", "z", "radius")
# Layout 1 stores the first six of `_HEAD_FIELDS`, up to `unknown_12`.
_HEAD_LAYOUT_1 = struct.Struct("<H4iH")
_OFFENSE_POINT = struct.Struct("<f")
_TAIL_FIELDS = (
    "unknown_area_name_kr_04",
    "enter_item_key",
    "unknown_area_name_kr_0a",
    "unknown_area_name_kr_0e",
    "enter_type",
    "unknown_item_key",
    "unknown_area_name_kr_17",
)
# The AP at the end of `offense_text_kr`, as in "추천 공격력 340".
_OFFENSE_IN_TEXT = re.compile(r"(\d+)\s*$")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # The first of `_TAIL_FIELDS`, as many as the layout has.
    tail: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    head: struct.Struct = _HEAD
    has_area_name: bool = True
    is_offense_text: bool = True


# Newest first.
LAYOUTS = (
    RowLayout(7, struct.Struct("<HIIIBIB"), (ClientRange(3435),), is_offense_text=False),
    RowLayout(6, struct.Struct("<HIIIBIB"), (ClientRange(3125, 3426),)),
    RowLayout(5, struct.Struct("<HIIIB"), (ClientRange(3002, 3118),)),
    RowLayout(4, struct.Struct("<H"), (ClientRange(2134, 2995),)),
    RowLayout(3, struct.Struct("<"), (ClientRange(1881, 2130),)),
    RowLayout(2, struct.Struct("<"), (ClientRange(1854, 1871),), has_area_name=False),
    RowLayout(1, struct.Struct("<"), (ClientRange(1846, 1846),), head=_HEAD_LAYOUT_1, has_area_name=False),
)


def parse_instancespawninfo_records(data: bytes) -> list[dict]:
    """Every row in file order. Raises ValueError when no layout ends its rows at the last byte."""
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_counted_records(data, lambda reader: _read_row(reader, layout), FILE_NAME),
    )


def _read_row(reader: RecordReader, layout: RowLayout) -> dict:
    # Older layouts have fewer head and tail fields.
    head: dict[str, Any] = dict(zip(_HEAD_FIELDS, reader.unpack(layout.head), strict=False))
    area_name = reader.text(wide=True) if layout.has_area_name else None
    offense = _read_offense(reader, layout) if layout.has_area_name else _offense(None, None)
    tail = dict(zip(_TAIL_FIELDS, reader.unpack(layout.tail), strict=False))
    return {**dict.fromkeys(_HEAD_FIELDS), **head, "area_name_kr": area_name, **offense, **dict.fromkeys(_TAIL_FIELDS), **tail}


def _read_offense(reader: RecordReader, layout: RowLayout) -> dict[str, Any]:
    if not layout.is_offense_text:
        (point,) = reader.unpack(_OFFENSE_POINT)
        return _offense(point, None)
    text = reader.text(wide=True)
    match = _OFFENSE_IN_TEXT.search(text)
    return _offense(float(match[1]) if match else None, text)


def _offense(point: float | None, text: str | None) -> dict[str, Any]:
    return {"offense_point": point, "offense_text_kr": text}
