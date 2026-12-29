from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from bdo_preview import set_handler_client
from tests.framework import (
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    RangeTest,
    SchemaTest,
    TargetTest,
    case_id,
    header_count,
    run_case,
)

from _bss.specialenchantitem.parser import build_item_key_icon_index, parse_specialenchantitem_records
from _common.prefixed_string import find_prefixed_ascii
from _common.ui_texture import UI_TEXTURE_ICON_ROOT
from _dbss.itemenchant.parser import parse_itemenchantoffset_records


_ITEMENCHANT_FILE = "itemenchant.dbss"
_ITEMENCHANT_OFFSET_FILE = "itemenchantoffset.dbss"
_WEAPON_DIR = "ui_texture/icon/new_icon/06_pc_equipitem/00_common/01_weapon"
# Sovereign Longsword: levels 0 to 10, drawn as PRI to DEC above level 0.
_SOVEREIGN_LONGSWORD = 747201
_DEC = 10
_DEC_DISPLAY_LEVEL = 25

CASE = HandlerCase(
    handler_name="specialenchantitem.bss",
    data_file="specialenchantitem.bss",
    # Not read by the handler; the cross-check below compares every row with them.
    companion_files={
        _ITEMENCHANT_FILE: _ITEMENCHANT_FILE,
        _ITEMENCHANT_OFFSET_FILE: _ITEMENCHANT_OFFSET_FILE,
    },
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["name"],
    internal_path="gamecommondata/binary/specialenchantitem.bss",
    tests=[
        SchemaTest(
            required_keys=[
                "item_key",
                "item_id",
                "enchant_level",
                "display_level",
                "shown_as",
                "icon_path",
                "name_kr",
                "name",
                "is_godr_ayed",
                "family_name_exception",
                "hide_enchant_level",
            ],
        ),
        DeclaredCountTest(declared=header_count(offset=4)),
        RangeTest(col="is_godr_ayed", min_val=0, max_val=1),
        RangeTest(col="hide_enchant_level", min_val=0, max_val=1),
        TargetTest(
            col="item_key",
            value=_DEC << 24 | _SOVEREIGN_LONGSWORD,
            expected={
                "item_id": _SOVEREIGN_LONGSWORD,
                "enchant_level": _DEC,
                "display_level": _DEC_DISPLAY_LEVEL,
                "shown_as": "DEC",
                "icon_path": f"{_WEAPON_DIR}/00747201_02.dds",
                "name": "DEC: Sovereign Longsword",
            },
        ),
        TargetTest(
            col="item_key",
            value=_SOVEREIGN_LONGSWORD,
            expected={
                "enchant_level": 0,
                "display_level": None,
                "shown_as": "",
                "icon_path": f"{_WEAPON_DIR}/00747201.dds",
                "name": "Sovereign Longsword",
            },
        ),
    ],
)


@pytest.fixture(scope="module")
def specialenchantitem_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_specialenchantitem_bss(spec: Any, specialenchantitem_result: HandlerResult) -> None:
    specialenchantitem_result.check(spec)


def test_rows_follow_itemenchant_keys_and_icons(specialenchantitem_result: HandlerResult) -> None:
    """Every row is an itemenchant.dbss key, in its order, with that level block's icon."""
    source = specialenchantitem_result.source
    data = source.file(_ITEMENCHANT_FILE)
    offset_rows = parse_itemenchantoffset_records(source.file(_ITEMENCHANT_OFFSET_FILE))
    by_key = {row["key"]: row for row in offset_rows}
    order = {row["key"]: index for index, row in enumerate(offset_rows)}

    records = specialenchantitem_result.records
    assert all(r["item_key"] in by_key for r in records)
    positions = [order[r["item_key"]] for r in records]
    assert positions == sorted(positions)

    for record in records:
        row = by_key[record["item_key"]]
        start = row["data_offset"]
        strings = find_prefixed_ascii(data, start, start + row["data_size"])
        assert f"{UI_TEXTURE_ICON_ROOT}{strings[0].lower()}" == record["icon_path"], record["item_key"]


def test_item_key_icon_index_matches_the_icon_column(
    specialenchantitem_result: HandlerResult,
) -> None:
    """IndexKind.ITEM_KEY_ICON is this table's icons by item key."""
    index = build_item_key_icon_index(specialenchantitem_result.source.data)

    assert index == {r["item_key"]: r["icon_path"] for r in specialenchantitem_result.records}



def _pstr(text: str, is_wide: bool) -> bytes:
    payload = text.encode("utf-16-le" if is_wide else "ascii")
    return struct.pack("<BI", is_wide, len(payload)) + payload


def _file(flags: tuple[int, ...]) -> bytes:
    """One row that ends in `flags`, and its string table."""
    rows = struct.pack("<IBIII", _DEC << 24 | _SOVEREIGN_LONGSWORD, _DEC_DISPLAY_LEVEL, 0, 1, 0) + bytes(flags)
    body = b"PABR" + struct.pack("<I", 1) + rows
    strings = struct.pack("<I", 2) + _pstr("a.dds", False) + _pstr("\uac80", True)
    return body + strings + struct.pack("<II", len(body), 0)


@pytest.mark.parametrize(("flags", "is_godr_ayed"), [((1, 0), 0), ((1,), None)], ids=["layout 2", "layout 1"])
def test_each_layout_reads_its_row(flags: tuple[int, ...], is_godr_ayed: int | None) -> None:
    (record,) = parse_specialenchantitem_records(_file(flags))

    assert (record["item_id"], record["enchant_level"], record["name_kr"]) == (_SOVEREIGN_LONGSWORD, _DEC, "\uac80")
    assert (record["hide_enchant_level"], record["is_godr_ayed"]) == (1, is_godr_ayed)
    assert record["family_name_exception"] is None


@pytest.mark.parametrize(
    ("client", "flags"),
    [
        (1731, (1, None, None)),
        (1784, (1, None, None)),
        (1908, (1, None, None)),
        (1927, (None, 0, 1)),
        (None, (None, 0, 1)),
    ],
)
def test_the_client_picks_the_order_of_the_flags(client: int | None, flags: tuple[int | None, ...]) -> None:
    """A last byte of 1 is family_name_exception up to client 1908, is_godr_ayed on newer or unknown clients."""
    set_handler_client(client)

    (record,) = parse_specialenchantitem_records(_file((0, 1)))

    assert (record["family_name_exception"], record["hide_enchant_level"], record["is_godr_ayed"]) == flags
