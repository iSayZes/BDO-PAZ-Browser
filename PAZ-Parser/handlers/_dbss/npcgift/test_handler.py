from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import replace
from typing import Any

import pytest

from tests.framework import (
    CaseInput,
    DeclaredCount,
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    SchemaTest,
    TargetTest,
    case_id,
    header_count,
    run_case,
)

from _common.pabr_offset import parse_bare_offset_rows
from .parser import parse_npcgift_records, parse_npcgiftdata_records


# The first record follows the 4-byte count, and its offset skips the npc_id.
_FIRST_NPC = 40012
_GIFT_COUNT_SIZE = 4
_GIFT_ROW_SIZE = 12


def _offset_gift_rows(companion: str) -> DeclaredCount:
    """Gift rows the offset file declares: each record's `data_size` is a u32
    gift count plus 12 bytes per gift."""

    def read(source: CaseInput) -> int:
        total = 0
        for row in parse_bare_offset_rows(source.file(companion)):
            gift_bytes = row.size - _GIFT_COUNT_SIZE
            if gift_bytes < 0 or gift_bytes % _GIFT_ROW_SIZE:
                raise AssertionError(f"data_size {row.size} is not a gift count plus 12-byte gift rows")
            total += gift_bytes // _GIFT_ROW_SIZE
        return total

    return read


GIFT_CASE = HandlerCase(
    handler_name="npcgift.dbss",
    data_file="npcgift.dbss",
    companion_files={"npcgiftoffset.dbss": "npcgiftoffset.dbss"},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["NPC Name", "Item Name"],
    internal_path="gamecommondata/binary/npcgift.dbss",
    tests=[
        SchemaTest(
            required_keys=[
                "npc_id",
                "npc_name",
                "item_id",
                "item_name",
                "intimacy_min",
                "intimacy_max",
                "icon_path",
            ],
        ),
        DeclaredCountTest(declared=_offset_gift_rows("npcgiftoffset.dbss")),
        TargetTest(
            col="item_id",
            value=24626,
            expected={
                "npc_id": 40012,
                "npc_name": "Crio",
                "item_name": "King Clam Wall Ornament",
                "icon_path": (
                    "ui_texture/icon/new_icon/product_icon_png/00024626.png"
                ),
            },
        ),
        TargetTest(
            col="item_id",
            value=16102,
            expected={
                "npc_id": 44019,
                "npc_name": "Deve",
                "item_name": "Transparent Empty Bottle",
            },
        ),
    ],
)

GIFT_DATA_CASE = HandlerCase(
    handler_name="npcgiftdata.dbss",
    data_file="npcgiftdata.dbss",
    companion_files={"npcgiftdataoffset.dbss": "npcgiftdataoffset.dbss"},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["NPC Name", "Dialogue"],
    internal_path="gamecommondata/binary/npcgiftdata.dbss",
    tests=[
        SchemaTest(required_keys=["npc_id", "npc_name", "money_rate", "dialogue", "dialogue_source"]),
        DeclaredCountTest(declared=header_count()),
        TargetTest(
            col="npc_id",
            value=40012,
            expected={
                "npc_name": "Crio",
                "dialogue": "Thanks. Queek!",
                "dialogue_source": "loc",
            },
        ),
        TargetTest(
            col="npc_id",
            value=44019,
            expected={"npc_name": "Deve", "dialogue_source": "loc"},
        ),
    ],
)

