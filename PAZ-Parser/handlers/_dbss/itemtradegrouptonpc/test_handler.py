from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from tests.fixtures import load_binary_fixture
from tests.framework import (
    CaseInput,
    DeclaredCount,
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

from bdo_preview import set_handler_client
from _bss.stringtable.parser import parse_key_hashes
from _dbss.itemenchant.parser import parse_itemenchant_records
from _common.pabr_offset import parse_bare_offset_rows
from tests.offset_rows import index_key
from .commerce_types import COMMERCE_TYPES, KEY_HASHES, RESOURCE_SHEET
from .parser import (
    FILE_NAME,
    OFFSET_FILE,
    parse_itemtradegrouptonpc_records,
)


# The Layout 1 entry after its condition string.
_LAYOUT_1_TAIL_SIZE = 0x6D
# The Layout 2 and 3 entry after its character_id, and the u32 item count after a group's character_id.
_ENTRY_BODY_SIZE = 125
_ITEM_COUNT_SIZE = 4
# Bahar <Trade Manager> in Velia.
_BAHAR = 40010
_MUDSKIPPER = 8201
_SEAFOOD = 8
_COUNT_OFFSET = 0


def _offset_entries(companion: str) -> DeclaredCount:
    """Item entries the offset table declares: each group's size minus its header, in entries."""

    def read(source: CaseInput) -> int:
        total = 0
        index = source.file(companion)
        key_size = index_key(index).size
        entry_size = key_size + _ENTRY_BODY_SIZE
        for row in parse_bare_offset_rows(index):
            body = row.size - key_size - _ITEM_COUNT_SIZE
            if body < 0 or body % entry_size:
                raise AssertionError(f"group {row.entry_id} is {row.size} bytes, not whole {entry_size}-byte entries")
            total += body // entry_size
        return total

    return read


CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={OFFSET_FILE: OFFSET_FILE},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["name", "item_name", "commerce_type_name"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(
            required_keys=[
                "character_id",
                "name",
                "item_id",
                "item_name",
                "icon_path",
                "commerce_type",
                "commerce_type_name",
                "trade_group_type",
                "is_sell_to_npc",
                "territory_supply_no",
                "trade_type",
                "price_type",
            ]
        ),
        DeclaredCountTest(declared=_offset_entries(OFFSET_FILE)),
        RangeTest(col="commerce_type", min_val=min(COMMERCE_TYPES), max_val=max(COMMERCE_TYPES)),
        TargetTest(col="character_id", value=_BAHAR, expected={"character_id": _BAHAR, "name": "Bahar"}),
        # A fish is Seafood in the item tooltip.
        TargetTest(
            col="item_id",
            value=_MUDSKIPPER,
            expected={"item_name": "Mudskipper", "commerce_type": _SEAFOOD, "commerce_type_name": "Seafood"},
        ),
        UserLanguageTest(fields=["name", "item_name", "commerce_type_name"]),
    ],
)

OFFSET_CASE = HandlerCase(
    handler_name=OFFSET_FILE,
    data_file=OFFSET_FILE,
    companion_files={},
    loc_file=None,
    uses_loc=False,
    loc_fields=[],
    internal_path=f"gamecommondata/binary/{OFFSET_FILE}",
    tests=[
        SchemaTest(required_keys=["character_id", "offset", "size"]),
        DeclaredCountTest(declared=header_count(offset=_COUNT_OFFSET)),
        TargetTest(col="character_id", value=_BAHAR, expected={"character_id": _BAHAR}),
    ],
)


@pytest.fixture(scope="module")
def trade_group_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.fixture(scope="module")
def offset_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_OFFSET_RESULT", None)
    if result is None:
        result = run_case(replace(OFFSET_CASE, tests=[]))
        request.module._OFFSET_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_itemtradegrouptonpc_dbss(spec: Any, trade_group_result: HandlerResult) -> None:
    trade_group_result.check(spec)


@pytest.mark.parametrize("spec", OFFSET_CASE.tests, ids=case_id)
def test_itemtradegrouptonpcoffset_dbss(spec: Any, offset_result: HandlerResult) -> None:
    offset_result.check(spec)


def test_group_count_matches_the_offset_table() -> None:
    data = load_binary_fixture(FILE_NAME)
    rows = parse_bare_offset_rows(load_binary_fixture(OFFSET_FILE))
    assert struct.unpack_from("<I", data, _COUNT_OFFSET)[0] == len(rows)


def test_every_offset_row_points_at_its_group() -> None:
    data = load_binary_fixture(FILE_NAME)
    index = load_binary_fixture(OFFSET_FILE)
    key = index_key(index)
    header = struct.Struct(f"{key.format}I")
    for row in parse_bare_offset_rows(index):
        character_id, item_count = header.unpack_from(data, row.offset)
        assert character_id == row.entry_id
        assert row.size == header.size + item_count * (key.size + _ENTRY_BODY_SIZE)


def test_commerce_type_hashes_match_stringtable() -> None:
    hashes = parse_key_hashes(load_binary_fixture("stringtable.bss"), RESOURCE_SHEET)
    wrong = {
        key: (key_hash, hashes.get(key))
        for key, key_hash in KEY_HASHES[RESOURCE_SHEET].items()
        if hashes.get(key) != key_hash
    }
    assert not wrong, f"category name hashes differ from stringtable.bss (stored, file): {wrong}"


