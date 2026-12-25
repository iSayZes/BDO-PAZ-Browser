"""`autochessoption.bss`, read from a file built here: the live client does not ship it."""

from __future__ import annotations

import struct

import pytest

from .autochess_tables import AUTO_CHESS_TABLES
from .parser import parse_value_table


(_OPTION,) = AUTO_CHESS_TABLES
_VALUES = (60, 61, 30, 5, 6, 3, 100, 9)
_BODY = b"PABR" + struct.pack("<4qIIqI", *_VALUES)
_FILE = _BODY + struct.pack("<III", 0, len(_BODY), 0)


def test_the_option_file_is_one_record_in_field_order() -> None:
    assert parse_value_table(_FILE, _OPTION) == [dict(zip((field.name for field in _OPTION.fields), _VALUES, strict=True))]


def test_a_truncated_file_raises() -> None:
    with pytest.raises(ValueError):
        parse_value_table(_FILE[:-1], _OPTION)


def test_the_table_is_not_in_the_live_client() -> None:
    assert not _OPTION.is_live
