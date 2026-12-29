from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from tests.framework import (
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    PaFieldTest,
    SchemaTest,
    TargetTest,
    UserLanguageTest,
    case_id,
    header_count,
    run_case,
)

from .parser import EXIST_FIELDS, FILE_NAME, LAYOUTS, TEXT_FIELDS, NakLayout, parse_nakmessagerenewelss_records


# Message type 0 is the Safe Zone message, `__eNakMessage_SafetyArea`'s row.
_SAFETY_AREA = 0

CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["main_message", "sub_message"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=[
            "nak_message_type", *EXIST_FIELDS, "ani_time", "contents_group_hash",
            "main_bg", "sub_bg", "main_text", "sub_text", "sub_text2", "sub_text3",
            "effects", "sounds", "icon_span_y", "icon_uv", "icon_size", "chat_system_type", "main_message", "sub_message", "contents_group",
        ]),
        DeclaredCountTest(declared=header_count(offset=0)),
        TargetTest(
            col="nak_message_type",
            value=_SAFETY_AREA,
            expected={"main_bg_texture": "NakMessage_NakBG_Safety_01"},
        ),
        PaFieldTest(field="main_message"),
        UserLanguageTest(fields=["main_message", "sub_message"]),
    ],
)


@pytest.fixture(scope="module")
def nak_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_nakmessagerenewelss_bss(spec: Any, nak_result: HandlerResult) -> None:
    nak_result.check(spec)


def test_message_types_are_unique(nak_result: HandlerResult) -> None:
    keys = [r["nak_message_type"] for r in nak_result.records]
    assert len(keys) == len(set(keys))


def test_exist_flags_match_their_parts(nak_result: HandlerResult) -> None:
    """Each `is_exist_*` flag is set exactly when its part holds data (doc, Row notes)."""
    for r in nak_result.records:
        parts = {
            "is_exist_sub_bg": r["sub_bg"]["texture_id"] != "",
            "is_exist_sub_text": r["sub_text"]["text_kr"] != "",
            "is_exist_sub_text2": r["sub_text2"]["text_kr"] != "",
            "is_exist_sub_text3": r["sub_text3"]["text_kr"] != "",
            "is_exist_effect_bg": bool(r["effects"]),
            "is_exist_sound_list": bool(r["sounds"]),
        }
        for field, has_part in parts.items():
            assert r[field] == has_part, (r["nak_message_type"], field)


def test_every_contents_group_hash_is_a_key(nak_result: HandlerResult) -> None:
    for r in nak_result.records:
        assert r["contents_group"] is not None, (r["nak_message_type"], hex(r["contents_group_hash"]))


def test_every_text_line_has_loc_text(nak_result: HandlerResult) -> None:
    """A line with Korean text has an English LOC type 132 text, so no cell falls back to Korean.

    Rows `285` to `288` store a single space as their sub text.
    """
    for r in nak_result.records:
        for text, message in (("main_text", "main_message"), ("sub_text", "sub_message")):
            if r[text]["text_kr"].strip():
                assert r[message], (r["nak_message_type"], text)


def _str8(text: str) -> bytes:
    return struct.pack("<Q", len(text)) + text.encode("ascii")


def _background(texture_id: str, layout: NakLayout) -> bytes:
    grid = struct.pack("<B16f", 1, *range(16)) if layout.has_grid else b""
    return _str8(texture_id) + grid + struct.pack("<3f", -5.0, 100.0, 50.0)


def _text(text: str, layout: NakLayout) -> bytes:
    span_x = struct.pack("<f", 3.0) if layout.has_span_x else b""
    return struct.pack("<Q", len(text)) + text.encode("utf-16-le") + _str8("Font") + _str8("FFFFEF82") + b"\x01" + span_x + struct.pack("<f", 4.0)


def _row(layout: NakLayout) -> bytes:
    """One row with a sub text, an effect and a sound."""
    # sub_text, effect and sound are set, and Layout 4 has its two extra text flags between them.
    flags = b"\x00\x01" + (b"\x00\x00" if layout.text_count == len(TEXT_FIELDS) else b"") + b"\x01\x01\x00"
    # unknown_11, chat_system_type, unknown_13, unknown_14, unknown_15
    small = b"\x01\x07\x00\x02\x03" if "chat_system_type" not in layout.missing_head else b"\x01\x00\x02\x03"
    return b"".join((
        flags, struct.pack("<IHf", 9, 300, 5.0), small, struct.pack("<II", 1, 0xABCD),
        _background("Main", layout), _background("", layout),
        *(_text(field, layout) for field in TEXT_FIELDS[: layout.text_count]),
        struct.pack("<I", 1), _str8("fui_boom"), struct.pack("<Bhh", 0, -3, 6),
        struct.pack("<IHHB", 1, 15, 4, 1),
        struct.pack("<f", 118.0), struct.pack("<6f", 0.0, 0.0, 42.0, 42.0, 44.0, 44.0) if layout.has_icon_boxes else b"",
    ))


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout {layout.number}")
def test_a_small_table_reads_back(layout: NakLayout) -> None:
    first, second = parse_nakmessagerenewelss_records(struct.pack("<I", 2) + _row(layout) * 2)

    assert first == second
    assert (first["nak_message_type"], first["ani_time"], first["contents_group_hash"]) == (9, 5.0, 0xABCD)
    assert [first[field] for field in ("is_exist_sub_text", "is_exist_effect_bg", "is_exist_icon")] == [True, True, False]
    assert [first[f"unknown_{offset}"] for offset in (11, 13, 14, 15)] == [1, 0, 2, 3]
    assert first["chat_system_type"] == (None if "chat_system_type" in layout.missing_head else 7)
    assert (first["main_bg"]["texture_id"], first["main_bg"]["size"]) == ("Main", [100.0, 50.0])
    assert first["main_bg"]["grid_pos_y"] == ([4.0, 5.0, 6.0, 7.0] if layout.has_grid else None)
    assert (first["sub_text"]["text_kr"], first["sub_text"]["span_y"]) == ("sub_text", 4.0)
    assert first["sub_text"]["span_x"] == (3.0 if layout.has_span_x else None)
    has_extra_texts = layout.text_count == len(TEXT_FIELDS)
    assert (first["sub_text3"] is not None, first["is_exist_sub_text3"]) == (has_extra_texts, False if has_extra_texts else None)
    assert first["effects"] == [{"effect_name": "fui_boom", "loop": False, "pos_x": -3, "pos_y": 6}]
    assert first["sounds"] == [{"audio_index": 15, "audio_index_b": 4, "console_play": True}]
    assert first["icon_span_y"] == 118.0
    assert first["icon_uv"] == ([0.0, 0.0, 42.0, 42.0] if layout.has_icon_boxes else None)
    assert first["icon_size"] == ([44.0, 44.0] if layout.has_icon_boxes else None)
