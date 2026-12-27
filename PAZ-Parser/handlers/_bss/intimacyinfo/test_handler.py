from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from _common.quest.dialog_key import dialog_key
from _dbss.detail_dialog.parser import parse_detail_dialog_records
from tests.fixtures import load_binary_fixture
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

from .parser import FILE_NAME, QUEST_TYPE, SHOP_TYPE, parse_intimacyinfo_records


# CppEnums.IntimacyInformationTypeInfo has six values, DlgCommonConditionOperatorType three.
_TYPE_COUNT = 6
_OPERATOR_COUNT = 3
_KNOWLEDGE_TYPE = 3
# Islin Bartali, the Velia innkeeper.
_ISLIN_BARTALI = 40001

CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["name"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=["character_key", "infos", "name", "entry_count", "entries_text"]),
        DeclaredCountTest(declared=header_count(offset=4)),
        TargetTest(col="character_key", value=_ISLIN_BARTALI, expected={"name": "Islin Bartali"}),
    ],
)


@pytest.fixture(scope="module")
def intimacy_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_intimacyinfo_bss(spec: Any, intimacy_result: HandlerResult) -> None:
    intimacy_result.check(spec)


def test_every_entry_belongs_to_its_npc() -> None:
    for record in parse_intimacyinfo_records(load_binary_fixture(FILE_NAME)):
        assert record["infos"], record["character_key"]
        for info in record["infos"]:
            assert info["character_key"] == record["character_key"]
            assert 0 <= info["type_index"] < _TYPE_COUNT
            assert 0 <= info["operator_type"] < _OPERATOR_COUNT


def test_only_quests_carry_a_quest_and_only_knowledge_a_knowledge_key() -> None:
    for record in parse_intimacyinfo_records(load_binary_fixture(FILE_NAME)):
        for info in record["infos"]:
            is_quest = info["type_index"] == QUEST_TYPE
            assert ("quest_group" in info) == is_quest
            assert ("dialog_index" in info) == (info["type_index"] not in (QUEST_TYPE, SHOP_TYPE))
            assert info["option_index"] >= (-1 if info["type_index"] == SHOP_TYPE else 0)
            assert (info["knowledge_key"] != 0) == (info["type_index"] == _KNOWLEDGE_TYPE)


def test_entries_name_their_target(intimacy_result: HandlerResult) -> None:
    lines = [line for record in intimacy_result.records for line in record["_entries"]]
    assert any(line.startswith("Quest: ") for line in lines)
    assert any(line.startswith("Knowledge: ") for line in lines)
    velia = next(line for line in lines if line.startswith("Knowledge: Velia (3001)"))
    assert ", option " in velia


def test_knowledge_and_talk_entries_name_an_option_of_their_dialog() -> None:
    """The option a knowledge entry names pushes that knowledge."""
    dialogs = {
        dialog.key: dialog
        for dialog in parse_detail_dialog_records(
            load_binary_fixture("detail_dialog.dbss"), load_binary_fixture("detail_dialogoffset.dbss")
        )
    }
    checked = 0
    for record in parse_intimacyinfo_records(load_binary_fixture(FILE_NAME)):
        for info in record["infos"]:
            if "dialog_index" not in info:
                continue
            option = dialogs[dialog_key(record["character_key"], info["dialog_index"])].options[info["option_index"]]
            if info["type_index"] == _KNOWLEDGE_TYPE:
                assert f"({info['knowledge_key']}" in option.action.replace(" ", ""), record["character_key"]
            checked += 1
    assert checked


@pytest.mark.parametrize("key", ["I", "H"], ids=["layout 4", "layout 3"])
def test_parse_reads_a_quest_and_a_talk_entry(key: str) -> None:
    quest = struct.pack(f"<{key}iIIIHHI", 507, 100, QUEST_TYPE, 1, 0, 2023, 4, 0)
    talk = struct.pack(f"<{key}iIIIIi", 507, 50, 4, 2, 0, 7, 3)
    rows = struct.pack(f"<{key}I", 507, 2) + quest + talk
    table_start = 8 + len(rows)
    data = b"PABR" + struct.pack("<I", 1) + rows + struct.pack("<I", 0) + struct.pack("<II", table_start, 0)

    (record,) = parse_intimacyinfo_records(data)

    assert record["character_key"] == 507
    first, second = record["infos"]
    assert (first["quest_group"], first["quest_id"]) == (2023, 4)
    assert (second["dialog_index"], second["option_index"]) == (7, 3)


def test_parse_rejects_rows_that_miss_the_string_table() -> None:
    rows = struct.pack("<HI", 507, 0)
    data = b"PABR" + struct.pack("<I", 1) + rows + struct.pack("<I", 0) + struct.pack("<II", 8 + len(rows) + 1, 0)
    with pytest.raises(ValueError):
        parse_intimacyinfo_records(data)


@pytest.mark.parametrize("row_key", [struct.pack("<H", 507), b""], ids=["layout 2", "layout 1"])
def test_the_files_without_a_pabr_frame_hold_texts(row_key: bytes) -> None:
    description = "고블린".encode()
    condition = "getintimacy(507)>100;"
    info = struct.pack("<HiII", 507, 100, 3, 1) + struct.pack("<Q", len(description)) + description
    info += struct.pack("<Q", len(condition)) + condition.encode("utf-16-le") + struct.pack("<I", 3001)
    type_names = b"".join(struct.pack("<Q", 2) + b"ab" for _ in range(6))

    data = struct.pack("<I", 1) + row_key + struct.pack("<I", 1) + info + type_names
    (record,) = parse_intimacyinfo_records(data)

    (entry,) = record["infos"]
    assert record["character_key"] == 507
    assert (entry["type_description"], entry["condition"], entry["knowledge_key"]) == ("고블린", condition, 3001)
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_intimacyinfo_records(data + b"\x00")
