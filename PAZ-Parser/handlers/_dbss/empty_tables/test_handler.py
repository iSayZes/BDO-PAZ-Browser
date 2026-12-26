from __future__ import annotations

from dataclasses import replace
from typing import Any

import pytest

from tests.framework import HandlerCase, HandlerResult, SchemaTest, TargetTest, case_id, run_case

from _common.empty_table import parse_empty_table
from _dbss.empty_tables.tables import EMPTY_TABLES, GONE_TABLES


# Bytes after the count; every other table is only its count.
_EXTRA_BYTES = {"itemcouponreward.dbss": 12}


def _case(name: str) -> HandlerCase:
    return HandlerCase(
        handler_name=name,
        data_file=name,
        companion_files={},
        loc_file=None,
        uses_loc=False,
        loc_fields=[],
        internal_path=f"gamecommondata/binary/{name}",
        tests=[
            SchemaTest(required_keys=["count", "status", "extra_bytes"]),
            # One status row for the zero count.
            TargetTest(col="count", value=0, expected=[{"extra_bytes": _EXTRA_BYTES.get(name, 0)}]),
        ],
    )


# The live client has no fixture for the gone tables.
CASES = {name: _case(name) for name in EMPTY_TABLES if name not in GONE_TABLES}
_RESULTS: dict[str, HandlerResult] = {}


def _result(name: str) -> HandlerResult:
    if name not in _RESULTS:
        _RESULTS[name] = run_case(replace(CASES[name], tests=[]))
    return _RESULTS[name]


@pytest.mark.parametrize(
    ("name", "spec"),
    [pytest.param(name, spec, id=f"{name}-{case_id(spec)}") for name, case in CASES.items() for spec in case.tests],
)
def test_empty_tables(name: str, spec: Any) -> None:
    _result(name).check(spec)


@pytest.mark.parametrize("name", GONE_TABLES)
def test_a_table_of_older_clients_shows_its_zero_count(name: str) -> None:
    (record,) = parse_empty_table(bytes(4), name, "No records")
    assert (record["count"], record["extra_bytes"]) == (0, 0)


def test_a_declared_record_raises() -> None:
    with pytest.raises(ValueError, match="declares 1 records"):
        parse_empty_table((1).to_bytes(4, "little"), "x.dbss", "No records")


def test_more_counts_of_zero_read_as_extra_bytes() -> None:
    (record,) = parse_empty_table(bytes(16), "x.dbss", "No records")
    assert (record["count"], record["extra_bytes"]) == (0, 12)


def test_a_value_after_the_count_raises() -> None:
    with pytest.raises(ValueError, match="holds values after its count"):
        parse_empty_table(bytes(4) + b"\x01" + bytes(3), "x.dbss", "No records")


def test_a_short_header_raises() -> None:
    with pytest.raises(ValueError, match="too short"):
        parse_empty_table(bytes(3), "x.dbss", "No records")
