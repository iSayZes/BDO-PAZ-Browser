"""Every documented Dialog Record layout read back from a small built file and its offset file."""

from __future__ import annotations

import struct

import pytest

from _common.quest.dialog_key import dialog_key
from .parser import LAYOUTS, DialogLayout, GreetingLine, build_character_lease_index, parse_detail_dialog_records

_NPC = 40024
_DIALOG = 1
_TEXT_ID = 245
_QUEST_KEY = 1 << 16 | 6602
_VOICE = (2, 9)
_TEXT_NO = 7
_SHOP = 2
_EACH_LAYOUT = pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout{layout.number}")


def _text(text: str, *, wide: bool = True) -> bytes:
    return struct.pack("<Q", len(text)) + text.encode("utf-16-le" if wide else "ascii")


def _line(layout: DialogLayout) -> bytes:
    """The count and one shop greeting line, by its type or by its place."""
    if layout.has_line_type:
        return struct.pack("<IB", 1, _SHOP) + _text("상점")
    return struct.pack("<I", _SHOP + 2) + _text("") * _SHOP + _text("상점") + _text("")


def _files(layout: DialogLayout) -> tuple[bytes, bytes]:
    """`detail_dialog.dbss` with one dialog that leases an item, and its offset file."""
    option = b"".join((
        _text("progressQuest(6602,1);"), _text("Rent"), struct.pack("<I", 2), _text(""),
        _text("buyItemByPoint(58010,0,1,5,3)"), layout.text_id.pack(_TEXT_ID + 1),
        struct.pack("<I", _QUEST_KEY) if layout.has_quest_key_and_last_name else b"",
    ))
    conditional = _text("checkclass(20);") + _text("반가워") + layout.text_id.pack(_TEXT_ID + 2)
    record = b"".join((
        layout.key.record_key.pack(_NPC, _DIALOG), layout.text_id.pack(_TEXT_ID),
        _text("Martina", wide=False), _text("Martina_Stable", wide=False), _text("안녕"),
        _line(layout), struct.pack("<I", 1), option, struct.pack("<I", 1), conditional,
        struct.pack("<Q2H", 2, *_VOICE),
        struct.pack("<I", _TEXT_NO) if layout.has_text_no else b"",
        _text("Combine_01", wide=False) if layout.has_quest_key_and_last_name else b"",
    ))
    key = layout.key.key.pack(_NPC, _DIALOG)
    prefix = key if layout.has_key_prefix else b""
    data = struct.pack("<I", 1) + prefix + record
    offsets = b"PABR" + struct.pack("<I", 1) + key + struct.pack("<II", 4 + len(prefix), len(record)) + bytes(12)
    return data, offsets


@_EACH_LAYOUT
def test_each_layout_reads_the_same_dialog(layout: DialogLayout) -> None:
    (record,) = parse_detail_dialog_records(*_files(layout))

    assert (record.key, record.character_id, record.dialog_index) == (dialog_key(_NPC, _DIALOG), _NPC, _DIALOG)
    assert (record.text_id, record.main_scene, record.func_scene, record.greeting) == (
        _TEXT_ID, "Martina", "Martina_Stable", "안녕",
    )
    assert record.lines == (GreetingLine(_SHOP, "상점"),)
    assert [(option.title, option.text_id) for option in record.options] == [("Rent", _TEXT_ID + 1)]
    assert [greeting.text_id for greeting in record.conditionals] == [_TEXT_ID + 2]
    assert record.default_voice == _VOICE
    assert record.text_no == (_TEXT_NO if layout.has_text_no else None)


@_EACH_LAYOUT
def test_only_layout_6_stores_the_quest_key_and_the_last_name(layout: DialogLayout) -> None:
    (record,) = parse_detail_dialog_records(*_files(layout))

    expected = (_QUEST_KEY, "Combine_01") if layout.number == LAYOUTS[0].number else (None, None)
    assert (record.options[0].quest_key, record.unknown_name_3) == expected


@_EACH_LAYOUT
def test_each_layout_feeds_the_lease_index(layout: DialogLayout) -> None:
    assert build_character_lease_index(*_files(layout)) == {_NPC: (58010, 3)}


def test_a_record_one_byte_long_fits_no_layout() -> None:
    data, offsets = _files(LAYOUTS[0])
    size_at = 8 + LAYOUTS[0].key.key.size + 4
    size = int.from_bytes(offsets[size_at : size_at + 4], "little") + 1
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_detail_dialog_records(data + b"\x00", offsets[:size_at] + size.to_bytes(4, "little") + offsets[size_at + 4 :])
