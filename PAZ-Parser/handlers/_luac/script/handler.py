"""`.luac` preview handler: one row per function of a script and per table of constants it fills.

A function row lists what its own code uses; a table row the constants
stored in its fields, which is how `global_define_cpp_enum.luac` defines the
`CppEnums` values. Nothing is decompiled.
"""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _bss.stringtable.parser import GAME_SHEET
from _bss.stringtable.text import ui_hash_text
from _common.html import Column, e, text_list_cell
from _common.lang import load_handler_strings
from _common.row_table import RowTableHandler
from _common.string_hash import key_hash
from ..chunk import Function, parse_luac
from .analysis import FunctionUse, function_uses, key_name

_LANG_DIR = Path(__file__).parent / "lang"
_KIND_FUNCTION = "function"
_KIND_TABLE = "table"
_EMPTY = "-"
_MAX_SHOWN = 12


class LuaScriptHandler(RowTableHandler):
    file_name = "the script"
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["name"], sort_key="name"),
            Column(labels["kind"], sort_key="kind"),
            Column(labels["line"], "num", sort_key="line_start"),
            Column(labels["parameters"]),
            Column(labels["calls"]),
            Column(labels["methods"]),
            Column(labels["enums"]),
            Column(labels["locKeys"]),
            Column(labels["strings"]),
            Column(labels["numbers"]),
            Column(labels["values"]),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return [record for use in function_uses(parse_luac(data)) for record in _records(use)]

    def cells(self, record: dict) -> list[str]:
        kinds = load_handler_strings(self.lang, self.lang_dir)["kinds"]
        loc_keys = [f"{key} ({text})" if text else key for key, text in zip(record["loc_keys"], record["loc_texts"])]
        return [
            e(record["name"]),
            e(kinds[record["kind"]]),
            _EMPTY if record["line_start"] is None else e(record["line_start"]),
            *(
                text_list_cell(values, _MAX_SHOWN) or _EMPTY
                for values in (
                    record["parameters"], record["calls"], record["methods"], record["enums"], loc_keys,
                    record["strings"], record["numbers"], record["values"],
                )
            ),
        ]


def _records(use: FunctionUse) -> list[dict]:
    """The function's record, then one per table it stores constants in."""
    function = use.function
    # The main function has line 0: it is the whole file.
    lines = {"line_start": function.line_defined or None, "line_end": function.last_line_defined or None}
    record = {
        "name": use.name,
        "kind": _KIND_FUNCTION,
        **lines,
        "parameters": _parameters(function),
        "calls": list(use.calls),
        "methods": list(use.methods),
        "enums": list(use.enums),
        "loc_keys": list(use.loc_keys),
        "loc_texts": [ui_hash_text(GAME_SHEET, key_hash(key)) for key in use.loc_keys],
        "strings": list(use.strings),
        "numbers": [key_name(number) for number in use.numbers],
        "values": [],
    }
    empty = {key: [] for key, value in record.items() if isinstance(value, list)}
    tables = [
        {
            "name": name, "kind": _KIND_TABLE, **lines, **empty,
            "values": [f"{key} = {key_name(value)}" for key, value in values.items()],
        }
        for name, values in use.tables.items()
        if values
    ]
    return [record, *tables]


def _parameters(function: Function) -> list[str]:
    """The parameter names, the first locals of a function, with `...` for a variable argument list."""
    names = [local.name for local in function.locals[: function.param_count]]
    return [*names, "..."] if function.is_vararg and function.line_defined else names
