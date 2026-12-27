from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from tests.table_builders import binary_entry
from tests.framework import (
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    RangeTest,
    SchemaTest,
    TargetTest,
    UserLanguageTest,
    case_id,
    header_count,
    run_case,
)

from .handler import YachtHandRankHandler
from .parser import FILE_NAME, parse_yachthandrank_records


# PABR magic, then the u32 count.
_COUNT_OFFSET = 4
# Hand rank 12 is Yar!, five equal cards (the HandRanking sheet of client 1784).
_YAR = 12
_FIVE_OF_A_KIND = 5
_TEXTURE_PREFIX = "Combine_Etc_Minigame_Yatzee_Icon_"
_MAX_EYE = 6

CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["name", "desc"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=[
            "hand_rank_key", "hand_type", "target_symbols", "target_eyes", "target_count",
            "straight_count", "is_full_house", "is_two_pair", "made_point", "is_sum_point",
            "icon_texture_index", "icon_texture", "name_kr_index", "name_kr", "desc_kr_index", "desc_kr",
            "name", "desc",
        ]),
        DeclaredCountTest(declared=header_count(offset=_COUNT_OFFSET)),
        RangeTest(col="is_full_house", min_val=0, max_val=1),
        RangeTest(col="is_two_pair", min_val=0, max_val=1),
        RangeTest(col="is_sum_point", min_val=0, max_val=1),
        TargetTest(col="hand_rank_key", value=_YAR, expected={"target_count": _FIVE_OF_A_KIND, "name": "Yar!"}),
        UserLanguageTest(fields=["name", "desc"]),
    ],
)


@pytest.fixture(scope="module")
def yachthandrank_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_yachthandrank_bss(spec: Any, yachthandrank_result: HandlerResult) -> None:
    yachthandrank_result.check(spec)


def test_hand_rank_keys_are_unique(yachthandrank_result: HandlerResult) -> None:
    keys = [r["hand_rank_key"] for r in yachthandrank_result.records]
    assert len(keys) == len(set(keys)), "a key has two rows"


def test_every_row_has_its_strings(yachthandrank_result: HandlerResult) -> None:
    for r in yachthandrank_result.records:
        assert r["icon_texture"].startswith(_TEXTURE_PREFIX), r["hand_rank_key"]
        assert r["name_kr"] and r["desc_kr"], r["hand_rank_key"]


def test_every_eye_is_a_die_face(yachthandrank_result: HandlerResult) -> None:
    for r in yachthandrank_result.records:
        assert all(0 <= eye <= _MAX_EYE for eye in r["target_eyes"]), r["hand_rank_key"]


def _row(key: int, symbols: list[int], eyes: list[int]) -> bytes:
    return b"".join((
        struct.pack("<IB", key, 2),
        struct.pack(f"<Q{len(symbols)}B", len(symbols), *symbols),
        struct.pack(f"<Q{len(eyes)}B", len(eyes), *eyes),
        struct.pack("<IIBBIBIII", 3, 0, 0, 0, 25, 0, 0, 0, 0),
    ))


def _file(*rows: bytes) -> bytes:
    body = b"PABR" + struct.pack("<I", len(rows)) + b"".join(rows)
    return body + struct.pack("<IBI", 1, 0, 0) + struct.pack("<II", len(body), 0)


def test_a_row_with_symbols_and_two_eyes_moves_the_next_row() -> None:
    first, second = parse_yachthandrank_records(_file(_row(1, [1, 4], [2, 3]), _row(2, [], [0])))

    assert (first["target_symbols"], first["target_eyes"], first["made_point"]) == ([1, 4], [2, 3], 25)
    assert (second["hand_rank_key"], second["target_symbols"], second["target_eyes"]) == (2, [], [0])


def test_the_eye_column_lists_every_eye() -> None:
    data = _file(_row(1, [], [2, 3]), _row(2, [], [0]))
    records = YachtHandRankHandler().get_records(data, binary_entry(FILE_NAME), {})

    assert [r["target_eyes_shown"] for r in records] == ["2, 3", None]


def test_a_list_count_past_the_rows_raises() -> None:
    row = struct.pack("<IBQ", 1, 0, 1 << 40) + bytes(30)
    with pytest.raises(ValueError, match="runs past the string table"):
        parse_yachthandrank_records(_file(row))
