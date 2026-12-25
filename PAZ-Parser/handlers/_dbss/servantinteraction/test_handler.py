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
    UserLanguageTest,
    case_id,
    header_count,
    run_case,
)

from _common.pabr_offset import parse_bare_offset_rows
from _dbss.servantbuff.parser import servant_buff_skills
from bdo_preview import set_handler_client
from _dbss.servantinteraction.parser import parse_servantinteraction_records


_OFFSET_FILE = "servantinteractionoffset.dbss"
_SERVANT_BUFF_FILE = "servantbuff.dbss"
_COUNT_SIZE = 4
# The width of character_id per layout: u32 from client 3561 on.
_ID_SIZES = (4, 2)

CASE = HandlerCase(
    handler_name="servantinteraction.dbss",
    data_file="servantinteraction.dbss",
    companion_files={
        _OFFSET_FILE: _OFFSET_FILE,
        _SERVANT_BUFF_FILE: _SERVANT_BUFF_FILE,
        "characterstaticoffset.dbss": "characterstaticoffset.dbss",
    },
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["name", "buffs"],
    internal_path="gamecommondata/binary/servantinteraction.dbss",
    tests=[
        SchemaTest(required_keys=["character_id", "name", "cool_time", "buff_keys", "buffs", "has_character_row"]),
        DeclaredCountTest(declared=header_count(offset=0)),
        DeclaredCountTest(declared=header_count(offset=0, companion=_OFFSET_FILE)),
        UserLanguageTest(fields=["buffs"]),
    ],
)

OFFSET_CASE = HandlerCase(
    handler_name=_OFFSET_FILE,
    data_file=_OFFSET_FILE,
    companion_files={},
    loc_file=None,
    uses_loc=False,
    loc_fields=[],
    internal_path=f"gamecommondata/binary/{_OFFSET_FILE}",
    tests=[
        SchemaTest(required_keys=["character_id", "offset", "size"]),
        DeclaredCountTest(declared=header_count(offset=0)),
    ],
)


@pytest.fixture(scope="module")
def interaction_result(request: Any) -> HandlerResult:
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
def test_servantinteraction_dbss(spec: Any, interaction_result: HandlerResult) -> None:
    interaction_result.check(spec)


@pytest.mark.parametrize("spec", OFFSET_CASE.tests, ids=case_id)
def test_servantinteractionoffset_dbss(spec: Any, offset_result: HandlerResult) -> None:
    offset_result.check(spec)


def test_every_buff_key_is_a_servant_buff(interaction_result: HandlerResult) -> None:
    # Checks buff_keys against its target table: every key is a servantbuff.dbss key.
    buff_keys = set(servant_buff_skills(interaction_result.source.file(_SERVANT_BUFF_FILE)))
    for r in interaction_result.records:
        assert set(r["buff_keys"]) <= buff_keys, r


def test_offset_rows_point_past_each_character_id(interaction_result: HandlerResult) -> None:
    # Checks the index: each row starts at character_id_dup, so the bytes before it are the ID.
    source = interaction_result.source
    rows = parse_bare_offset_rows(source.file(_OFFSET_FILE))
    assert sorted(row.entry_id for row in rows) == sorted(r["character_id"] for r in interaction_result.records)
    id_size = min(row.offset for row in rows) - _COUNT_SIZE
    assert id_size in _ID_SIZES
    for row in rows:
        id_at = row.offset - id_size
        assert int.from_bytes(source.data[id_at : row.offset], "little") == row.entry_id, row


def test_repeated_character_id_must_match() -> None:
    # count 1, character 1 repeated as 2, cool_time 0, no buffs.
    data = (1).to_bytes(4, "little") + b"\x01\x00\x02\x00" + bytes(16)
    with pytest.raises(ValueError, match="repeats character 2, expected 1"):
        parse_servantinteraction_records(data)


@pytest.mark.parametrize(("id_format", "buff_format"), ["II", "HI", "HH"], ids=["layout 3", "layout 2", "layout 1"])
def test_every_layout_reads_the_same_record(id_format: str, buff_format: str) -> None:
    record = struct.pack(f"<2{id_format}QQ", 9001, 9001, 1_200_000, 3) + struct.pack(f"<3{buff_format}", 1, 2, 3)

    assert parse_servantinteraction_records(struct.pack("<I", 1) + record) == [
        {"character_id": 9001, "cool_time": 1_200_000, "buff_keys": [1, 2, 3]}
    ]


def test_client_1784_tries_layout_1_first() -> None:
    set_handler_client(1784)
    record = struct.pack("<HHQQ", 9001, 9001, 0, 1) + struct.pack("<H", 1)

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 1: .*; Layout 3: .*; Layout 2: "):
        parse_servantinteraction_records(struct.pack("<I", 1) + record + b"\x00")