OFFSET_CASES = [
    HandlerCase(
        handler_name="npcgiftoffset.dbss",
        data_file="npcgiftoffset.dbss",
        companion_files={},
        loc_file=None,
        uses_loc=False,
        loc_fields=[],
        internal_path="gamecommondata/binary/npcgiftoffset.dbss",
        tests=[
            SchemaTest(required_keys=["npc_id", "data_offset", "data_size"]),
            DeclaredCountTest(declared=header_count()),
        ],
    ),
    HandlerCase(
        handler_name="npcgiftdataoffset.dbss",
        data_file="npcgiftdataoffset.dbss",
        companion_files={},
        loc_file=None,
        uses_loc=False,
        loc_fields=[],
        internal_path="gamecommondata/binary/npcgiftdataoffset.dbss",
        tests=[
            SchemaTest(required_keys=["npc_id", "data_offset", "data_size"]),
            DeclaredCountTest(declared=header_count()),
        ],
    ),
]


def _cached_result(request: Any, attr: str, case: HandlerCase) -> HandlerResult:
    result = getattr(request.module, attr, None)
    if result is None:
        result = run_case(replace(case, tests=[]))
        setattr(request.module, attr, result)
    return result


@pytest.fixture(scope="module")
def gift_result(request: Any) -> HandlerResult:
    return _cached_result(request, "_GIFT_RESULT", GIFT_CASE)


@pytest.fixture(scope="module")
def gift_data_result(request: Any) -> HandlerResult:
    return _cached_result(request, "_GIFT_DATA_RESULT", GIFT_DATA_CASE)


@pytest.mark.parametrize("spec", GIFT_CASE.tests, ids=case_id)
def test_npcgift_dbss(spec: Any, gift_result: HandlerResult) -> None:
    gift_result.check(spec)


@pytest.mark.parametrize("spec", GIFT_DATA_CASE.tests, ids=case_id)
def test_npcgiftdata_dbss(spec: Any, gift_data_result: HandlerResult) -> None:
    gift_data_result.check(spec)


@pytest.mark.parametrize("case", OFFSET_CASES, ids=lambda case: case.handler_name)
def test_npcgift_offsets(case: HandlerCase) -> None:
    result = run_case(replace(case, tests=[]))
    for spec in case.tests:
        result.check(spec)
    (first,) = [record for record in result.records if record["npc_id"] == _FIRST_NPC]
    assert first["data_offset"] in (4 + 2, 4 + 4)


@pytest.mark.parametrize("key", ["I", "H"], ids=["layout 2", "layout 1"])
def test_both_key_widths_read_the_same_records(key: str) -> None:
    gifts = struct.pack("<I", 1) + struct.pack(f"<{key}I", _FIRST_NPC, 1) + struct.pack("<III", 7023, 5, 6)
    (gift,) = parse_npcgift_records(gifts)
    assert (gift["npc_id"], gift["item_id"], gift["intimacy_min"], gift["intimacy_max"]) == (_FIRST_NPC, 7023, 5, 6)

    reply = "ab"
    dialogue = struct.pack("<I", 1) + struct.pack(f"<{key}IQ", _FIRST_NPC, 70, len(reply)) + reply.encode("utf-16-le") + bytes(4)
    assert [(row["npc_id"], row["money_rate"]) for row in parse_npcgiftdata_records(dialogue)] == [(_FIRST_NPC, 70)]


def test_layout_1_takes_the_npc_from_the_offset_file() -> None:
    offsets = struct.pack("<IHII", 1, _FIRST_NPC, 4, 16)
    gifts = struct.pack("<II", 1, 1) + struct.pack("<III", 7023, 5, 5)
    assert [row["npc_id"] for row in parse_npcgift_records(gifts, offsets)] == [_FIRST_NPC]
    with pytest.raises(ValueError, match="offset file is missing"):
        parse_npcgift_records(gifts)

    dialogue = struct.pack("<IIQ", 1, 70, 1) + "a".encode("utf-16-le") + bytes(4)
    assert [row["npc_id"] for row in parse_npcgiftdata_records(dialogue, offsets)] == [_FIRST_NPC]


@pytest.mark.parametrize("parse", [parse_npcgift_records, parse_npcgiftdata_records])
def test_a_cut_file_raises(parse: Callable[[bytes], list]) -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse(struct.pack("<I", 1) + bytes(5))
