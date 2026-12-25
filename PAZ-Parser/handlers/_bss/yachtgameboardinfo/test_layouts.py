"""Both documented Row layouts read back from a small built file."""

from __future__ import annotations

import struct

import pytest

from .parser import parse_yachtgameboardinfo_records

_U32 = struct.Struct("<I")
_BOARD_KEY = 1
_HAND_RANKS = (1, 2, 3)
_STRINGS = ("보드 설명", "Combine_ETC_MiniGame_Ya_pvp_Card01", "Combine_ETC_MiniGame_Ya_pvp_Big_Card01")
# roll_count_max, desc_kr_index, icon_texture_index, big_texture_index, level
_TAIL_HEAD = (3, 0, 1, 2, 4)


def _file(layout: int) -> bytes:
    tail = struct.pack("<BIIIIB", *_TAIL_HEAD, 1) if layout == 2 else struct.pack("<BIIII", *_TAIL_HEAD)
    rows = _U32.pack(1) + struct.pack(f"<IQ{len(_HAND_RANKS)}I", _BOARD_KEY, len(_HAND_RANKS), *_HAND_RANKS) + tail
    table = _U32.pack(len(_STRINGS)) + b"".join(
        struct.pack("<BI", 1, len(text) * 2) + text.encode("utf-16-le") for text in _STRINGS
    )
    return b"PABR" + rows + table + _U32.pack(4 + len(rows)) + _U32.pack(0)


@pytest.mark.parametrize("layout", [2, 1])
def test_each_layout_reads_the_same_board(layout: int) -> None:
    (record,) = parse_yachtgameboardinfo_records(_file(layout))

    assert (record["game_board_key"], record["hand_rank_keys"], record["level"]) == (
        _BOARD_KEY, list(_HAND_RANKS), 4,
    )
    assert (record["desc_kr"], record["big_texture"]) == (_STRINGS[0], _STRINGS[2])


def test_only_layout_2_has_matchmaking() -> None:
    assert parse_yachtgameboardinfo_records(_file(2))[0]["is_use_matching"] == 1
    assert parse_yachtgameboardinfo_records(_file(1))[0]["is_use_matching"] is None
