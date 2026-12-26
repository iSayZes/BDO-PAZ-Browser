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

from _common.skill import skill_key
from _dbss.instancedungeonskillstatic.parser import (
    FILE_NAME,
    LAYOUTS,
    OFFSET_FILE,
    RecordLayout,
    parse_instancedungeonskillstatic_records,
)

# Clients from 2243 on ship both files as a count of 0; the tests below build
# older records from the doc.


def _case(name: str, required_keys: list[str]) -> HandlerCase:
    return HandlerCase(
        handler_name=name,
        data_file=name,
        companion_files={},
        loc_file=None,
        uses_loc=False,
        loc_fields=[],
        internal_path=f"gamecommondata/binary/{name}",
        tests=[SchemaTest(required_keys=required_keys), DeclaredCountTest(declared=header_count(offset=0))],
    )


CASES = {
    FILE_NAME: _case(FILE_NAME, ["skill_key", "skill_no", "skill_level", "skill", "description_kr", "description", "text_no"]),
    OFFSET_FILE: _case(OFFSET_FILE, ["skill_key", "offset", "size"]),
}
_RESULTS: dict[str, HandlerResult] = {}


def _result(name: str) -> HandlerResult:
    if name not in _RESULTS:
        _RESULTS[name] = run_case(replace(CASES[name], tests=[]))
    return _RESULTS[name]


@pytest.mark.parametrize(
    ("name", "spec"),
    [pytest.param(name, spec, id=f"{name}-{case_id(spec)}") for name, case in CASES.items() for spec in case.tests],
)
def test_instancedungeonskillstatic_dbss(name: str, spec: Any) -> None:
    _result(name).check(spec)


def _record(skill_key: int, text: str, layout: RecordLayout = LAYOUTS[0]) -> bytes:
    """A Skill Static Record as the doc writes `layout`: the key, the str16 text and the u32 after it."""
    encoded = text.encode("utf-16-le")
    return (
        (struct.pack("<I", skill_key) if layout.has_skill_key else b"")
        + struct.pack("<Q", len(encoded) // 2)
        + encoded
        + (struct.pack("<I", 0) if layout.has_text_no else b"")
    )


def _table(*records: bytes) -> bytes:
    return struct.pack("<I", len(records)) + b"".join(records)


_KEY = skill_key(17581, 1)
_TEXT = "<PAColor0xffe9bd23>바운드<PAOldColor>"


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout_{layout.number}")
def test_records_read_back_in_each_layout(layout: RecordLayout) -> None:
    first, second = _record(_KEY, _TEXT, layout), _record(_KEY + 1, "", layout)
    lead = 4 if layout.has_skill_key else 0
    index = struct.pack(
        "<I6I", 2, _KEY, 4 + lead, len(first) - lead, _KEY + 1, 4 + len(first) + lead, len(second) - lead
    )
    text_no = 0 if layout.has_text_no else None

    records = parse_instancedungeonskillstatic_records(_table(first, second), index)

    assert records == [
        {"skill_key": _KEY, "description_kr": _TEXT, "text_no": text_no},
        {"skill_key": _KEY + 1, "description_kr": "", "text_no": text_no},
    ]


def test_a_record_without_a_stored_key_needs_the_index() -> None:
    (record,) = parse_instancedungeonskillstatic_records(_table(_record(_KEY, _TEXT, LAYOUTS[-1])))
    assert record["skill_key"] is None


@pytest.mark.parametrize(
    "data",
    [b"", _table(_record(_KEY, _TEXT))[:-1], _table(_record(_KEY, _TEXT)) + b"\x00", struct.pack("<I", 1)],
    ids=["no_count", "short_record", "trailing_bytes", "missing_record"],
)
def test_a_broken_table_raises(data: bytes) -> None:
    with pytest.raises(ValueError):
        parse_instancedungeonskillstatic_records(data)
