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
    TargetTest,
    case_id,
    header_count,
    run_case,
)

from bdo_preview import set_handler_client
from _bss.groupcameradata.parser import build_cutscene_icon_index, parse_groupcameradata_records


_SYMBOL_DIR = "ui_texture/combine/icon/symbolicon"
# Send Off, the Balenos scene after the Cron Period Journal.
_SEND_OFF = 65

CASE = HandlerCase(
    handler_name="groupcameradata.bss",
    data_file="groupcameradata.bss",
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["title", "description", "quote"],
    internal_path="gamecommondata/binary/groupcameradata.bss",
    tests=[
        SchemaTest(
            required_keys=[
                "scene_id",
                "icon_path",
                "title_kr",
                "description_kr",
                "quote_kr",
                "title",
                "description",
                "quote",
            ],
        ),
        DeclaredCountTest(declared=header_count(offset=4)),
        TargetTest(
            col="scene_id",
            value=_SEND_OFF,
            expected={
                "icon_path": f"{_SYMBOL_DIR}/symbolicon_valenos.dds",
                "title_kr": "환송",
                "title": "Send Off",
            },
        ),
    ],
)


@pytest.fixture(scope="module")
def groupcameradata_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_groupcameradata_bss(spec: Any, groupcameradata_result: HandlerResult) -> None:
    groupcameradata_result.check(spec)


def test_scene_ids_are_unique(groupcameradata_result: HandlerResult) -> None:
    ids = [r["scene_id"] for r in groupcameradata_result.records]
    assert len(ids) == len(set(ids))


def test_every_scene_has_korean_text_and_an_icon(groupcameradata_result: HandlerResult) -> None:
    for record in groupcameradata_result.records:
        assert record["title_kr"] and record["description_kr"], record["scene_id"]
        assert record["icon_path"].startswith(f"{_SYMBOL_DIR}/"), record["scene_id"]


def test_cutscene_icon_index_matches_the_icon_column(groupcameradata_result: HandlerResult) -> None:
    """IndexKind.CUTSCENE_ICON is this table's icons by scene ID."""
    index = build_cutscene_icon_index(groupcameradata_result.source.data)

    assert index == {r["scene_id"]: r["icon_path"] for r in groupcameradata_result.records}


def _pstr(text: str) -> bytes:
    raw = text.encode("utf-8")
    return struct.pack("<BI", 0, len(raw)) + raw


def _file(row: bytes, between: bytes = b"") -> bytes:
    """A one-row PABR file with `between` after the row and four strings."""
    body = b"PABR" + struct.pack("<I", 1) + row + between
    table_start = len(body)
    strings = ["Title", "Recap", "Quote", "Icon/Quest/405_1.dds"]
    body += struct.pack("<I", len(strings)) + b"".join(_pstr(text) for text in strings)
    return body + struct.pack("<II", table_start, 0)


_ROW_FIELDS = struct.pack("<5I", 1, 0, 1, 2, 3)
_TITLES = ("Title", "Recap", "Quote")


@pytest.mark.parametrize("padding", [8, 4, 0], ids=["layout-4", "layout-3", "layout-2"])
def test_rows_of_every_width_read_the_same_fields(padding: int) -> None:
    (record,) = parse_groupcameradata_records(_file(_ROW_FIELDS + bytes(padding)))

    assert record["scene_id"] == 1
    assert (record["title_kr"], record["description_kr"], record["quote_kr"]) == _TITLES
    assert record["icon_path"] == "ui_texture/icon/quest/405_1.dds"


def test_layout_1_reads_past_the_voice_lines() -> None:
    line = struct.pack("<4I", 1, 1000, 0, 1)
    line_groups = struct.pack("<I", 1) + struct.pack("<I", 2) + line + line

    (record,) = parse_groupcameradata_records(_file(_ROW_FIELDS, line_groups))

    assert (record["scene_id"], record["title_kr"]) == (1, "Title")


def test_client_1784_tries_layout_1_first() -> None:
    set_handler_client(1784)

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 1: .*; Layout 4: "):
        parse_groupcameradata_records(_file(_ROW_FIELDS + bytes(2)))
