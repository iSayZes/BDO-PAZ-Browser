"""`battletier.dbss`, read from files built here: the live client does not ship it."""

from __future__ import annotations

import struct

import pytest

from bdo_models import PazEntry
from bdo_preview import set_handler_client

from .handler import BattleTierHandler, battle_tier_offset_handler
from .parser import FILE_NAME, LAYOUTS, parse_battletier_records


_ENTRY = PazEntry("", f"gamecommondata/binary/{FILE_NAME}", 0, 0, 0, 0, 0)
_CONDITION = "checkranking(1);"
_TEXTS = tuple(f"text_{index}" for index in range(6))
_NO_RATIO = 0xFFFF_FFFF


def _str8(text: str) -> bytes:
    return struct.pack("<Q", len(text)) + text.encode("ascii")


def _str16(text: str) -> bytes:
    return struct.pack("<Q", len(text)) + text.encode("utf-16-le")


def _file(*rows: bytes) -> bytes:
    return struct.pack("<I", len(rows)) + b"".join(rows)


def _layout_3_row(tier: int, condition: str) -> bytes:
    texts = b"".join(_str8(text) for text in _TEXTS)
    return struct.pack("<IBqq", tier, tier, 5000, 155_000) + _str16(condition) + texts


_LAYOUT_3 = _file(_layout_3_row(0, ""), _layout_3_row(1, _CONDITION))
_LAYOUT_2 = _file(
    struct.pack("<Bqq", 0, 5000, 155_000) + _str16(""),
    struct.pack("<Bqq", 1, 5000, 155_000) + _str16(_CONDITION),
)
_LAYOUT_1 = _file(
    struct.pack("<Iq", 0, 5000) + _str16("") + struct.pack("<II", _NO_RATIO, _NO_RATIO),
    struct.pack("<Iq", 1, 5000) + _str16(_CONDITION) + struct.pack("<II", 10_000, 20_000),
)
_FILES = {3: _LAYOUT_3, 2: _LAYOUT_2, 1: _LAYOUT_1}


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout {layout.number}")
def test_each_layout_reads_its_own_file(layout) -> None:
    data = _FILES[layout.number]
    fields = {*layout.head_fields, *layout.tail_fields, *layout.text_fields, "rank_upgrade_condition"}

    for client in (layout.clients[0].first, None):
        set_handler_client(client)
        records = parse_battletier_records(data)
        assert [r["tier"] for r in records] == [0, 1]
        assert [r["rank_minus_point"] for r in records] == [5000, 5000]
        assert [r["rank_upgrade_condition"] for r in records] == ["", _CONDITION]
        assert all(set(r) == fields for r in records)


def test_layout_3_reads_its_texts_in_order() -> None:
    record = parse_battletier_records(_LAYOUT_3)[1]
    assert tuple(record[field] for field in LAYOUTS[0].text_fields) == _TEXTS


def test_a_tier_without_a_ratio_shows_a_dash() -> None:
    handler = BattleTierHandler()
    records = parse_battletier_records(_LAYOUT_1)
    first, second = (handler.cells(record) for record in records)
    assert first[3:5] == ["-", "-"] and second[3:5] == ["1%", "2%"]


@pytest.mark.parametrize("data", [*(data[:-1] for data in _FILES.values()), _LAYOUT_3 + b"\x00"])
def test_a_wrong_size_gives_the_error_record(data: bytes) -> None:
    with pytest.raises(ValueError):
        parse_battletier_records(data)
    (record,) = BattleTierHandler().get_records(data, _ENTRY, {})
    assert FILE_NAME in record["_error"]


def test_the_index_is_keyed_by_the_tier() -> None:
    data = struct.pack("<I", 1) + struct.pack("<III", 1, 8, 25)
    (record,) = battle_tier_offset_handler().get_records(data, _ENTRY, {})
    assert record == {"tier": 1, "data_offset": 8, "data_size": 25}
