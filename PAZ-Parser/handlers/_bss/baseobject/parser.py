"""`baseobject.bss`: the numeric part of each placeable object, by character ID.

    PABR | u32 row_count | row_count x Row | String Table (empty)
    | u32 string_table_start | u32 0
    Row: character_id | u8 armor_material | u8 object_kind | u8 installation_type
    | f32[4][4] parent_world_tm | f32[4][4] child_world_tm | i32 household_index
    | u8 is_collision | u8 is_siege_tent | u8 unknown_8b
    | u32 layer_count | u32 unknown_90 | layer_count x Hull Layer
    | unknown_layers_00 | u8 x6 place flags
    Hull Layer: u32 hull_count | hull_count x (u32 face_count | face_count x Face)

`character_id` and `unknown_layers_00` are u32 from client 3561 on (Layout 6) and
u16 before it. A face is 68 bytes with three points from client 3537 on (Layouts
6 and 5) and 140 bytes with nine points before it. Layout 3 (clients 1333 to
1759) is Layout 4 (clients 1762 to 3483) without `unknown_8b`, Layout 2 (clients
1316 to 1329) also has no place flags, and Layout 1 (clients 1267 to 1313) also
no hull layers and no `unknown_layers_00`. A field its layout does not have is
None. A file is read with the first layout, in client order, whose rows end where the
string table starts. The faces (3.9 MB of the 4.7 MB on client 3483) are skipped
by their counts; a record keeps the hull and face totals. Full layouts in
docs/file-formats/bss/baseobject_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, check_rows_end, checked_string_table_start


FILE_NAME = "baseobject.bss"
KEY_FIELD = "character_id"
PLACE_FLAG_FIELDS = (
    "is_inside",
    "is_outside",
    "is_floor",
    "is_wall",
    "is_on_the_table",
    "is_carpet",
)

_COUNT_OFFSET = 4
# The fields after the transforms, with their struct codes.
_HEAD_END_CODES = {
    "household_index": "i",
    "is_collision": "B",
    "is_siege_tent": "B",
    "unknown_8b": "B",
    "layer_count": "I",
    "unknown_90": "I",
}
_LAYER_FIELDS = ("layer_count", "unknown_90", "unknown_layers_00")
_TAIL_FIELDS = ("unknown_layers_00", *PLACE_FLAG_FIELDS)
_MATRIX_SIZE = 16
_MATRIX_ROWS = 4
_U32 = struct.Struct("<I")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row and Face size. `number` is its Layout N in the doc."""

    number: int
    # character_id to unknown_90, and the fields of it after the transforms
    head: struct.Struct
    head_end_fields: tuple[str, ...]
    # unknown_layers_00 and the place flags
    tail: struct.Struct
    tail_fields: tuple[str, ...]
    face_size: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


def _row_layout(
    number: int, key: str, face_size: int, clients: ClientRange, missing: tuple[str, ...] = ()
) -> RowLayout:
    """A layout whose two character keys are of the struct code `key`, without the `missing` fields."""
    head_end_fields = tuple(field for field in _HEAD_END_CODES if field not in missing)
    tail_fields = tuple(field for field in _TAIL_FIELDS if field not in missing)
    head_end = "".join(_HEAD_END_CODES[field] for field in head_end_fields)
    tail = "".join("B" if field in PLACE_FLAG_FIELDS else key for field in tail_fields)
    return RowLayout(
        number,
        struct.Struct(f"<{key}BBB16f16f{head_end}"),
        head_end_fields,
        struct.Struct(f"<{tail}"),
        tail_fields,
        face_size,
        (clients,),
    )


# Newest first. Client 3561 widened the two character keys. Client 3537 keeps
# three of the nine points of a face.
LAYOUTS = (
    _row_layout(6, "I", 68, ClientRange(3561)),
    _row_layout(5, "H", 68, ClientRange(3537, 3537)),
    _row_layout(4, "H", 140, ClientRange(1762, 3483)),
    _row_layout(3, "H", 140, ClientRange(1333, 1759), missing=("unknown_8b",)),
    _row_layout(2, "H", 140, ClientRange(1316, 1329), missing=("unknown_8b", *PLACE_FLAG_FIELDS)),
    _row_layout(1, "H", 140, ClientRange(1267, 1313), missing=("unknown_8b", *PLACE_FLAG_FIELDS, *_LAYER_FIELDS)),
)


def _matrix(values: tuple[float, ...]) -> list[list[float]]:
    """Sixteen floats as four rows of four."""
    return [list(values[row * _MATRIX_ROWS : (row + 1) * _MATRIX_ROWS]) for row in range(_MATRIX_ROWS)]


class _Cursor:
    """Reads one row after another and fails before it reads past `end`."""

    def __init__(self, data: bytes, pos: int, end: int) -> None:
        self.data, self.pos, self.end = data, pos, end

    def take(self, fmt: struct.Struct, label: str) -> tuple:
        self.skip(fmt.size, label)
        return fmt.unpack_from(self.data, self.pos - fmt.size)

    def skip(self, size: int, label: str) -> None:
        if self.pos + size > self.end:
            raise ValueError(f"{label} runs past the rows at 0x{self.pos:X}")
        self.pos += size


def _skip_layers(
    cursor: _Cursor, layer_count: int | None, face_size: int, label: str
) -> tuple[int | None, int | None]:
    """Walk the hull layers and return (hull total, face total), both None for a row without a layer count."""
    if layer_count is None:
        return None, None
    hulls = faces = 0
    for _ in range(layer_count):
        (hull_count,) = cursor.take(_U32, label)
        hulls += hull_count
        for _ in range(hull_count):
            (face_count,) = cursor.take(_U32, label)
            cursor.skip(face_count * face_size, label)
            faces += face_count
    return hulls, faces


def _read_row(cursor: _Cursor, index: int, layout: RowLayout) -> dict:
    label = f"{FILE_NAME} row {index}"
    head = cursor.take(layout.head, label)
    character_id, armor_material, object_kind, installation_type = head[:4]
    matrices = head[4 : 4 + 2 * _MATRIX_SIZE]
    head_end = dict(zip(layout.head_end_fields, head[4 + 2 * _MATRIX_SIZE :], strict=True))
    hull_count, face_count = _skip_layers(cursor, head_end.get("layer_count"), layout.face_size, label)
    tail = dict(zip(layout.tail_fields, cursor.take(layout.tail, label), strict=True))
    return {
        KEY_FIELD: character_id,
        "armor_material": armor_material,
        "object_kind": object_kind,
        "installation_type": installation_type,
        "parent_world_tm": _matrix(matrices[:_MATRIX_SIZE]),
        "child_world_tm": _matrix(matrices[_MATRIX_SIZE:]),
        **dict.fromkeys(_HEAD_END_CODES),
        **head_end,
        "hull_count": hull_count,
        "face_count": face_count,
        **dict.fromkeys(_TAIL_FIELDS),
        **tail,
    }


def _parse_with(data: bytes, end: int, layout: RowLayout) -> list[dict]:
    (row_count,) = _U32.unpack_from(data, _COUNT_OFFSET)
    cursor = _Cursor(data, HEADER_SIZE, end)
    records = [_read_row(cursor, index, layout) for index in range(row_count)]
    check_rows_end(data, cursor.pos, f"{FILE_NAME} rows")
    return records


def parse_baseobject_records(data: bytes) -> list[dict]:
    """Every row in file order.

    Raises ValueError on a bad magic or trailer, or when under no layout the
    rows stay inside the string table and end where it starts.
    """
    end = checked_string_table_start(data, FILE_NAME)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_with(data, end, layout))
