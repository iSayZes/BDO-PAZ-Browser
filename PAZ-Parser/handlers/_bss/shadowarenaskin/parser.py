"""`shadowarenaskin.bss`: the Shadow Arena skins, a PABR table of one row.

    PABR | u32 row_count | rows | string table | u32 table_start | u32 0
    row: u16 skin_index, twice | u32 | string indexes | u8 class_type | u8 skin_type
         | u32 mesh_count | mesh_count x (u16 mesh_key | u32 equip_slot_count | u8 equip slots)
         | u32

Seven layouts add the string indexes, the skin type and the last u32 one after
the other. Clients 1774 to 2538 ship the table with no rows.
Full layout in docs/file-formats/bss/shadowarenaskin_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_values
from _common.pabr_strings import read_pabr_records, read_string_table, string_at
from _common.record_reader import RecordReader


FILE_NAME = "shadowarenaskin.bss"

_U8 = struct.Struct("<B")
_U16 = struct.Struct("<H")
_U32 = struct.Struct("<I")
_IMAGE_PATHS = ("skin_image_path_1", "skin_image_path_2", "skin_image_path_3")
_TWO_PATHS = _IMAGE_PATHS[:2]


@dataclass(frozen=True)
class SkinLayout:
    """One documented row. `number` is its Layout N in the doc.

    `texts` names the string indexes after `unknown_04`, which Layout 1 lacks too.
    """

    number: int
    clients: tuple[ClientRange, ...]
    texts: tuple[str, ...]
    has_skin_type: bool = False
    has_last_u32: bool = True


# Newest first. The newest one's range includes the clients with no rows.
LAYOUTS = (
    SkinLayout(7, (ClientRange(1426, 2538),), ("skin_name_kr", "skin_story_kr", *_IMAGE_PATHS), has_skin_type=True),
    SkinLayout(6, (ClientRange(1409, 1421),), ("skin_name_kr", "skin_story_kr", *_IMAGE_PATHS)),
    SkinLayout(5, (ClientRange(1386, 1405),), ("skin_name_kr", *_IMAGE_PATHS)),
    SkinLayout(4, (ClientRange(1366, 1381),), ("skin_name_kr", *_TWO_PATHS)),
    SkinLayout(3, (ClientRange(1364, 1364),), ("skin_name_kr", *_TWO_PATHS), has_last_u32=False),
    SkinLayout(2, (ClientRange(1355, 1363),), _TWO_PATHS, has_last_u32=False),
    SkinLayout(1, (ClientRange(1346, 1351),), (), has_last_u32=False),
)


def _read_mesh(reader: RecordReader) -> dict:
    (mesh_key,) = reader.unpack(_U16)
    return {"mesh_key": mesh_key, "equip_slots": read_counted_values(reader, _U8, "equip_slot")}


def _read_row(reader: RecordReader, layout: SkinLayout, strings: list[str]) -> dict:
    (skin_index,) = reader.unpack(_U16)
    (skin_index_dup,) = reader.unpack(_U16)
    record: dict = {"skin_index": skin_index, "skin_index_dup": skin_index_dup}
    if layout.texts:
        (record["unknown_04"],) = reader.unpack(_U32)
    for name in layout.texts:
        (index,) = reader.unpack(_U32)
        record[name] = string_at(strings, index)
    (record["class_type"],) = reader.unpack(_U8)
    if layout.has_skin_type:
        (record["skin_type"],) = reader.unpack(_U8)
    (mesh_count,) = reader.unpack(_U32)
    record["meshes"] = [_read_mesh(reader) for _ in range(mesh_count)]
    if layout.has_last_u32:
        (record["unknown_after_meshes"],) = reader.unpack(_U32)
    return record


def parse_shadowarenaskin_records(data: bytes) -> list[dict]:
    """Every row, read with the first layout, in client order, whose rows end at the string table.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    strings = read_string_table(data)
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_pabr_records(data, lambda reader: _read_row(reader, layout, strings), FILE_NAME),
    )
