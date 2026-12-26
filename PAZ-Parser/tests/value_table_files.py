"""Files of a value table (`_bss/pabr_values/layout.py`), built for the tables the live client no longer ships."""

from __future__ import annotations

import struct

from _bss.pabr_values.layout import Framing, RowCount, ValueField, ValueTable


BUILT_ROWS = 2
_LIST_ENTRIES = 1
_U32 = struct.Struct("<I")


def _field_bytes(field: ValueField, value: int) -> bytes:
    """`value` in every number of a field. A counted list gets one entry."""
    entry_values = len(struct.unpack("<" + field.fmt, bytes(struct.calcsize("<" + field.fmt))))
    entry = struct.pack("<" + field.fmt, *[value] * entry_values)
    if field.is_counted_list:
        return _U32.pack(_LIST_ENTRIES) + entry * _LIST_ENTRIES
    return entry * (field.fixed_count or 1)


def value_table_file(
    value_table: ValueTable, values: dict[str, int] | None = None, strings: tuple[str, ...] = ("a", "b")
) -> bytes:
    """A file of one layout, `BUILT_ROWS` rows for a counted one, with every value 1 or its value in `values`."""
    row = b"".join(_field_bytes(field, (values or {}).get(field.name, 1)) for field in value_table.fields)
    body = _U32.pack(BUILT_ROWS) + row * BUILT_ROWS if value_table.rows is RowCount.COUNTED else row
    if value_table.framing is Framing.BARE:
        return body
    table = _U32.pack(len(strings)) + b"".join(
        b"\x01" + _U32.pack(len(text) * 2) + text.encode("utf-16-le") for text in strings
    )
    head = b"PABR" + body
    return head + table + _U32.pack(len(head)) + _U32.pack(0)
