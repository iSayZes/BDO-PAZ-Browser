from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from tests.fixtures import load_binary_fixture
from tests.framework import HandlerCase, HandlerResult, SchemaTest, case_id, run_case

from bdo_preview import set_handler_client
from _bss.audioinfo.bgm_states import BGM_STATE_SLOTS
from _bss.audioinfo.parser import (
    FILE_NAME,
    SECTION_AREA,
    SECTION_RADIO,
    SECTION_STATE,
    SITUATION_COUNT,
    parse_audioinfo_records,
)


# PABR magic, then the u32 row count.
_COUNT_OFFSET = 4
# State entries in Layouts 10 and 11.
_STATE_ENTRY_COUNT = 10
_BGM_GROUP = "BGM"
_RADIO_EVENT_PREFIX = "BGM_Radio"

CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file=None,
    uses_loc=False,
    loc_fields=[],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(
            required_keys=[
                "section",
                "section_name",
                "color_hex",
                "state_group_text",
                "states_text",
                "music_text",
                "bank_no_environment",
                "channel_name_text",
                "event_name_text",
            ]
        ),
    ],
)

_AREA_KEYS = {"color", "color_dup", "bgm_states", "bgm_state_names", "bgm_states_text", "bank_no_environment"}
_STATE_KEYS = {"unknown_00", "unknown_01", "state_group", "state_group_text", "state_name", "state_name_text"}
_RADIO_KEYS = {
    "unknown_00", "unknown_04", "unknown_04_text", "channel_name", "channel_name_text",
    "event_name", "event_name_text", "unknown_10",
}


@pytest.fixture(scope="module")
def audio_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_audioinfo_bss(spec: Any, audio_result: HandlerResult) -> None:
    audio_result.check(spec)


def _section(result: HandlerResult, section: str) -> list[dict]:
    return [r for r in result.records if r["section"] == section]


def test_area_rows_match_the_declared_count(audio_result: HandlerResult) -> None:
    (count,) = struct.unpack_from("<I", load_binary_fixture(FILE_NAME), _COUNT_OFFSET)
    assert len(_section(audio_result, SECTION_AREA)) == count


def test_each_section_has_its_fields(audio_result: HandlerResult) -> None:
    for section, keys in ((SECTION_AREA, _AREA_KEYS), (SECTION_STATE, _STATE_KEYS), (SECTION_RADIO, _RADIO_KEYS)):
        rows = _section(audio_result, section)
        assert rows, section
        assert all(keys <= r.keys() for r in rows), section


def test_area_colours_are_unique_and_doubled(audio_result: HandlerResult) -> None:
    areas = _section(audio_result, SECTION_AREA)
    assert len({r["color"] for r in areas}) == len(areas)
    assert all(r["color"] == r["color_dup"] for r in areas)
    assert all(len(r["bgm_states"]) == BGM_STATE_SLOTS for r in areas)


def test_state_entries_are_bgm_states_with_distinct_keys(audio_result: HandlerResult) -> None:
    states = _section(audio_result, SECTION_STATE)
    assert len({r["unknown_00"] for r in states}) == len(states)
    assert all(r["state_group_text"] == _BGM_GROUP for r in states)


def test_radio_entries_name_radio_events(audio_result: HandlerResult) -> None:
    radios = _section(audio_result, SECTION_RADIO)
    assert all(r["event_name_text"].startswith(_RADIO_EVENT_PREFIX) for r in radios)


def _pstr(text: str) -> bytes:
    raw = text.encode("utf-8")
    return struct.pack("<BI", 0, len(raw)) + raw


def _strings(strings: list[str]) -> bytes:
    return struct.pack("<I", len(strings)) + b"".join(_pstr(text) for text in strings)


def _pabr(body: bytes, strings: list[str]) -> bytes:
    data = b"PABR" + struct.pack("<I", 1) + body
    return data + _strings(strings) + struct.pack("<II", len(data), 0)


