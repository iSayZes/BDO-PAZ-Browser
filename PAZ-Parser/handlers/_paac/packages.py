"""Packages, actions and elements of an action chart, as record dicts.

Field names are the doc's (docs/file-formats/other/actionchart_paac.md):
Package, Action, Element and Element Record. Blocks are kept as hex text so
the records stay JSON-serializable.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from .element_fields import action_data_fields, element_link_fields, element_parameter_fields
from .events import skip_condition_set
from .layouts import ChartLayout, ItemList
from .reader import ChartReader

_STRINGS_AFTER_ANIMATION = 11
_PACKAGE_TAIL = 60
_PACKAGE_NAMES = 10


@dataclass(frozen=True)
class Package:
    package_hash: int
    package_path: str
    actions: list[dict]


def _rows(reader: ChartReader, fmt: str) -> list[list[int]]:
    """A u64 count, then that many rows of `fmt` reads (`H` u16, `I` u32, `i` i32)."""
    readers = {"H": reader.u16, "I": reader.u32, "i": reader.i32}
    return [[readers[kind]() for kind in fmt] for _ in range(reader.count())]


def _rows_a(reader: ChartReader, layout: ChartLayout) -> list[list[int | None]]:
    """The Action Rows A. Their u32 is None on the layouts without one."""
    if layout.action_row_a_u32:
        return [[*row] for row in _rows(reader, "HHI")]
    return [[*row, None] for row in _rows(reader, "HH")]


def _values(reader: ChartReader, kind: str) -> list[int]:
    """A u64 count, then that many values of one `struct` kind (`H`, `I` or `i`)."""
    count = reader.count()
    return list(struct.unpack(f"<{count}{kind}", reader.raw(struct.calcsize(kind) * count)))


def _element_record(reader: ChartReader, layout: ChartLayout) -> dict:
    record: dict = {"unknown_str_ref_00": reader.string(), "unknown_str_ref_04": reader.string()}
    skip_condition_set(reader)
    if layout.record_set_u32:
        record["unknown_set_00"] = reader.u32()
    record["values"] = list(reader.raw(reader.u8()))
    return record


def _items(reader: ChartReader, layout: ChartLayout, items: ItemList) -> list[dict]:
    """A count, then that many items of the list."""
    count = reader.short_count() if layout.has_wide_item_counts else reader.u16()
    rows = [items.item.unpack(reader.raw(items.item.size)) for _ in range(count)]
    return [{items.value_field: value, "start_frame": start, "end_frame": end} for value, start, end in rows]


def _element_values_34(reader: ChartReader, layout: ChartLayout) -> dict:
    """The u32 and the strings between an Element's names and its records.

    A layout with one string has it at `0x34`, one with two has them at `0x38`.
    """
    value = reader.u32() if layout.element_u32_34 else None
    strings = [reader.string() for _ in range(layout.element_string_count)]
    if len(strings) == 1:
        return {"unknown_34": strings[0]}
    return {"unknown_34": value, "unknown_str_refs_38": strings or None}


def read_element(reader: ChartReader, layout: ChartLayout) -> dict:
    element: dict = {
        "action_name": reader.string(),
        "animation": reader.string(),
        "unknown_str_refs_08": [reader.string() for _ in range(_STRINGS_AFTER_ANIMATION)],
    }
    element.update(_element_values_34(reader, layout))
    element["records"] = [_element_record(reader, layout) for _ in range(reader.count())]
    for items in layout.element_items:
        element[items.field] = _items(reader, layout, items)
    start = reader.pos
    parameters = reader.block()
    if layout.is_parameter_shape_fixed and not any(table.fits(parameters) for table in layout.parameters):
        raise ValueError(f"{len(parameters)}-byte element parameters at 0x{start:X} have no shape of the layout")
    element["unknown_parameters"] = parameters.hex()
    element.update(element_parameter_fields(parameters, layout.parameters))
    return element


def _read_action(reader: ChartReader, layout: ChartLayout) -> dict:
    action: dict = {"action_hash": reader.u32()}
    action["transition_indexes"] = _values(reader, "i")
    action["unknown_second_values"] = _values(reader, "I")
    action["unknown_third_values"] = _values(reader, "H")
    action["unknown_fourth_rows"] = _rows_a(reader, layout)
    action["unknown_fifth_rows"] = _rows(reader, "HH")
    action["unknown_sixth_rows"] = _rows(reader, "iHHIIHHH")
    action["unknown_sixth_rows_00"] = reader.u32()
    action["unknown_sixth_rows_04"] = reader.u32()
    first_data = reader.block()
    action["unknown_first_data"] = first_data.hex()
    action["unknown_first_data_00"] = reader.u16()
    second_data = reader.block()
    action["unknown_second_data"] = second_data.hex()
    action.update(action_data_fields(first_data))
    action.update(element_link_fields(second_data, layout.element_link_size))
    return action


def _skip_package_tables(reader: ChartReader) -> None:
    for _ in range(reader.count()):
        reader.raw(4)
        reader.raw(16 * reader.count())
    reader.raw(8 * reader.count())
    for _ in range(reader.count()):
        reader.raw(4 * reader.count())
        reader.raw(10 * reader.count())
        reader.raw(4)


def read_package(reader: ChartReader, layout: ChartLayout) -> Package:
    package_hash = reader.u32()
    flag_a, flag_b = reader.u8(), reader.u8()
    package_path = reader.string()
    reader.raw(4 * _PACKAGE_NAMES)
    reader.raw(2 + layout.package_header_u8_count + 4)
    _skip_package_tables(reader)
    with_element = not (flag_a and flag_b)
    actions = []
    for _ in range(reader.count()):
        action = _read_action(reader, layout)
        if with_element:
            action["element"] = read_element(reader, layout)
        actions.append(action)
    reader.raw(_PACKAGE_TAIL)
    return Package(package_hash, package_path, actions)
