from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from _common.binary import u32
from tests.framework import HandlerCase, HandlerResult, SchemaTest, case_id, run_case

from .handler import SpecialPassHandler
from .parser import FILE_NAME, TEXTURE_TYPES, parse_specialpass_file, parse_specialpass_records


_ROW_COUNT_AT = 4
_U32 = struct.Struct("<I")

CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["basic_reward", "pass_reward"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(
            required_keys=[
                "pass_key",
                "start_time",
                "end_time",
                "sale_end_time",
                "title_index",
                "period_index",
                "description_index",
                "texture_indices",
                "texture_keys",
                "content_type",
                "unknown_4a",
                "unknown_26",
                "title_kr",
                "period_kr",
                "description_kr",
                "basic_item_key",
                "basic_item_count",
                "pass_item_key",
                "pass_item_count",
                "reward_point",
                "step_no",
                "content_type_name",
                "basic_reward",
                "pass_reward",
                "texture_texts",
                "texture_text",
                "description",
            ],
        ),
    ],
)


@pytest.fixture(scope="module")
def specialpass_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_specialpass_bss(spec: Any, specialpass_result: HandlerResult) -> None:
    specialpass_result.check(spec)


def test_the_rows_match_the_declared_count(specialpass_result: HandlerResult) -> None:
    data = specialpass_result.source.data
    assert len(parse_specialpass_file(data).rows) == u32(data, _ROW_COUNT_AT)


def test_each_track_belongs_to_one_pass_row(specialpass_result: HandlerResult) -> None:
    parsed = parse_specialpass_file(specialpass_result.source.data)
    row_keys = {row["pass_key"] for row in parsed.rows}
    for track in parsed.tracks:
        keys = {step["pass_key"] for step in track}
        assert len(keys) == 1 and keys <= row_keys, keys


def test_every_row_has_its_texts_and_a_period(specialpass_result: HandlerResult) -> None:
    for record in specialpass_result.records:
        assert record["title_kr"] and record["period_kr"], record["pass_key"]
        assert record["start_time"] < record["sale_end_time"] < record["end_time"], record["pass_key"]


def test_pass_points_rise_step_by_step(specialpass_result: HandlerResult) -> None:
    for track in parse_specialpass_file(specialpass_result.source.data).tracks:
        points = [step["reward_point"] for step in track]
        assert points == sorted(set(points)), track[0]["pass_key"]


def _pabr(body: bytes, strings: list[str]) -> bytes:
    table = _U32.pack(len(strings)) + b"".join(
        struct.pack("<BI", 1, len(text) * 2) + text.encode("utf-16-le") for text in strings
    )
    table_start = 4 + len(body)
    return b"PABR" + body + table + _U32.pack(table_start) + _U32.pack(0)


_ROW_HEAD = struct.pack("<HQQQIII", 7, 100, 300, 200, 0, 1, 2)
_ROW_TAIL = struct.pack("<IB", 2, 0)
# Layout 3 puts eight texture string indices between the head and the tail.
_TEXTURES = (3, 3, 3, 3, 3, 3, 3, 4)
_ROWS = {
    "layout3": _ROW_HEAD + struct.pack(f"<{len(TEXTURE_TYPES)}I", *_TEXTURES) + _ROW_TAIL,
    "layout2": _ROW_HEAD + _ROW_TAIL,
}
_STEP = struct.pack("<HIQIQQ", 7, 16080, 5, 45820, 1, 10)


