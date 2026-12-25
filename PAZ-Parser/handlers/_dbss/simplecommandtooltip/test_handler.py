"""The simple command tooltips of clients 1230 to 2250, on small built files."""

from __future__ import annotations

import struct

import pytest

from _common.pabr_offset import parse_bare_u32_offset_rows
from _common.row_table import ERROR_FIELD
from _common.skill import skill_key
from tests.offset_rows import offset_row_problems
from tests.table_builders import counted_file, file_html, file_records, offset_rows, str16
from .parser import FILE_NAME, OFFSET_FILE, parse_simplecommandtooltip_records


_KEY = struct.Struct("<I")
# Prime: Ridge Reaver I and Prime: Purge II, both at level 1.
_KEYS = (skill_key(5677, 1), skill_key(5672, 1))
_COMMANDS = (
    "<PAColor0xffd8ff00>{KeyBind:Dash} + {KeyBind:Attack2}<PAOldColor>",
    "<PAColor0xffd8ff00>{KeyBind:Attack1}<PAOldColor>",
)
_ROWS = tuple(_KEY.pack(key) + str16(text) for key, text in zip(_KEYS, _COMMANDS, strict=True))
_DATA = counted_file(_ROWS)
_OFFSET_DATA = counted_file(offset_rows([_KEY.pack(key) for key in _KEYS], _ROWS))


def test_rows_read_in_file_order() -> None:
    records = parse_simplecommandtooltip_records(_DATA)
    assert records == [{"skill_key": key, "command_kr": text} for key, text in zip(_KEYS, _COMMANDS, strict=True)]


def test_the_key_splits_into_skill_and_level() -> None:
    first, second = file_records(FILE_NAME, _DATA)
    assert (first["skill_no"], first["level"], first["command"]) == (5677, 1, "[Dash] + [Attack2]")
    assert (second["skill_no"], second["level"], second["command"]) == (5672, 1, "[Attack1]")


def test_the_page_draws_the_command_in_color() -> None:
    html = file_html(FILE_NAME, file_records(FILE_NAME, _DATA))
    assert "2 simple command tooltips" in html
    assert '<kbd class="key-bind">Dash</kbd>' in html and "PAColor" not in html


@pytest.mark.parametrize("data", [_DATA[:-1], _DATA + b"\x00", b"\x01"], ids=["cut", "extra byte", "no count"])
def test_a_file_of_another_length_gives_the_error_record(data: bytes) -> None:
    with pytest.raises(ValueError):
        parse_simplecommandtooltip_records(data)
    (record,) = file_records(FILE_NAME, data)
    assert f"{FILE_NAME} could not be parsed" in record[ERROR_FIELD]


def test_offset_rows_point_at_their_rows() -> None:
    assert not offset_row_problems(_DATA, parse_bare_u32_offset_rows(_OFFSET_DATA), _KEY)


def test_the_offset_handler_names_the_key() -> None:
    records = file_records(OFFSET_FILE, _OFFSET_DATA)
    assert [record["skill_key"] for record in records] == list(_KEYS)
