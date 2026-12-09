from __future__ import annotations

from dataclasses import replace
from typing import Any

import pytest

from _common.string_hash import key_hash
from tests.fixtures import load_binary_fixture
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
from .parser import MANAGER_FILE_NAME, VARIANT_COUNT, build_text_bind_kr_index, parse_textbind_records

# Quest 4470 / 3 of the Growth Pass names this text (docs/file-formats/dbss/textbind_dbss.md).
_GROWTH_PASS_NAME = "GROWTHPASS_PC_CONSOLE_SEP1"
_GROWTH_PASS_KEY = key_hash(_GROWTH_PASS_NAME)


def _text_bind_record(record: dict) -> dict:
    return {
        "Key": record["key"],
        "Text": record["text"],
        "Korean": record["korean"],
        "Variant1": record["variant_1"],
        "UnknownPreVariant3": record["unknown_pre_variant_3"],
    }


# The live client ships textbind.dbss under its client 3537 name, without textbindoffset.dbss.
TEXTBIND_CASE = HandlerCase(
    handler_name=MANAGER_FILE_NAME,
    data_file=MANAGER_FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["Text", "Variant1"],
    internal_path=f"gamecommondata/binary/{MANAGER_FILE_NAME}",
    record_mapper=_text_bind_record,
    tests=[
        SchemaTest(required_keys=["Key", "Text", "Korean", "Variant1", "UnknownPreVariant3"]),
        DeclaredCountTest(declared=header_count()),
        RangeTest(col="UnknownPreVariant3", min_val=0, max_val=0),
        # Variant 0 is the PC text, variant 1 the console one.
        TargetTest(
            col="Key",
            value=_GROWTH_PASS_KEY,
            expected={"Text": "[Menu] Quick Hotkey Settings", "Variant1": "[Menu] Ring Menu Setting"},
        ),
    ],
)

@pytest.fixture(scope="module")
def textbind_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_TEXTBIND_RESULT", None)
    if result is None:
        result = run_case(replace(TEXTBIND_CASE, tests=[]))
        request.module._TEXTBIND_RESULT = result
    return result


@pytest.mark.parametrize("spec", TEXTBIND_CASE.tests, ids=case_id)
def test_textbind_dbss(spec: Any, textbind_result: HandlerResult) -> None:
    textbind_result.check(spec)


def test_every_record_has_four_variants_and_a_pc_text() -> None:
    records = parse_textbind_records(load_binary_fixture(MANAGER_FILE_NAME))

    assert all(len(record.variants) == VARIANT_COUNT for record in records)
    assert all(record.variants[0] for record in records)


def test_korean_index_holds_the_pc_text() -> None:
    index = build_text_bind_kr_index(load_binary_fixture(MANAGER_FILE_NAME))

    assert "간편 단축키 설정" in index[_GROWTH_PASS_KEY]