@pytest.mark.parametrize("layout", list(_ROWS))
def test_a_step_takes_its_row_texts_and_the_values_after_the_tracks(layout: str) -> None:
    body = _U32.pack(1) + _ROWS[layout] + _U32.pack(1) + _U32.pack(1) + _STEP + struct.pack("<II", 5, 2)
    data = _pabr(body, ["T", "P", "D", "", "Frm_Slot"])
    assert parse_specialpass_file(data).unknown_after_tracks == [5, 2]
    (record,) = parse_specialpass_records(data)
    assert (record["title_kr"], record["period_kr"], record["description_kr"]) == ("T", "P", "D")
    assert (record["content_type"], record["step_no"], record["reward_point"]) == (2, 1, 10)
    assert (record["basic_item_key"], record["basic_item_count"], record["pass_item_key"]) == (16080, 5, 45820)
    if layout == "layout3":
        assert record["texture_indices"] == list(_TEXTURES)
        assert record["texture_keys"] == [""] * 7 + ["Frm_Slot"]
    else:
        assert record["texture_indices"] is None and record["texture_keys"] is None


def test_layout_1_has_no_content_type_and_no_pass_points() -> None:
    """Clients 2059 to 2834 end a row in one u32, and a step before `reward_point`."""
    row = _ROW_HEAD + _U32.pack(3)
    step = struct.pack("<HIQIQ", 7, 16080, 5, 45820, 1)
    body = _U32.pack(1) + row + _U32.pack(1) + _U32.pack(2) + step * 2
    handler = SpecialPassHandler()
    handler.lang = "en"

    records = handler.read_records(_pabr(body, ["T", "P", "D"]), {})

    assert [record["step_no"] for record in records] == [1, 2]
    for record in records:
        assert (record["title_kr"], record["sale_end_time"], record["unknown_26"]) == ("T", 200, 3)
        assert (record["basic_item_key"], record["basic_item_count"], record["pass_item_key"]) == (16080, 5, 45820)
        for field in ("content_type", "content_type_name", "unknown_4a", "texture_indices", "reward_point"):
            assert record[field] is None, field
        assert "None" not in "".join(handler.cells(record))


def test_texture_texts_name_their_lua_type(specialpass_result: HandlerResult) -> None:
    # One `Type: key` text per set texture, in __eSpecialPassTextureIDType_* order.
    for record in specialpass_result.records:
        kinds = [text.split(": ", 1)[0] for text in record["texture_texts"]]
        assert kinds == [kind for kind in TEXTURE_TYPES if kind in kinds], record["pass_key"]


def test_the_textures_cell_lists_each_type_or_shows_the_empty_marker() -> None:
    handler = SpecialPassHandler()
    handler.lang = "en"
    record = {
        "pass_key": 26, "content_type_name": "Combat", "title_kr": "T", "start_time": None, "end_time": None,
        "sale_end_time": None, "step_no": 1, "reward_point": 10, "basic_item_key": 0, "basic_item_count": 0,
        "pass_item_key": 0, "pass_item_count": 0, "description": "", "description_kr": "",
    }
    textured = {**record, "texture_texts": ["MainBg: Ingame_Banner_Event_NewType_21"]}
    assert "MainBg: Ingame_Banner_Event_NewType_21" in handler.render_records_page([textured], 0, 1)
    assert "MainBg" not in handler.render_records_page([{**record, "texture_texts": []}], 0, 1)


def test_every_texture_index_names_a_string(specialpass_result: HandlerResult) -> None:
    # Live file (Layout 3): eight texture indices per pass, each inside the string table.
    parsed = parse_specialpass_file(specialpass_result.source.data)
    for row in parsed.rows:
        assert len(row["texture_indices"]) == len(TEXTURE_TYPES), row["pass_key"]
        assert all(0 <= index < len(parsed.strings) for index in row["texture_indices"]), row["pass_key"]


def test_bytes_after_the_tracks_that_are_not_u32_values_raise() -> None:
    body = _U32.pack(1) + _ROWS["layout2"] + _U32.pack(1) + _U32.pack(1) + _STEP + b"\x00"
    with pytest.raises(ValueError, match="not whole u32 values"):
        parse_specialpass_file(_pabr(body, []))


def test_a_track_count_other_than_the_row_count_raises() -> None:
    body = _U32.pack(1) + _ROWS["layout2"] + _U32.pack(0)
    with pytest.raises(ValueError, match="0 reward tracks for 1 rows"):
        parse_specialpass_file(_pabr(body, []))
