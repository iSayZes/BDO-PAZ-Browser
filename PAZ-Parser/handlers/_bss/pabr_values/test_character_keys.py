"""The tables of `with_narrow_keys`: u32 character keys from client 3561 on, u16 before."""

from __future__ import annotations

import struct
from itertools import pairwise

import pytest

from _common.character_key import WIDE_KEY_CLIENT
from tests.table_builders import pabr_file
from .fields import CHARACTER_KEY, with_narrow_keys
from .layout import RowCount, ValueField, ValueTable
from .parser import parse_value_table
from .tables import VALUE_TABLES


# (table, its u32 layout, its u16 layout). A later client can have added a layout over the u32 one.
_WIDE_KEY_LAYOUTS = tuple(
    (table, wide, narrow)
    for table in VALUE_TABLES
    for wide, narrow in pairwise(table.layouts)
    if any(span.first == WIDE_KEY_CLIENT for span in wide.clients)
)
_ROW_COUNT = 2
# The first field's value. Two u16 keys of this size read as one u32 are over `CHARACTER_KEY_LIMIT`.
_FIRST_VALUE = 100


def _packed(field: ValueField, value: int) -> bytes:
    """`field` with every number `value`, a counted list with one entry. A string index is 0."""
    zeros = struct.unpack("<" + field.fmt, bytes(struct.calcsize("<" + field.fmt)))
    filled = struct.pack("<" + field.fmt, *(0 if field.text is not None else value for _ in zeros))
    if field.is_counted_list:
        return struct.pack("<" + field.count_fmt, 1) + filled
    return filled * (field.fixed_count or 1)


def _file(layout: ValueTable) -> bytes:
    """A file of `layout` whose fields count up from `_FIRST_VALUE`."""
    row = b"".join(_packed(field, value) for value, field in enumerate(layout.fields, _FIRST_VALUE))
    if layout.rows is RowCount.ONE:
        return pabr_file(row, ("a",))
    head = b"".join(_packed(field, value) for value, field in enumerate(layout.head, _FIRST_VALUE))
    count = struct.pack("<I", _ROW_COUNT) if layout.rows is RowCount.COUNTED else b""
    return pabr_file(head + count + row * _ROW_COUNT, ("a",))


@pytest.mark.parametrize(
    ("table", "wide", "narrow"), _WIDE_KEY_LAYOUTS, ids=[table.file_name for table, _, _ in _WIDE_KEY_LAYOUTS]
)
def test_both_key_widths_read_the_same_rows(table: ValueTable, wide: ValueTable, narrow: ValueTable) -> None:
    wide_file, narrow_file = _file(wide), _file(narrow)
    assert len(wide_file) > len(narrow_file)
    records = parse_value_table(wide_file, table)
    assert len(records) == (1 if table.rows is RowCount.ONE else _ROW_COUNT)
    assert parse_value_table(narrow_file, table) == records


def test_only_a_u32_field_of_the_table_can_be_narrowed() -> None:
    table = ValueTable("a.bss", (CHARACTER_KEY, ValueField("small", "H")))
    with pytest.raises(ValueError, match="no field other"):
        with_narrow_keys(table, 1, "other")
    with pytest.raises(ValueError, match="small is no u32 key"):
        with_narrow_keys(table, 1, "small")
