"""`characterfunction.dbss` records, located through `characterfunctionoffset.dbss`.

The data file opens with a u32 record count. Each offset row points just past an
inline copy of the character ID, a u32 from client 3561 on and a u16 before
it. The record there is the head, the
function slots and the tail of one layout in `layout.py`, read in order:

    u8[4] head | 40 x (name, condition, slot fields) | tail

Nothing in the file names its layout. Every record must end exactly at its
row's size, so the file is read with the first layout, in client order, whose
records all fit. Full layout in docs/file-formats/dbss/characterfunction_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Mapping
from dataclasses import dataclass
from types import MappingProxyType

from _common.client_versions import parse_with_layouts
from _common.pabr_offset import PabrOffsetRow
from _common.record_reader import RecordReader
from .layout import HEAD_FIELDS, ITEM_GROUP_FIELDS, LAYOUTS, FieldSpec, FunctionLayout, SlotSpec

FieldValue = int | tuple[int, ...]

FILE_NAME = "characterfunction.dbss"

_U8 = struct.Struct("<B")
_U16 = struct.Struct("<H")
_U32 = struct.Struct("<I")
_FIXED = {"u8": _U8, "u16": _U16, "u32": _U32}


@dataclass(frozen=True)
class FunctionSlot:
    key: str
    loc_index: int | None
    name: str
    condition: str
    fields: Mapping[str, FieldValue]


@dataclass(frozen=True)
class CharacterFunctionRecord:
    character_id: int
    head: Mapping[str, FieldValue]
    slots: tuple[FunctionSlot, ...]
    tail: Mapping[str, FieldValue]

    def slot(self, key: str) -> FunctionSlot:
        return next(slot for slot in self.slots if slot.key == key)

    @property
    def managed_node_keys(self) -> tuple[int, ...]:
        """Nodes this character manages (`exploration.bss` manager)."""
        return self._node_keys("managed_node_keys")

    @property
    def town_node_keys(self) -> tuple[int, ...]:
        """Town nodes this character represents (`exploration.bss` representative)."""
        return self._node_keys("town_node_keys")

    @property
    def vehicle_types(self) -> tuple[int, ...]:
        """`CppEnums.VehicleType` values the stable takes, as stored; one can repeat."""
        return self._list_field("stable", "vehicle_types")

    def head_value(self, field: str) -> int:
        """A head byte (`shop_type`, `trade_group_type`, `is_smuggle_shop`, `servant_type`)."""
        value = self.head[field]
        return value if isinstance(value, int) else 0

    @property
    def item_groups(self) -> dict[str, int]:
        """`itemmaingroup.bss` group IDs by field name, 0 for none, in slot order."""
        return {field: self._int_field(slot, field) for slot, field in ITEM_GROUP_FIELDS}

    def _node_keys(self, field: str) -> tuple[int, ...]:
        return self._list_field("node_management", field)

    def _list_field(self, slot: str, field: str) -> tuple[int, ...]:
        values = self.slot(slot).fields[field]
        return values if isinstance(values, tuple) else ()

    def _int_field(self, slot: str, field: str) -> int:
        value = self.slot(slot).fields[field]
        return value if isinstance(value, int) else 0


def parse_characterfunction_records(
    data: bytes,
    rows: list[PabrOffsetRow],
) -> list[CharacterFunctionRecord]:
    """Parse every record, in offset-table order, with the first layout (in
    client order) that reads every record to exactly its size.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: [_parse_record(data, row, layout) for row in rows],
    )


def _parse_record(data: bytes, row: PabrOffsetRow, layout: FunctionLayout) -> CharacterFunctionRecord:
    label = f"character {row.entry_id}"
    inline = struct.Struct(f"<{layout.id_code}")
    if row.offset < inline.size or row.offset > len(data):
        raise ValueError(f"{label} starts outside {FILE_NAME}")
    (inline_id,) = inline.unpack_from(data, row.offset - inline.size)
    if inline_id != row.entry_id:
        raise ValueError(f"record at 0x{row.offset:X} holds character {inline_id}, not {row.entry_id}")

    reader = RecordReader(data, row.offset, row.offset + row.size, label)
    head = _read_fields(reader, HEAD_FIELDS)
    slots = tuple(_read_slot(reader, spec) for spec in layout.slots)
    tail = _read_fields(reader, layout.tail)
    if not reader.at_end():
        raise ValueError(f"{label} has {reader.remaining()} unread bytes")
    return CharacterFunctionRecord(row.entry_id, head, slots, tail)


def _read_slot(reader: RecordReader, spec: SlotSpec) -> FunctionSlot:
    first = reader.text(wide=True)
    second = reader.text(wide=True)
    name, condition = (second, first) if spec.condition_first else (first, second)
    return FunctionSlot(spec.key, spec.loc_index, name, condition, _read_fields(reader, spec.fields))


def _read_fields(reader: RecordReader, specs: tuple[FieldSpec, ...]) -> Mapping[str, FieldValue]:
    """Read `specs` in order."""
    return MappingProxyType({spec.name: _read_field(reader, spec) for spec in specs})


def _read_field(reader: RecordReader, spec: FieldSpec) -> FieldValue:
    if spec.kind in _FIXED:
        return reader.unpack(_FIXED[spec.kind])[0]
    item = _U8 if spec.kind == "u8[]" else _U32
    (count,) = reader.unpack(_U32)
    if count * item.size > reader.remaining():
        raise ValueError(f"{spec.name} holds {count:,} items, more than the record has left")
    return tuple(reader.unpack(item)[0] for _ in range(count))
