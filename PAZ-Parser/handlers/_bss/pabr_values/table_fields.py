"""Field and layout builders that the table modules of client-range tables share."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import replace

from _common.character import character_name
from _common.class_type import class_name
from _common.client_versions import ClientRange
from _common.item_key import item_name_tagged
from .layout import Framing, NameLookup, RowCount, TextRef, ValueField, ValueTable
from .shadowarena_names import action_text, float_text


Fields = tuple[ValueField, ...]


def number(name: str, fmt: str, column: str, display: Callable[[int], str] | None = None) -> ValueField:
    return ValueField(name, fmt, column, display=display)


def f32(name: str, column: str) -> ValueField:
    return ValueField(name, "f", column, display=float_text)


def action(name: str, column: str) -> ValueField:
    """The `ascii_key_hash` of an action name."""
    return ValueField(name, "I", column, display=action_text)


def character(name: str, column: str) -> ValueField:
    """A u16 character key and its LOC type 6 name, stored as `<role>_character_name`."""
    name_field = name.replace("character_key", "character_name")
    return ValueField(name, "H", f"{column}Id", NameLookup(name_field, column, character_name))


def item(name: str, column: str) -> ValueField:
    """A u32 item key `<role>_item_key` or `item_key` and its LOC name, stored as `<role>_item_name`."""
    lookup = NameLookup(name.replace("item_key", "item_name"), column, item_name_tagged, is_tagged=True)
    return ValueField(name, "I", f"{column}Id", lookup)


CLASS_TYPE = ValueField("class_type", "B", "classType", NameLookup("class_name", "playerClass", class_name))


def text(name: str, column: str) -> ValueField:
    """A string-table index `<name>_ref`; the record keeps its string as `<name>`."""
    return ValueField(f"{name}_ref", "I", text=TextRef(name, column))


def with_layouts(
    file_name: str,
    layouts: tuple[tuple[Fields, ClientRange], ...],
    rows: RowCount = RowCount.ONE,
    count_key: str = "count",
    framing: Framing = Framing.PABR,
) -> ValueTable:
    """The table of `layouts`, newest first, each its fields and the clients it reads."""
    newest, *older = (
        ValueTable(file_name, fields, rows, framing, count_key, clients=(clients,)) for fields, clients in layouts
    )
    return replace(newest, older_layouts=tuple(older))