def _file(state_count: int, tail: bytes, radio_index: bool = True) -> bytes:
    """One area row, `state_count` state entries, one radio entry and `tail`."""
    body = struct.pack("<II4II", 0x4600, 0x4600, 0, 0, 1, 0, 110)
    body += b"".join(struct.pack("<BBII", key, 255, 2, 0) for key in range(state_count))
    radio = struct.pack("<IIIB", 0, 3, 4, 1)
    body += struct.pack("<I", 1) + (struct.pack("<I", 1) if radio_index else b"") + radio
    body += struct.pack("<I", len(tail)) + tail
    return _pabr(body, ["W01_A", "W01_Boss", "BGM", "Channel", "BGM_Radio_Chanel_01"])


def test_parse_reads_every_section() -> None:
    records = parse_audioinfo_records(_file(_STATE_ENTRY_COUNT, bytes([0, 2, 3])))

    area, *states, radio = records
    assert area["bgm_state_names"] == ["W01_A", "W01_A", "W01_Boss", "W01_A"]
    assert area["bank_no_environment"] == 110
    assert [r["unknown_00"] for r in states] == list(range(_STATE_ENTRY_COUNT))
    assert states[0]["state_group_text"] == "BGM"
    assert (radio["channel_name_text"], radio["event_name_text"]) == ("Channel", "BGM_Radio_Chanel_01")


@pytest.mark.parametrize(("state_count", "layout"), [(10, 10), (9, 9), (8, 8)])
def test_radio_entries_without_an_index(state_count: int, layout: int) -> None:
    records = parse_audioinfo_records(_file(state_count, bytes([0, 2, 3]), radio_index=False))

    *states, radio = records[1:]
    assert len(states) == state_count, f"Layout {layout}"
    assert radio["unknown_00"] is None
    assert radio["event_name_text"] == "BGM_Radio_Chanel_01"


@pytest.mark.parametrize("state_count", [8, 5])
def test_layouts_without_radio_entries_end_after_the_states(state_count: int) -> None:
    body = struct.pack("<II4II", 0x4600, 0x4600, 0, 0, 1, 0, 110)
    body += b"".join(struct.pack("<BBII", key, 255, 2, 0) for key in range(state_count))

    records = parse_audioinfo_records(_pabr(body, ["W01_A", "W01_Boss", "BGM"]))

    assert [r["section"] for r in records] == [SECTION_AREA] + [SECTION_STATE] * state_count


def test_layout_5_reads_sound_banks_per_situation() -> None:
    banks = list(range(100, 100 + SITUATION_COUNT))
    music = list(range(SITUATION_COUNT))
    body = struct.pack(f"<II{SITUATION_COUNT}I{SITUATION_COUNT}III", 0x4600, 0x4600, *banks, *music, 1, 110)

    (area,) = parse_audioinfo_records(_pabr(body, []))

    assert (area["section"], area["color"]) == (SECTION_AREA, 0x4600)
    assert (area["bank_nos"], area["music_indexes"]) == (banks, music)
    assert area["situations"] == list(range(SITUATION_COUNT))
    assert (area["unknown_98"], area["bank_no_environment"]) == (1, 110)


@pytest.mark.parametrize(("situation_count", "has_string_table"), [(17, True), (15, True), (14, True), (13, False)], ids=["layout 4", "layout 3", "layout 2", "layout 1"])
def test_older_sound_bank_rows_have_fewer_situations(situation_count: int, has_string_table: bool) -> None:
    banks = list(range(100, 100 + situation_count))
    music = list(range(situation_count))
    row = struct.pack(f"<II{2 * situation_count}III", 0x4600, 0x4600, *banks, *music, 1, 2)

    records = parse_audioinfo_records(_pabr(row, []) if has_string_table else struct.pack("<I", 1) + row)

    (area,) = records
    assert (area["bank_nos"], area["music_indexes"]) == (banks, music)
    # Undersea stays the last slot.
    assert area["situations"] == [*range(situation_count - 1), SITUATION_COUNT - 1]
    assert area["bank_no_environment"] == 2


def test_parse_rejects_another_state_entry_count() -> None:
    with pytest.raises(ValueError):
        parse_audioinfo_records(_file(_STATE_ENTRY_COUNT + 1, bytes([0, 2, 3])))


def test_client_1784_tries_layout_5_first() -> None:
    set_handler_client(1784)

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 5: .*; Layout 11: "):
        parse_audioinfo_records(_pabr(b"\x00", []))
