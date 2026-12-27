"""The older layouts of `stringtable.bss`, read from files built here."""

from __future__ import annotations

import struct

import pytest

from bdo_preview import set_handler_client
from tests.table_builders import pabr_file, str16
from _common.string_hash import key_hash
from .parser import StringRow, parse_key_hashes, parse_rows, parse_sheet_hashes


_SHEETS = {"GAME": [("KEY_A", "A text"), ("KEY_B", "B text")], "TOOL": [("KEY_A", "Another text")]}
_ROWS = [StringRow(sheet, key_hash(key), key, value) for sheet, rows in _SHEETS.items() for key, value in rows]


def _pabr(row_tail: bytes) -> bytes:
    """A PABR file of `_SHEETS`, each row ending in `row_tail`."""
    strings = list(dict.fromkeys(text for name, rows in _SHEETS.items() for text in (name, *sum(rows, ()))))
    body = struct.pack("<I", len(_SHEETS))
    for name, rows in _SHEETS.items():
        body += struct.pack("<III", key_hash(name), strings.index(name), len(rows))
        for key, value in rows:
            body += struct.pack("<III", key_hash(key), strings.index(key), strings.index(value)) + row_tail
    return pabr_file(body, strings)


def _inline() -> bytes:
    data = struct.pack("<I", len(_SHEETS))
    for name, rows in _SHEETS.items():
        data += struct.pack("<I", key_hash(name)) + str16(name) + struct.pack("<I", len(rows))
        data += b"".join(struct.pack("<I", key_hash(key)) + str16(key) + str16(value) for key, value in rows)
    return data


# (client, bytes), one per documented layout.
_LAYOUT_FILES = [(1286, _pabr(bytes(4))), (1280, _pabr(b"")), (794, _inline())]
_IDS = [str(client) for client, _data in _LAYOUT_FILES]


@pytest.mark.parametrize("is_client_known", [True, False], ids=["client", "no client"])
@pytest.mark.parametrize(("client", "data"), _LAYOUT_FILES, ids=_IDS)
def test_each_layout_reads_its_own_file(client: int, data: bytes, is_client_known: bool) -> None:
    if is_client_known:
        set_handler_client(client)

    assert parse_rows(data) == _ROWS
    assert parse_sheet_hashes(data) == {name: key_hash(name) for name in _SHEETS}
    assert parse_key_hashes(data, "TOOL") == {"KEY_A": key_hash("KEY_A")}


@pytest.mark.parametrize(("client", "data"), _LAYOUT_FILES, ids=_IDS)
def test_a_truncated_file_raises(client: int, data: bytes) -> None:
    with pytest.raises(ValueError):
        parse_rows(data[:-1])
