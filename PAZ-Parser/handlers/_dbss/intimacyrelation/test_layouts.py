"""Layouts 1 and 2 read back from small built files."""

from __future__ import annotations

import struct

import pytest

from .parser import parse_intimacyrelation_records


_NPC_KEY = 40604
_IMPORTANCE = 200000
_CONDITIONS = ["0", "", "", "", ""]
_LINES = ["안녕", "", "", "", ""]


def _text(value: str, *, wide: bool = True) -> bytes:
    return struct.pack("<Q", len(value)) + value.encode("utf-16-le" if wide else "ascii")


def _row() -> bytes:
    """A Layout 2 row: the Layout 3 row with npc_importance after discover_function."""
    head = struct.pack("<H", _NPC_KEY) + _text("...") + _text("CS_A.pas", wide=False) + _text("반가워")
    head += _text("Pushknowledge(388,0)") + struct.pack("<I", _IMPORTANCE)
    texts = b"".join(_text(value) for value in [*_CONDITIONS, *_LINES])
    return head + texts + struct.pack("<I", 0)


def _expected() -> dict:
    return {
        "npc_key": _NPC_KEY,
        "covered_dialog_kr": "...",
        "discover_cutscene": "CS_A.pas",
        "discover_dialog_kr": "반가워",
        "discover_function": "Pushknowledge(388,0)",
        "npc_importance": _IMPORTANCE,
        "discover_conditions": _CONDITIONS,
        "discover_dialogs_kr": _LINES,
        "unknown_discover_dialogs_kr_00": 0,
    }


@pytest.mark.parametrize(
    "key_prefix",
    [pytest.param(struct.pack("<H", _NPC_KEY), id="layout_2"), pytest.param(b"", id="layout_1")],
)
def test_older_layouts_read_npc_importance(key_prefix: bytes) -> None:
    data = struct.pack("<I", 1) + key_prefix + _row()
    assert parse_intimacyrelation_records(data) == [_expected()]


def test_a_row_one_byte_short_fits_no_layout() -> None:
    data = struct.pack("<IH", 1, _NPC_KEY) + _row()[:-1]
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_intimacyrelation_records(data)
