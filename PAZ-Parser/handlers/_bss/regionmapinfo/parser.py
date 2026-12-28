"""`regionmapinfo.bss`: one row per map bitmap (`RegionMap_Table`).

    PABR | u32 count | count x 25-byte row | string table | u32 string_table_start | u32 0

    row: u16 map_index | u8 map_type | u16 map_index_dup
         | i32 sector_start_x, sector_end_y, sector_end_x, sector_start_y
         | u32 image_path_ref

The rectangle is the 2016 `CRect` order (left, top, right, bottom); the
map's Y axis is world Z. `fieldinfo.bss` stores `map_index` in its
`*_map_index` fields. That is Layout 2 (client 805 on). Layout 1 (clients 435
to 794) is the row count and the rows without the PABR frame, and a row ends
with the image name as a str16. Clients 435 to 478 store the two Y edges in the
other order, so the lower one is always read as the start. Layouts in
docs/file-formats/bss/regionmapinfo_bss.md.
"""

from __future__ import annotations

import struct

from _common.client_versions import parse_with_layouts
from _common.pabr_frame import FrameLayout, frame_layouts, read_framed_records
from _common.pabr_strings import check_pabr, read_string_table, string_at
from _common.record_reader import RecordReader

FILE_NAME = "regionmapinfo.bss"
KEY_FIELD = "map_index"

LAYOUTS = frame_layouts(first_client=435)

# Everything before the image name.
_ROW_HEAD = struct.Struct("<HBHiiii")
_IMAGE_REF = struct.Struct("<I")


def _read_row(reader: RecordReader, strings: list[str] | None) -> dict:
    """One row. `strings` is the string table, None where the rows hold their image name as text."""
    offset = reader.pos
    map_index, map_type, map_index_dup, start_x, edge_y, end_x, other_edge_y = reader.unpack(_ROW_HEAD)
    if map_index_dup != map_index:
        raise ValueError(f"row at 0x{offset:X} repeats key {map_index} as {map_index_dup}")
    image_path = reader.text(wide=True) if strings is None else string_at(strings, reader.unpack(_IMAGE_REF)[0])
    return {
        KEY_FIELD: map_index,
        "map_type": map_type,
        "map_index_dup": map_index_dup,
        "sector_start_x": start_x,
        "sector_end_y": max(edge_y, other_edge_y),
        "sector_end_x": end_x,
        "sector_start_y": min(edge_y, other_edge_y),
        "image_path": image_path,
    }


def _read_rows(data: bytes, layout: FrameLayout) -> list[dict]:
    strings: list[str] | None = None
    if layout.is_pabr:
        check_pabr(data, FILE_NAME)
        strings = read_string_table(data)
    return read_framed_records(data, lambda reader: _read_row(reader, strings), FILE_NAME, layout.is_pabr)


def parse_regionmapinfo_records(data: bytes) -> list[dict]:
    """Every row in file order (not sorted), the image name resolved to text.

    Raises ValueError when under neither layout the rows end where the string
    table or the file does, or when a row's key copy differs from its key.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))


def map_images(data: bytes) -> dict[int, str]:
    """Map key -> image file name (`1` -> `RegionMap_New.bmp`)."""
    return {record[KEY_FIELD]: record["image_path"] for record in parse_regionmapinfo_records(data)}
