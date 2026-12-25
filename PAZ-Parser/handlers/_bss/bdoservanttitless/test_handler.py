from __future__ import annotations

import re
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
    UserLanguageTest,
    case_id,
    header_count,
    run_case,
)

from bdo_preview import set_handler_client
from _bss.bdoservanttitless.handler import BdoServantTitlesBssHandler
from _bss.bdoservanttitless.parser import CONTENTS_OPTION, parse_bdoservanttitless_records


# PABR magic, then the u32 record count.
_COUNT_OFFSET = 4
_NUMBER = re.compile(r"\d+")

CASE = HandlerCase(
    handler_name="bdoservanttitless.bss",
    data_file="bdoservanttitless.bss",
    companion_files={"characterstaticoffset.dbss": "characterstaticoffset.dbss"},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["name", "title"],
    internal_path="gamecommondata/binary/bdoservanttitless.bss",
    tests=[
        SchemaTest(
            required_keys=[
                "character_id",
                "name",
                "title_name",
                "title_kr",
                "title",
                "has_character_row",
            ]
        ),
        DeclaredCountTest(declared=header_count(offset=_COUNT_OFFSET)),
        UserLanguageTest(fields=["title"]),
        # The horses checked in game by their Base Coat line (bdoservanttitless_bss.md).
        TargetTest(col="character_id", value=9953, expected={"title_kr": "품종 11번", "title": "Breed 11"}),
        TargetTest(col="character_id", value=31619, expected={"title_kr": "품종 13번", "title": "Breed 13"}),
    ],
)


@pytest.fixture(scope="module")
def titles_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_bdoservanttitless_bss(spec: Any, titles_result: HandlerResult) -> None:
    titles_result.check(spec)


def test_every_title_index_names_a_string(titles_result: HandlerResult) -> None:
    # Checks title_name: an index into the string table, never past it.
    assert all(r["title_kr"] for r in titles_result.records)


def test_loc_title_has_the_breed_number_of_the_string(titles_result: HandlerResult) -> None:
    # Checks the LOC type 111 join: "Breed N" for the row whose string is 품종 N번.
    for r in titles_result.records:
        assert _NUMBER.findall(r["title"]) == _NUMBER.findall(r["title_kr"]), r


def test_character_ids_are_unique(titles_result: HandlerResult) -> None:
    ids = [r["character_id"] for r in titles_result.records]
    assert len(ids) == len(set(ids))


def test_bad_magic_raises() -> None:
    with pytest.raises(ValueError):
        parse_bdoservanttitless_records(b"XXXX" + bytes(16))


def _pabr(rows: list[bytes], strings: list[str]) -> bytes:
    """A PABR file around `rows` with a wide-string table."""
    body = struct.pack("<I", len(rows)) + b"".join(rows)
    table = struct.pack("<I", len(strings)) + b"".join(
        struct.pack("<BI", 1, len(text) * 2) + text.encode("utf-16-le") for text in strings
    )
    return b"PABR" + body + table + struct.pack("<II", 4 + len(body), 0)


@pytest.mark.parametrize(
    ("row", "contents_option"),
    [
        (struct.pack("<II", 9953, 1), {}),
        (struct.pack("<HI", 9953, 1), {}),
        (struct.pack("<HII", 9953, 1, 258), {CONTENTS_OPTION: 258}),
        (struct.pack("<HHII", 9953, 9953, 1, 0), {CONTENTS_OPTION: 0}),
    ],
    ids=["layout4", "layout3", "layout2", "layout1"],
)
def test_every_row_size_reads_back(row: bytes, contents_option: dict) -> None:
    (record,) = parse_bdoservanttitless_records(_pabr([row], ["품종 1번", "품종 11번"]))
    assert record == {"character_id": 9953, "title_name": 1, "title_kr": "품종 11번", **contents_option}


def test_layout_1_rejects_a_repeated_character_that_differs() -> None:
    with pytest.raises(ValueError, match="repeats character 9952, expected 9953"):
        parse_bdoservanttitless_records(_pabr([struct.pack("<HHII", 9953, 9952, 0, 0)], ["품종 1번"]))


def test_client_1784_tries_layout_1_first() -> None:
    set_handler_client(1784)

    # Rows of 7 bytes fit no layout.
    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 1: .*; Layout 4: .*; Layout 3: .*; Layout 2: "):
        parse_bdoservanttitless_records(_pabr([bytes(7)], ["품종 1번"]))


@pytest.mark.parametrize(("contents_option", "shown"), [({}, False), ({CONTENTS_OPTION: 258}, True)])
def test_the_contents_option_column_shows_only_for_a_layout_that_has_it(contents_option: dict, shown: bool) -> None:
    handler = BdoServantTitlesBssHandler()
    handler.lang = "en"
    record = {"character_id": 9953, "name": "Horse", "title_name": 1, "title": "Breed 11",
              "has_character_row": True, **contents_option}
    html = handler.render_records_page([record], 0, 1)
    assert ("Contents Group" in html) == shown
