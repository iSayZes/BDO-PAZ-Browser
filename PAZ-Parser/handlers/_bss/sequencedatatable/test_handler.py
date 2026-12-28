from __future__ import annotations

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
    UserLanguageTest,
    case_id,
    header_count,
    run_case,
)

from _bss.sequence_scripts.reader import CUTSCENE_FILE_SUFFIX, SCRIPT_FIELDS, cutscene_file_hash
from .parser import FILE_NAME, parse_sequencedatatable_records


_PABR_COUNT_OFFSET = 4
# The first Duvencrune tutorial cutscene, the row the 2022 sheet also holds.
_FIRST_TUTORIAL = "CS_Tutorial_01_EternalWinter_0000.pas"
_DUVENCRUNE_MOUNTAIN = 890

CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["region_name"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=[
            "region_key", "file_name_hash", "cutscene_file_name", *SCRIPT_FIELDS,
            "skip_key", "is_reserved_cut_scene", "region_name",
        ]),
        DeclaredCountTest(declared=header_count(offset=_PABR_COUNT_OFFSET)),
        TargetTest(col="cutscene_file_name", value=_FIRST_TUTORIAL, expected={"region_key": _DUVENCRUNE_MOUNTAIN}),
        RangeTest(col="is_reserved_cut_scene", min_val=0, max_val=1),
        UserLanguageTest(fields=["region_name"]),
    ],
)


@pytest.fixture(scope="module")
def sequence_data_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_sequencedatatable_bss(spec: Any, sequence_data_result: HandlerResult) -> None:
    sequence_data_result.check(spec)


def test_file_name_hash_is_the_name_hash(sequence_data_result: HandlerResult) -> None:
    """`file_name_hash` is the ASCII key hash of `cutscene_file_name` without `.pas`."""
    for r in sequence_data_result.records:
        assert r["cutscene_file_name"].endswith(CUTSCENE_FILE_SUFFIX), r["cutscene_file_name"]
        assert r["file_name_hash"] == cutscene_file_hash(r["cutscene_file_name"]), r["cutscene_file_name"]


def test_file_names_and_skip_keys_are_unique(sequence_data_result: HandlerResult) -> None:
    for field in ("cutscene_file_name", "skip_key"):
        values = [r[field] for r in sequence_data_result.records]
        assert len(values) == len(set(values)), field


@pytest.mark.parametrize(("tail", "reserved"), [(b"\x01", 1), (b"", None)], ids=["layout 2", "layout 1"])
def test_each_layout_reads_its_rows(tail: bytes, reserved: int | None) -> None:
    """Clients 1927 to 2005 have rows without `is_reserved_cut_scene`."""
    row = struct.pack("<HI4II", _DUVENCRUNE_MOUNTAIN, 0x11, 0, 1, 1, 1, 43) + tail
    body = b"PABR" + struct.pack("<I", 2) + row * 2
    strings = b"".join(struct.pack("<BI", 0, len(text)) + text for text in (b"CS_A.pas", b""))
    data = body + struct.pack("<I", 2) + strings + struct.pack("<II", len(body), 0)

    records = parse_sequencedatatable_records(data)

    assert [(r["cutscene_file_name"], r["skip_key"], r["is_reserved_cut_scene"]) for r in records] == [
        ("CS_A.pas", 43, reserved),
    ] * 2
