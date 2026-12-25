from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from tests.framework import (
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    SchemaTest,
    case_id,
    header_count,
    run_case,
)

from bdo_preview import set_handler_client
from _bss.mansionpartinfo.parser import build_manor_part_icon_index, manor_part_key, parse_mansionpartinfo_records


_HOUSING_DIR = "ui_texture/icon/new_icon/03_etc/06_housing"
# Shimhyangje, a Land of the Morning Light manor with a wall and a floor blueprint.
_SHIMHYANGJE = 3842

CASE = HandlerCase(
    handler_name="mansionpartinfo.bss",
    data_file="mansionpartinfo.bss",
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["manor"],
    internal_path="gamecommondata/binary/mansionpartinfo.bss",
    tests=[
        SchemaTest(
            required_keys=[
                "character_id",
                "manor",
                "part_index",
                "icon_path",
                "unknown_02",
                "unknown_str",
            ],
        ),
        DeclaredCountTest(declared=header_count(offset=4)),
    ],
)


@pytest.fixture(scope="module")
def mansionpartinfo_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_mansionpartinfo_bss(spec: Any, mansionpartinfo_result: HandlerResult) -> None:
    mansionpartinfo_result.check(spec)


def test_shimhyangje_has_its_wall_and_floor(mansionpartinfo_result: HandlerResult) -> None:
    parts = [r for r in mansionpartinfo_result.records if r["character_id"] == _SHIMHYANGJE]

    assert {r["manor"] for r in parts} == {"Shimhyangje"}
    assert {r["icon_path"] for r in parts} == {
        f"{_HOUSING_DIR}/mantion_morning1_wall.dds",
        f"{_HOUSING_DIR}/mantion_morning1_floor.dds",
    }


def test_parts_are_unique_per_manor(mansionpartinfo_result: HandlerResult) -> None:
    keys = [(r["character_id"], r["part_index"]) for r in mansionpartinfo_result.records]
    assert len(keys) == len(set(keys))


def test_manor_part_icon_index_matches_the_icon_column(
    mansionpartinfo_result: HandlerResult,
) -> None:
    """IndexKind.MANOR_PART_ICON is this table's icons by manor_part_key()."""
    index = build_manor_part_icon_index(mansionpartinfo_result.source.data)

    assert index == {
        manor_part_key(r["character_id"], r["part_index"]): r["icon_path"]
        for r in mansionpartinfo_result.records
    }


def test_manor_part_key_keeps_the_character_in_the_low_half() -> None:
    assert manor_part_key(_SHIMHYANGJE, 1) & 0xFFFFFFFF == _SHIMHYANGJE
    assert manor_part_key(_SHIMHYANGJE, 1) >> 32 == 1


def _pabr_file(rows: bytes, row_count: int) -> bytes:
    """`rows` in the PABR frame with an empty string table."""
    body = b"PABR" + struct.pack("<I", row_count) + rows
    return body + struct.pack("<III", 0, len(body), 0)


def test_layout_1_opens_each_row_with_unknown_00() -> None:
    rows = struct.pack("<IHBBII", 4, 3815, 1, 0, 0, 0) + struct.pack("<IHBBII", 5, 3815, 1, 1, 0, 0)

    records = parse_mansionpartinfo_records(_pabr_file(rows, 2))

    assert [(r["unknown_00"], r["character_id"], r["part_index"], r["unknown_02"]) for r in records] == [
        (4, 3815, 0, 1),
        (5, 3815, 1, 1),
    ]


@pytest.mark.parametrize("key", ["I", "H"], ids=["layout 3", "layout 2"])
def test_the_newer_layouts_have_no_unknown_00(key: str) -> None:
    (record,) = parse_mansionpartinfo_records(_pabr_file(struct.pack(f"<{key}BBII", _SHIMHYANGJE, 1, 0, 0, 0), 1))
    assert (record["character_id"], record["unknown_00"]) == (_SHIMHYANGJE, None)


def test_client_1784_tries_layout_1_first() -> None:
    set_handler_client(1784)

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 1: .*; Layout 3: .*; Layout 2: "):
        parse_mansionpartinfo_records(_pabr_file(b"\x00" * 13, 1))