def _entry(character_id: int, item_id: int, commerce_type: int, key_code: str = "H") -> bytes:
    body = bytearray(_ENTRY_BODY_SIZE)
    struct.pack_into("<I", body, 0, item_id)
    body[0x35] = 1  # is_sell_to_npc
    body[0x7B] = commerce_type
    return struct.pack(f"<{key_code}", character_id) + bytes(body)


def _group(character_id: int, *entries: bytes, key_code: str = "H") -> bytes:
    return struct.pack(f"<{key_code}I", character_id, len(entries)) + b"".join(entries)


def _table(*groups: bytes) -> bytes:
    return struct.pack("<I", len(groups)) + b"".join(groups)


@pytest.mark.parametrize("key", ["I", "H"], ids=["layout 3", "layout 2"])
def test_a_small_table_reads_back(key: str) -> None:
    data = _table(
        _group(40010, _entry(40010, 810442, 2, key), key_code=key),
        _group(40075, _entry(40075, 8201, 8, key), _entry(40075, 55001, 6, key), key_code=key),
    )
    records = parse_itemtradegrouptonpc_records(data)
    assert [(r["character_id"], r["item_id"], r["commerce_type"], r["is_sell_to_npc"]) for r in records] == [
        (40010, 810442, 2, 1),
        (40075, 8201, 8, 1),
        (40075, 55001, 6, 1),
    ]


def test_an_empty_group_reads_back() -> None:
    assert parse_itemtradegrouptonpc_records(_table(_group(40010))) == []


@pytest.mark.parametrize(
    "data",
    [
        b"",
        _table(_group(40010, _entry(40010, 810442, 2)))[:-1],
        _table(_group(40010, _entry(40010, 810442, 2))) + b"\x00",
        _table(_group(40010, _entry(40026, 810444, 4))),
        struct.pack("<I", 1),
    ],
    ids=["no_count", "short_entry", "trailing_bytes", "entry_of_another_character", "missing_group"],
)
def test_a_broken_table_raises(data: bytes) -> None:
    with pytest.raises(ValueError):
        parse_itemtradegrouptonpc_records(data)


def test_every_trade_group_code_has_a_label(trade_group_result: HandlerResult) -> None:
    """A code the labels in `_common/lang/` lack would show as a bare number."""
    bare = {
        record["trade_group_type"]
        for record in trade_group_result.records
        if record["trade_group_text"] == str(record["trade_group_type"])
    }

    assert not bare, f"trade group codes without a label: {sorted(bare)}"


def test_every_entry_is_sold_to_the_npc(trade_group_result: HandlerResult) -> None:
    """The server's `SellingToNpc_Table` loader sets the flag on every row it reads."""
    not_set = {(r["character_id"], r["item_id"]) for r in trade_group_result.records if r["is_sell_to_npc"] != 1}

    assert not not_set, f"entries without is_sell_to_npc: {sorted(not_set)[:10]}"


def test_trade_type_is_the_item_trade_type() -> None:
    """The server copies the item's `TradeType` into the entry; `itemenchant.dbss` stores it only on trade goods."""
    item_trade_types = {
        r["item_id"]: r["trade_type"] or 0
        for r in parse_itemenchant_records(
            load_binary_fixture("itemenchant.dbss"), load_binary_fixture("itemenchantoffset.dbss")
        )
    }
    differ = {
        (r["item_id"], r["trade_type"], item_trade_types.get(r["item_id"]))
        for r in parse_itemtradegrouptonpc_records(load_binary_fixture(FILE_NAME))
        if r["trade_type"] != item_trade_types.get(r["item_id"])
    }

    assert not differ, f"entries whose trade_type differs from the item's (item, entry, item's): {sorted(differ)[:10]}"


def _layout_1_entry(character_id: int, item_id: int, condition: str, commerce_type: int) -> bytes:
    encoded = condition.encode("utf-16-le")
    tail = bytearray(_LAYOUT_1_TAIL_SIZE)
    tail[0x29] = 1  # is_sell_to_npc
    struct.pack_into("<H", tail, 0x5D, 111)  # territory_supply_no
    tail[0x6B] = commerce_type
    return struct.pack("<HIQ", character_id, item_id, len(encoded) // 2) + encoded + bytes(tail)


def test_layout_1_entries_carry_their_condition() -> None:
    data = _table(
        _group(40010, _layout_1_entry(40010, 55102, "!checkTerritory(229)", 2)),
        _group(40075, _layout_1_entry(40075, 8201, "", 8)),
    )
    records = parse_itemtradegrouptonpc_records(data)
    assert [(r["character_id"], r["item_id"], r["condition"], r["commerce_type"]) for r in records] == [
        (40010, 55102, "!checkTerritory(229)", 2),
        (40075, 8201, "", 8),
    ]
    assert {(r["is_sell_to_npc"], r["territory_supply_no"]) for r in records} == {(1, 111)}


def test_layout_2_does_not_store_the_layout_1_fields() -> None:
    (record,) = parse_itemtradegrouptonpc_records(_table(_group(40010, _entry(40010, 810442, 2))))
    assert (record["condition"], record["territory_trade_no"], record["is_for_magnate"]) == (None, None, None)


def test_client_1784_tries_layout_1_first() -> None:
    set_handler_client(1784)

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 1: .*; Layout 2: "):
        parse_itemtradegrouptonpc_records(struct.pack("<I", 1))
