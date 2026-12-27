"""The fail stack EXP table, read from files built here: the last client with the `.dbss` is 3212."""

from __future__ import annotations

import struct

import pytest

from tests.offset_rows import offset_row_problems
from tests.table_builders import counted_file, file_html, file_records, offset_rows
from _common.pabr_offset import parse_bare_u64_offset_rows
from _common.row_table import ERROR_FIELD
from .parser import FILE_NAME, parse_enchant_fail_count_exp_records


_OFFSET_FILE = "enchantfailcountexpstaticstatusoffset.dbss"
_STACK = struct.Struct("<Q")
_VALUES = [(8, 580), (64, 61_830), (0, 1)]
_ROWS = [struct.pack("<QQ", stack, exp) for stack, exp in _VALUES]
_DATA = counted_file(_ROWS)
_INDEX = counted_file(offset_rows([_STACK.pack(stack) for stack, _exp in _VALUES], _ROWS))


def test_each_row_holds_a_stack_and_its_exp() -> None:
    records = file_records(FILE_NAME, _DATA)

    assert records == [{"stack": stack, "stack_exp": exp} for stack, exp in _VALUES]
    assert "61,830" in file_html(FILE_NAME, records)


def test_the_index_points_at_every_row() -> None:
    assert not offset_row_problems(_DATA, parse_bare_u64_offset_rows(_INDEX), _STACK)
    assert file_records(_OFFSET_FILE, _INDEX)[1] == {"stack": 64, "data_offset": 20, "data_size": 16}


@pytest.mark.parametrize("data", [b"", _DATA[:-1], _DATA + b"\x00"], ids=["empty", "short", "long"])
def test_rows_that_do_not_end_at_eof_raise(data: bytes) -> None:
    with pytest.raises(ValueError):
        parse_enchant_fail_count_exp_records(data)
    assert ERROR_FIELD in file_records(FILE_NAME, data)[0]
