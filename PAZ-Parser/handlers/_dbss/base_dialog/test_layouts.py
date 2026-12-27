"""Every documented Base Dialog Record layout, read from built files."""

from __future__ import annotations

import struct

import pytest

from _common.quest.dialog_key import dialog_key

from .parser import LAYOUTS, BaseDialogLayout, parse_base_dialog_records

_NPC = 40024
_DIALOG = 1
_EACH_LAYOUT = pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout{layout.number}")


def _text(value: str) -> bytes:
    return struct.pack("<Q", len(value)) + value.encode("utf-16-le")


def _files(layout: BaseDialogLayout, extra: bytes = b"") -> tuple[bytes, bytes]:
    """`base_dialog.dbss` with one dialog of two lines, and its offset file."""
    key = layout.key.key.pack(_NPC, _DIALOG)
    record = key + _text("마르티나") + struct.pack("<I", 2) + _text("a") + _text("b") + bytes(layout.tail_size) + extra
    offsets = b"PABR" + struct.pack("<I", 1) + key + struct.pack("<II", 4, len(record)) + bytes(12)
    return struct.pack("<I", 1) + record, offsets


@_EACH_LAYOUT
def test_each_layout_reads_the_same_dialog(layout: BaseDialogLayout) -> None:
    (record,) = parse_base_dialog_records(*_files(layout))

    assert (record.key, record.name_kr, record.lines) == (dialog_key(_NPC, _DIALOG), "마르티나", ("a", "b"))


def test_a_record_two_bytes_long_fits_no_layout() -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_base_dialog_records(*_files(LAYOUTS[-1], extra=bytes(2)))
