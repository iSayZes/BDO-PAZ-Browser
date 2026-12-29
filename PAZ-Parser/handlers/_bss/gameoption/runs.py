"""Reader for the option runs of `gameoption.bss`.

A run is the part of the record that holds the columns of one option sheet
(`BattleOption`, `EtcOption`, ...). Each field is one number, a fixed array, or
a counted array whose count is an earlier field of the same run. The field
lists are in `head_fields.py`, `run_fields.py`, `balance_fields.py`,
`localizing_fields.py`, `tail_fields.py`, `live_fields.py` and
`live_tail_fields.py`. The layout is in docs/file-formats/bss/gameoption_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.record_reader import RecordReader
from .zero_fields import ZERO_FIELDS


@dataclass(frozen=True)
class RunField:
    """One field of a run.

    `fmt` is the `struct` format of one element (`"Q"`, `"If"` for a pair,
    `"41s"` for a byte run). `count` is empty for a single element, a number
    for a fixed array, or the name of the earlier field that counts the
    elements. `list_fmt` is set when each element ends in a count, a u32 unless
    `list_count_fmt` says otherwise, and that many values of its own. `sheet`
    is empty for a column of the run's sheet.

    `kind` says what the value names: `item` (an item key), `items` (item
    keys), `item_counts` (pairs of an item key and a count), `string` (a
    string-table index), `strings` (several of them), `buffs` (buff keys packed
    as `key << 16 | 1`), `flag` (0 or 1), `count` (the count of a later field),
    or `groups` (the contents group lists, which `contents_groups.py` reads).
    """

    name: str
    fmt: str
    count: str = ""
    kind: str = ""
    list_fmt: str = ""
    sheet: str = ""
    list_count_fmt: str = "I"

    @property
    def is_unknown(self) -> bool:
        return self.name.startswith("unknown_")

    @property
    def is_shown(self) -> bool:
        """Named, and neither the count of the next field nor a contents group list."""
        return not self.is_unknown and self.kind not in ("count", "groups")


def counted(
    name: str, fmt: str, *, count_fmt: str = "I", kind: str = "", list_fmt: str = "", sheet: str = "",
) -> tuple[RunField, RunField]:
    """The count field `<name>_count` and the array it counts."""
    count = f"{name}_count"
    return (
        RunField(count, count_fmt, "", "count", sheet=sheet),
        RunField(name, fmt, count, kind, list_fmt, sheet),
    )


@dataclass(frozen=True)
class Run:
    """The fields of one sheet, in file order; `sheet` is empty for blocks no loader explains."""

    sheet: str
    fields: tuple[RunField, ...]


@dataclass(frozen=True)
class RunValue:
    """One field as read: its offset and size in the file, its sheet and its value.

    A single number is an int or a float, a byte run is bytes, an array is a
    tuple (of tuples for a pair format). An element with a list of its own is
    a tuple that ends in that list, or the list alone when it holds nothing else.
    """

    offset: int
    size: int
    sheet: str
    field: RunField
    value: int | float | bytes | tuple

    @property
    def is_shown(self) -> bool:
        """A shown field, unless it is one that has always been 0 and still is."""
        return self.field.is_shown and (self.field.name not in ZERO_FIELDS or _has_value(self.value))


def _has_value(value: int | float | bytes | tuple) -> bool:
    return any(map(_has_value, value)) if isinstance(value, tuple) else bool(value)


def read_run(reader: RecordReader, run: Run) -> list[RunValue]:
    """Every field of `run` from the reader's position. Raises ValueError past the record's end."""
    values: dict[str, int | float | bytes | tuple] = {}
    out: list[RunValue] = []
    for field in run.fields:
        offset = reader.pos
        value = _read_field(reader, field, values)
        values[field.name] = value
        out.append(RunValue(offset, reader.pos - offset, field.sheet or run.sheet, field, value))
    return out


def _read_field(reader: RecordReader, field: RunField, values: dict) -> int | float | bytes | tuple:
    if not field.count:
        return _read_element(reader, field)
    count = int(field.count) if field.count.isdigit() else values[field.count]
    if not isinstance(count, int) or count * struct.calcsize("<" + field.fmt) > reader.remaining():
        raise ValueError(f"`{field.name}` counts {count!r} elements, past the record at 0x{reader.pos:X}")
    if field.list_fmt:
        return tuple(_read_element(reader, field) for _ in range(count))
    element = struct.Struct("<" + field.fmt)
    (raw,) = reader.unpack(struct.Struct(f"{count * element.size}s"))
    return _elements(element, raw)


def _read_element(reader: RecordReader, field: RunField) -> int | float | bytes | tuple:
    unpacked = reader.unpack(struct.Struct("<" + field.fmt))
    if field.list_fmt:
        values = _read_list(reader, field)
        return (*unpacked, values) if unpacked else values
    return unpacked[0] if len(unpacked) == 1 else unpacked


def _read_list(reader: RecordReader, field: RunField) -> tuple:
    """The count and the values at the end of one element."""
    element = struct.Struct("<" + field.list_fmt)
    offset = reader.pos
    (count,) = reader.unpack(struct.Struct("<" + field.list_count_fmt))
    if count * element.size > reader.remaining():
        raise ValueError(f"a list of `{field.name}` counts {count} values, past the record at 0x{offset:X}")
    (raw,) = reader.unpack(struct.Struct(f"{count * element.size}s"))
    return _elements(element, raw)


def _elements(element: struct.Struct, raw: bytes) -> tuple:
    """The elements packed in `raw`: numbers, or tuples for a format of several values."""
    if not raw:
        return ()
    return tuple(values[0] if len(values) == 1 else values for values in element.iter_unpack(raw))
