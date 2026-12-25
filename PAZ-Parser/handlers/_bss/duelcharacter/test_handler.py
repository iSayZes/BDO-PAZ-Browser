from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from tests.framework import DeclaredCountTest, HandlerCase, HandlerResult, SchemaTest, case_id, run_case

from _bss.duelcharacter.parser import FILE_NAME, parse_duelcharacter_records


# The file is one fixed record.
_ONE_RECORD = 1
_FIXED_FIELDS = 14

CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["item_copy_quest_text", "need_item_for_copy_text", "need_item_for_individual_copy_text"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(
            required_keys=[
                "item_copy_quest",
                "need_item_for_copy",
                "need_item_for_individual_copy",
                "unknown_0c",
                "unknown_38_count",
                "unknown_38",
                "item_copy_quest_text",
                "need_item_for_copy_text",
                "need_item_for_individual_copy_text",
            ]
        ),
        DeclaredCountTest(declared=lambda _source: _ONE_RECORD),
    ],
)


@pytest.fixture(scope="module")
def duel_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_duelcharacter_bss(spec: Any, duel_result: HandlerResult) -> None:
    duel_result.check(spec)


def test_quest_and_items_resolve_to_names(duel_result: HandlerResult) -> None:
    # Checks the three named fields: a quest title and two item names, not bare IDs.
    record = duel_result.records[0]
    assert not record["item_copy_quest_text"].startswith("(")
    assert record["need_item_for_copy_text"] != str(record["need_item_for_copy"])
    assert record["need_item_for_individual_copy_text"] != str(record["need_item_for_individual_copy"])


@pytest.mark.parametrize("values", [[32, 24], [8, 34, 35]], ids=["client 3537", "client 3561"])
def test_the_last_list_ends_the_file(values: list[int]) -> None:
    data = struct.pack(f"<{_FIXED_FIELDS}I", 349098, *[0] * (_FIXED_FIELDS - 2), len(values)) + bytes(values)

    (record,) = parse_duelcharacter_records(data)

    assert (record["item_copy_quest"], record["unknown_38_count"], record["unknown_38"]) == (349098, len(values), values)
    with pytest.raises(ValueError):
        parse_duelcharacter_records(data + b"\x00")
    with pytest.raises(ValueError):
        parse_duelcharacter_records(data[:-1])
