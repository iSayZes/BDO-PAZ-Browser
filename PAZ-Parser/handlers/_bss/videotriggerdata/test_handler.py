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
    RangeTest,
    SchemaTest,
    TargetTest,
    case_id,
    header_count,
    run_case,
)

from _bss.sequence_scripts.reader import SCRIPT_FIELDS
from _common.string_hash import ascii_key_hash
from .handler import VideoTriggerDataBssHandler
from .parser import FILE_NAME, parse_videotriggerdata_records


_PABR_COUNT_OFFSET = 4
# The video of `ui_movie/pc/intro/intro.bk2`.
_INTRO = "Intro"

CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file=None,
    uses_loc=False,
    loc_fields=[],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=[
            "video_name_hash", "video_name", "folder", *SCRIPT_FIELDS, "position", "video_name_hash_dup",
            "radius", "contents_group_open", "unknown_30",
        ]),
        DeclaredCountTest(declared=header_count(offset=_PABR_COUNT_OFFSET)),
        TargetTest(col="video_name", value=_INTRO, expected={"video_name_hash": ascii_key_hash(_INTRO)}),
        RangeTest(col="unknown_30", min_val=0, max_val=1),
    ],
)


@pytest.fixture(scope="module")
def video_trigger_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_videotriggerdata_bss(spec: Any, video_trigger_result: HandlerResult) -> None:
    video_trigger_result.check(spec)


def test_both_hashes_are_the_name_hash(video_trigger_result: HandlerResult) -> None:
    """`video_name_hash` and its copy are the ASCII key hash of `video_name`."""
    for r in video_trigger_result.records:
        assert r["video_name_hash"] == ascii_key_hash(r["video_name"]), r["video_name"]
        assert r["video_name_hash_dup"] == r["video_name_hash"], r["video_name"]


def test_contents_groups_are_decimal_keys(video_trigger_result: HandlerResult) -> None:
    for r in video_trigger_result.records:
        assert r["contents_group_open"] == "" or r["contents_group_open"].isdigit(), r["video_name"]


@pytest.mark.parametrize(("folder", "cell"), [("Edania2", "Edania2"), (None, "-")])
def test_the_folder_column_shows_the_folder_or_the_empty_marker(folder: str | None, cell: str) -> None:
    handler = VideoTriggerDataBssHandler()
    handler.lang = "en"
    record = {
        "video_name": "PEDU2_C6A", "folder": folder, "contents_group_open": "2186", "position_text": "1, 2, 3",
        "radius": 1100.0, "start_condition": "", "start_execute": "", "end_execute": "",
    }
    html = handler.render_records_page([record], 0, 1)
    # The folder is the second column, after the video.
    assert "Folder" in html and re.findall(r"<td[^>]*>(.*?)</td>", html)[1] == cell


_STRINGS = ["Intro", "", "acceptQuest(21125,4);", "9", "Edania2/PEDU2_C6A"]


def _pabr(row: bytes) -> bytes:
    """A one-row PABR file with `_STRINGS` as its UTF-8 string table."""
    body = struct.pack("<I", 1) + row
    table = struct.pack("<I", len(_STRINGS)) + b"".join(
        struct.pack("<BI", 0, len(text.encode())) + text.encode() for text in _STRINGS
    )
    return b"PABR" + body + table + struct.pack("<II", 4 + len(body), 0)


def _row(head_refs: tuple[int, ...]) -> bytes:
    name_hash = ascii_key_hash(_INTRO)
    refs = struct.pack(f"<{len(head_refs)}I", *head_refs)
    return struct.pack("<I", name_hash) + refs + struct.pack("<3fIfIB", 1.0, 2.0, 3.0, name_hash, 2000.0, 3, 1)


@pytest.mark.parametrize(
    ("head_refs", "folder"),
    [((0, 0, 1, 2, 1), "Intro"), ((0, 1, 2, 1), None)],
    ids=["layout3", "layout2"],
)
def test_both_row_sizes_read_back(head_refs: tuple[int, ...], folder: str | None) -> None:
    (record,) = parse_videotriggerdata_records(_pabr(_row(head_refs)))
    assert (record["video_name"], record["folder"], record["start_execute"]) == (_INTRO, folder, "acceptQuest(21125,4);")
    assert (record["position"], record["contents_group_open"], record["unknown_30"]) == ([1.0, 2.0, 3.0], "9", 1)


@pytest.mark.parametrize("unknown_30", [1, None], ids=["layout2", "layout1"])
def test_the_folder_in_front_of_the_name_goes_to_the_folder_field(unknown_30: int | None) -> None:
    flag = b"" if unknown_30 is None else bytes([unknown_30])
    (record,) = parse_videotriggerdata_records(_pabr(_row((4, 1, 2, 1))[:-1] + flag))
    assert (record["folder"], record["video_name"], record["unknown_30"]) == ("Edania2", "PEDU2_C6A", unknown_30)
    assert (record["radius"], record["contents_group_open"]) == (2000.0, "9")
