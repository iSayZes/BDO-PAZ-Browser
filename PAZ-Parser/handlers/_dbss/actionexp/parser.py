"""`actionexp.dbss`: action EXP rows per class type and level.

The main file holds one block per class type, with no block count:

    blocks to the end of the file: u32 level_count | level_count x (u32 key_prefix | row)

Layout 2 (client 2171 on) has 85-byte rows:

    u8 class_type | u32 level | bytes[80] unknown_05

Layout 1 (clients 1346 to 2163) has 77-byte rows with nine i64 EXP values
after `level`. Every row's `data_size` in the offset file names the row size,
so the file is read with the first layout, in client order, whose size matches.

`key_prefix` repeats the row's level. `actionexpoffset.dbss` has the same
block shape with 12-byte [u32 level][u32 offset][u32 size] rows. Its block
index is the class type and each offset points past the row's key_prefix.
Full layout in docs/file-formats/dbss/actionexp_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts


FILE_NAME = "actionexp.dbss"
_U32 = struct.Struct("<I")
_OFFSET_ROW = struct.Struct("<III")
# The Layout 1 EXP values in file order, the members of the 2016 `gc::ActionExpStaticStatus`.
_EXP_FIELDS = (
    "quest_exp",
    "collect_exp",
    "manufacture_exp",
    "alchemy_exp",
    "fishing_exp",
    "horse_taming_exp",
    "study_exp",
    "trade_exp",
    "farming_exp",
)


@dataclass(frozen=True)
class RowLayout:
    """One documented Level Row. `number` is its Layout N in the doc."""

    number: int
    # u8 class_type | u32 level | the values named by `fields`
    row: struct.Struct
    fields: tuple[str, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 2171 grew the row from nine i64 EXP values to 80 bytes.
LAYOUTS = (
    RowLayout(2, struct.Struct("<BI80s"), ("unknown_05",), (ClientRange(2171),)),
    RowLayout(1, struct.Struct(f"<BI{len(_EXP_FIELDS)}q"), _EXP_FIELDS, (ClientRange(1346, 2163),)),
)
assert [layout.row.size for layout in LAYOUTS] == [85, 77]


def parse_actionexpoffset_records(data: bytes) -> list[dict]:
    """Every offset row, with the class type taken from its block index.

    Raises ValueError when a block runs past the end of the file.
    """
    records: list[dict] = []
    cursor = 0
    class_type = 0
    while cursor < len(data):
        if cursor + _U32.size > len(data):
            raise ValueError(f"actionexpoffset block {class_type} header exceeds file size")
        (level_count,) = _U32.unpack_from(data, cursor)
        cursor += _U32.size
        if cursor + level_count * _OFFSET_ROW.size > len(data):
            raise ValueError(f"actionexpoffset block {class_type} rows exceed file size")
        for _ in range(level_count):
            level, data_offset, data_size = _OFFSET_ROW.unpack_from(data, cursor)
            cursor += _OFFSET_ROW.size
            records.append({
                "class_type": class_type,
                "level": level,
                "data_offset": data_offset,
                "data_size": data_size,
            })
        class_type += 1
    return records


def _level_record(data: bytes, offset_row: dict, layout: RowLayout) -> dict:
    data_offset = offset_row["data_offset"]
    data_size = offset_row["data_size"]
    label = f"class type {offset_row['class_type']} level {offset_row['level']}"
    if data_size != layout.row.size:
        raise ValueError(f"{label}: row size {data_size}, expected {layout.row.size}")
    if data_offset < _U32.size or data_offset + data_size > len(data):
        raise ValueError(f"{label}: row lies outside the file")

    (key_prefix,) = _U32.unpack_from(data, data_offset - _U32.size)
    class_type, level, *values = layout.row.unpack_from(data, data_offset)
    if (class_type, level) != (offset_row["class_type"], offset_row["level"]):
        raise ValueError(f"{label}: row holds class type {class_type} level {level}")
    if key_prefix != level:
        raise ValueError(f"{label}: key prefix {key_prefix} differs from the row's level")
    return {
        "class_type": class_type,
        "level": level,
        **{name: value.hex() if isinstance(value, bytes) else value for name, value in zip(layout.fields, values, strict=True)},
    }


def parse_actionexp_records(data: bytes, offset_data: bytes) -> list[dict]:
    """Every level row the offset companion points at, in its order, read with
    the first layout (in client order) whose row size every offset row names.

    Raises ValueError, naming where each layout broke, when no layout fits: a
    row lies outside the file, has another size, or holds another class type,
    level or key prefix than the offset row that points at it.
    """
    offset_rows = parse_actionexpoffset_records(offset_data)
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: [_level_record(data, row, layout) for row in offset_rows],
    )
