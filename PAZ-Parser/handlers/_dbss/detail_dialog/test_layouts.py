"""Both documented Dialog Record layouts read back from a small built file and its offset file."""

from __future__ import annotations

import struct

import pytest

from _common.quest.dialog_key import DIALOG_KEY_U16, DIALOG_KEY_U32, DialogKeyLayout, dialog_key
from .parser import build_character_lease_index, parse_detail_dialog_records

_NPC = 40024
_DIALOG = 1
_TEXT_ID = 245
_QUEST_KEY = 1 << 16 | 6602
_LAYOUTS = pytest.mark.parametrize("layout", [DIALOG_KEY_U16, DIALOG_KEY_U32], ids=["layout1", "layout2"])


def _text(text: str, *, wide: bool = True) -> bytes:
    return struct.pack("<Q", len(text)) + text.encode("utf-16-le" if wide else "ascii")


def _files(layout: DialogKeyLayout) -> tuple[bytes, bytes]:
    """`detail_dialog.dbss` with one dialog that leases an item, and its offset file."""
    is_layout_2 = layout is DIALOG_KEY_U32
    option = b"".join((
        _text("progressQuest(6602,1);"), _text("Rent"), struct.pack("<I", 2), _text(""),
        _text("buyItemByPoint(58010,0,1,5,3)"), struct.pack("<H", _TEXT_ID + 1),
        struct.pack("<I", _QUEST_KEY) if is_layout_2 else b"",
    ))
    record = b"".join((
        layout.record_key.pack(_NPC, _DIALOG), struct.pack("<H", _TEXT_ID),
        _text("Martina", wide=False), _text("", wide=False), _text("안녕"),
        struct.pack("<I", 0), struct.pack("<I", 1), option, struct.pack("<I", 0),
        struct.pack("<Q2H", 2, 7, 8),
        struct.pack("<I", 9) + _text("Combine_01", wide=False) if is_layout_2 else bytes(4),
    ))
    key = layout.key.pack(_NPC, _DIALOG)
    data = struct.pack("<I", 1) + key + record
    offsets = b"PABR" + struct.pack("<I", 1) + key + struct.pack("<II", 4 + len(key), len(record)) + bytes(12)
    return data, offsets


@_LAYOUTS
def test_each_layout_reads_the_same_dialog(layout: DialogKeyLayout) -> None:
    (record,) = parse_detail_dialog_records(*_files(layout))

    assert (record.key, record.character_id, record.dialog_index) == (dialog_key(_NPC, _DIALOG), _NPC, _DIALOG)
    assert (record.text_id, record.internal_name, record.greeting) == (_TEXT_ID, "Martina", "안녕")
    assert [(option.title, option.text_id) for option in record.options] == [("Rent", _TEXT_ID + 1)]
    assert record.unknown_list == (7, 8)


def test_only_layout_2_stores_the_quest_key_and_the_last_name() -> None:
    (old,) = parse_detail_dialog_records(*_files(DIALOG_KEY_U16))
    (new,) = parse_detail_dialog_records(*_files(DIALOG_KEY_U32))

    assert (old.options[0].quest_key, old.unknown_name_3) == (None, None)
    assert (new.options[0].quest_key, new.unknown_name_3) == (_QUEST_KEY, "Combine_01")


@_LAYOUTS
def test_each_layout_feeds_the_lease_index(layout: DialogKeyLayout) -> None:
    assert build_character_lease_index(*_files(layout)) == {_NPC: (58010, 3)}
