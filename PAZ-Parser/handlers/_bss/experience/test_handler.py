from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from bdo_models import PazEntry
from tests.case_input import CaseInput
from tests.framework import (
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    SchemaTest,
    TargetTest,
    UserLanguageTest,
    case_id,
    run_case,
)

from _common.stat_body import STAT_FIELDS
from .handler import ExperienceBssHandler
from .parser import FILE_NAME, LAYOUTS, ExperienceLayout, parse_experience_records


_LIVE = LAYOUTS[0]
_EMPTY_GROUPS_SIZE = _LIVE.empty_groups_size
_FIRST_GROUP = 0x04
_COUNT = struct.Struct("<I")
_ENTRY = PazEntry("", f"gamecommondata/binary/{FILE_NAME}", 0, 0, 0, 0, 0)


def _levels_to(data: bytes, end: int, record_size: int) -> int | None:
    """Sum of the level counts of the class groups, None when the groups do not stop at `end`."""
    pos, total = _FIRST_GROUP, 0
    while pos < end:
        (level_count,) = _COUNT.unpack_from(data, pos)
        pos += _COUNT.size + level_count * record_size
        total += level_count
    return total if pos == end else None


def _declared_records(source: CaseInput) -> int:
    """Sum of the level counts the class groups declare, with the record size that adds up."""
    data = source.file(None)
    (table_start,) = _COUNT.unpack_from(data, len(data) - 8)
    totals = [_levels_to(data, table_start - layout.empty_groups_size, layout.record_size) for layout in LAYOUTS]
    return next(total for total in totals if total is not None)


CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["class_name"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=["class_type", "class_name", "level", "require_exp", *STAT_FIELDS]),
        DeclaredCountTest(declared=_declared_records),
        TargetTest(col="class_type", value=0, expected={"class_name": "Warrior", "level": 0}),
        TargetTest(col="class_type", value=25, expected={"class_name": "Kunoichi", "level": 0}),
        UserLanguageTest(fields=["class_name"]),
    ],
)


@pytest.fixture(scope="module")
def experience_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_experience_bss(spec: Any, experience_result: HandlerResult) -> None:
    experience_result.check(spec)


def test_class_and_level_pairs_are_unique(experience_result: HandlerResult) -> None:
    keys = [(r["class_type"], r["level"]) for r in experience_result.records]
    assert len(keys) == len(set(keys))


def test_require_exp_never_falls_within_a_class(experience_result: HandlerResult) -> None:
    for record, following in zip(experience_result.records, experience_result.records[1:]):
        if record["class_type"] == following["class_type"]:
            assert record["require_exp"] <= following["require_exp"], (record["class_type"], record["level"])


def _record(class_type: int, level: int, require_exp: int = 0, layout: ExperienceLayout = _LIVE) -> bytes:
    head = layout.head.pack(class_type, level, require_exp)
    return head + bytes(layout.record_size - len(head))


def _file(*groups: bytes, empty_groups: bytes = bytes(_EMPTY_GROUPS_SIZE)) -> bytes:
    """PABR, the given class groups, the empty groups and an empty string table."""
    body = b"PABR" + b"".join(groups) + empty_groups
    return body + _COUNT.pack(0) + _COUNT.pack(len(body)) + bytes(4)


def _group(*records: bytes) -> bytes:
    return _COUNT.pack(len(records)) + b"".join(records)


def test_groups_are_read_until_the_empty_groups() -> None:
    data = _file(_group(_record(0, 0), _record(0, 1)), _group(_record(1, 0), _record(1, 1)))
    records = parse_experience_records(data)
    assert [(r["class_type"], r["level"]) for r in records] == [(0, 0), (0, 1), (1, 0), (1, 1)]


def test_require_exp_is_read_as_a_u64() -> None:
    # Above the u32 range, as the live file holds from level 65.
    require_exp = 5_000_000_000
    (record,) = parse_experience_records(_file(_group(_record(0, 0, require_exp))))
    assert record["require_exp"] == require_exp


def test_a_zero_require_exp_shows_as_empty() -> None:
    data = _file(_group(_record(0, 0, 0), _record(0, 1, 1_234)))
    handler = ExperienceBssHandler()
    records = handler.get_records(data, _ENTRY, {})
    assert [record["require_exp"] for record in records] == [None, 1_234]
    page = handler.render_records_page(records, 0, len(records))
    assert ">1,234<" in page
    assert ">-<" in page


def test_a_record_out_of_place_is_rejected() -> None:
    data = _file(_group(_record(0, 0), _record(0, 2)))
    with pytest.raises(ValueError, match="group 0 record 1 holds class 0 level 2"):
        parse_experience_records(data)


def test_a_group_that_runs_into_the_empty_groups_is_rejected() -> None:
    # Two records declared, one stored.
    data = _file(_COUNT.pack(2) + _record(0, 0))
    with pytest.raises(ValueError, match="runs past"):
        parse_experience_records(data)


def test_data_in_the_empty_groups_is_rejected() -> None:
    data = _file(_group(_record(0, 0)), empty_groups=bytes(_EMPTY_GROUPS_SIZE - 1) + b"\x01")
    with pytest.raises(ValueError, match="has data in the 200 bytes"):
        parse_experience_records(data)
