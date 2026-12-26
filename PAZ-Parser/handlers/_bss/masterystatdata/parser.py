"""Life skill mastery tables: `fishingstatdata.bss`, `cookingstatdata.bss`,
`huntingstatdata.bss`, `alchemystatdata.bss`, `sailstatdata.bss`,
`trainingstatdata.bss`, `collectingstatdata.bss` and `manufacturingstat.bss`.

    PABR | group ... | u32 0 (empty string table)
    | u32 string_table_start | u32 0
    group = u32 count | count x row
    row = f32 mastery | fields of the file's MasteryTable
        | u32 values, as many as the last field says (sailstatdata.bss)

The first six files hold one group. The gathering and processing tables
hold one group per type, numbered from 0, until the string table; some
groups are empty. Clients 946 to 2717 store three Alchemy fields as u16
(Layout 1). Nothing in the file names its layout, so it is read with the
first row shape, in client order, whose rows end at the string table. Full
layout in docs/file-formats/bss/masterystatdata_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Iterator

from _common.binary import u32
from _common.client_versions import parse_with_layouts
from _common.pabr_strings import (
    HEADER_SIZE,
    check_pabr,
    check_rows_end,
    checked_string_table_start,
    fixed_row_offsets,
    string_table_start,
)
from _common.record_reader import RecordReader
from .spec import MasteryTable, RowLayout

# The u32 row count in front of each group.
_GROUP_HEADER_SIZE = 4
# The PABR magic; the first group's count follows it.
_MAGIC_SIZE = HEADER_SIZE - _GROUP_HEADER_SIZE


def _group_row_offsets(data: bytes, row_size: int, file_name: str) -> Iterator[tuple[int, int]]:
    """`(group index, row start)` for every row of a file with row groups.

    Raises ValueError on a bad magic or when the groups do not end where the
    string table starts.
    """
    check_pabr(data, file_name)
    table_start = string_table_start(data)
    pos = _MAGIC_SIZE
    group = 0
    while pos + _GROUP_HEADER_SIZE <= table_start:
        rows_start = pos + _GROUP_HEADER_SIZE
        pos = rows_start + u32(data, pos) * row_size
        if pos > table_start:
            break
        for row_start in range(rows_start, pos, row_size):
            yield group, row_start
        group += 1
    check_rows_end(data, pos, f"{file_name} row groups")


def _read_counted_rows(data: bytes, spec: MasteryTable, row: struct.Struct) -> list[dict]:
    """The rows of a single-group file whose rows end in a counted u32 list.

    Raises ValueError when a row lists more values than `spec` names, or the
    rows do not end where the string table starts.
    """
    end = checked_string_table_start(data, spec.file_name)
    reader = RecordReader(data, HEADER_SIZE, end, spec.file_name)
    records: list[dict] = []
    for _ in range(u32(data, _MAGIC_SIZE)):
        mastery, *fields = reader.unpack(row)
        count = fields[-1]
        if count > len(spec.counted_fields):
            raise ValueError(f"{spec.file_name} row lists {count:,} values, more than {len(spec.counted_fields)}")
        values = reader.unpack(struct.Struct(f"<{count}I"))
        records.append({
            "mastery": mastery,
            **dict(zip(spec.fields, fields, strict=True)),
            **dict.fromkeys(spec.counted_fields),
            **dict(zip(spec.counted_fields, values)),
        })
    check_rows_end(data, reader.pos, f"{spec.file_name} rows")
    return records


def _row_offsets(data: bytes, spec: MasteryTable, row_size: int) -> list[tuple[int | None, int]]:
    """`(group index or None, row start)` for every row in file order.

    Raises ValueError like `parse_mastery_records()`.
    """
    if spec.sub_types is None:
        return [(None, row_start) for row_start in fixed_row_offsets(data, row_size, spec.file_name)]
    return list(_group_row_offsets(data, row_size, spec.file_name))


def parse_mastery_records(data: bytes, spec: MasteryTable) -> list[dict]:
    """Every row in file order; rows of a grouped file carry their `sub_type`.

    Raises ValueError on a missing magic or, naming where each layout broke,
    when no row shape ends where the trailer says the string table starts.
    """
    return parse_with_layouts(spec.layouts, spec.file_name, lambda layout: _read_records(data, spec, layout))


def _read_records(data: bytes, spec: MasteryTable, layout: RowLayout) -> list[dict]:
    row = layout.row
    if spec.counted_fields:
        return _read_counted_rows(data, spec, row)
    records: list[dict] = []
    for sub_type, pos in _row_offsets(data, spec, row.size):
        mastery, *values = row.unpack_from(data, pos)
        group = {} if sub_type is None else {"sub_type": sub_type}
        record = {**group, "mastery": mastery, **dict(zip(spec.fields, values, strict=True))}
        if spec.derive is not None:
            record = {**record, **spec.derive(record)}
        records.append(record)
    return records
