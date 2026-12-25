"""The NPC dialog key in both widths, and the offset files that store it."""

from __future__ import annotations

import struct

import pytest

from _common.pabr_offset import PabrOffsetRow
from _common.quest.dialog_key import (
    DIALOG_KEY_U16,
    DIALOG_KEY_U32,
    DialogKeyLayout,
    bare_dialog_offset_rows,
    dialog_key,
    pabr_dialog_offset_rows,
    split_dialog_key,
)

_PAIRS = ((40024, 1), (0, 0), (45057, 300))
_ROWS = [PabrOffsetRow(dialog_key(npc, index), 100 * index, 20) for npc, index in _PAIRS]
_LAYOUTS = pytest.mark.parametrize("layout", [DIALOG_KEY_U16, DIALOG_KEY_U32], ids=["u16", "u32"])


def _body(layout: DialogKeyLayout) -> bytes:
    rows = (layout.key.pack(npc, index) + struct.pack("<II", 100 * index, 20) for npc, index in _PAIRS)
    return struct.pack("<I", len(_PAIRS)) + b"".join(rows)


@_LAYOUTS
def test_both_widths_read_as_the_32_bit_key(layout: DialogKeyLayout) -> None:
    assert pabr_dialog_offset_rows(b"PABR" + _body(layout) + bytes(12)) == (layout, _ROWS)
    assert bare_dialog_offset_rows(_body(layout)) == (layout, _ROWS)


@_LAYOUTS
def test_a_file_of_another_size_is_rejected(layout: DialogKeyLayout) -> None:
    with pytest.raises(ValueError, match="fits no key layout"):
        bare_dialog_offset_rows(_body(layout) + b"\x00")


def test_an_npc_above_16_bits_has_no_32_bit_key() -> None:
    assert split_dialog_key(dialog_key(40024, 1)) == (40024, 1)
    with pytest.raises(ValueError, match="70001"):
        dialog_key(70_001, 1)
