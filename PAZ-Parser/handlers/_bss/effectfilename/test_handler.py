from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import replace
from typing import Any

import pytest

from tests.framework import (
    CaseInput,
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    RangeTest,
    SchemaTest,
    case_id,
    run_case,
)

from .parser import ATTACK_TABLES, FILE_NAME, GROUND_ROWS, SPECIAL_ATTACK_TABLES, parse_effectfilename_cells


_U32 = struct.Struct("<I")
_MAGIC_SIZE = 4
_TRAILER_SIZE = 8
_STRING_HEAD_SIZE = 5
_MAX_TABLE = 9
_MAX_SPECIAL_ROW = 500
_MAX_ARMOR = 99
_GROUND_ROW_COUNT = 30
_GROUND_COLUMNS = 5


def _empty_string_indices(data: bytes, table_start: int) -> set[int]:
    """Indices of the zero-length entries, read from the string table heads."""
    (count,) = _U32.unpack_from(data, table_start)
    pos, empty = table_start + 4, set()
    for index in range(count):
        (length,) = _U32.unpack_from(data, pos + 1)
        if length == 0:
            empty.add(index)
        pos += _STRING_HEAD_SIZE + length
    return empty


def _filled_refs(source: CaseInput) -> int:
    """Refs between the magic and the string table that point at a non-empty string."""
    data = source.data
    (table_start,) = _U32.unpack_from(data, len(data) - _TRAILER_SIZE)
    ref_count = (table_start - _MAGIC_SIZE) // _U32.size
    refs = struct.unpack_from(f"<{ref_count}I", data, _MAGIC_SIZE)
    empty = _empty_string_indices(data, table_start)
    return sum(1 for ref in refs if ref not in empty)


CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=False,
    loc_fields=[],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=["grid", "table_index", "row_index", "column_index", "effect_ref", "effect"]),
        DeclaredCountTest(declared=_filled_refs),
        RangeTest(col="table_index", min_val=0, max_val=_MAX_TABLE),
        RangeTest(col="row_index", min_val=0, max_val=_MAX_SPECIAL_ROW),
        RangeTest(col="column_index", min_val=0, max_val=_MAX_ARMOR),
    ],
)


@pytest.fixture(scope="module")
def effect_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_effectfilename_bss(spec: Any, effect_result: HandlerResult) -> None:
    effect_result.check(spec)


def test_every_grid_has_filled_cells(effect_result: HandlerResult) -> None:
    grids = {r["grid"] for r in effect_result.records}
    assert grids == {ATTACK_TABLES, SPECIAL_ATTACK_TABLES, GROUND_ROWS}


def test_ground_cells_have_no_table_and_fit_the_grid(effect_result: HandlerResult) -> None:
    for r in effect_result.records:
        if r["grid"] != GROUND_ROWS:
            assert r["table_index"] is not None, r
            continue
        assert r["table_index"] is None, r
        assert r["row_index"] < _GROUND_ROW_COUNT and r["column_index"] < _GROUND_COLUMNS, r


def test_basic_attack_on_common_animals_has_an_effect(effect_result: HandlerResult) -> None:
    """Attack table 0, weapon type 0 (basic attack), armor type 0 (common animals)."""
    keys = {(r["grid"], r["table_index"], r["row_index"], r["column_index"]) for r in effect_result.records}
    assert (ATTACK_TABLES, 0, 0, 0) in keys


def test_no_record_holds_an_empty_effect(effect_result: HandlerResult) -> None:
    assert all(r["effect"] for r in effect_result.records)


def _pabr_file(ref_count: int, filled: set[int]) -> bytes:
    """Grids whose `filled` refs point at `CO_Hit`, the others at the empty string."""
    refs = struct.pack(f"<{ref_count}I", *(1 if index in filled else 0 for index in range(ref_count)))
    strings = _U32.pack(2) + struct.pack("<BI", 0, 0) + struct.pack("<BI", 0, 6) + b"CO_Hit"
    return b"PABR" + refs + strings + struct.pack("<II", _MAGIC_SIZE + len(refs), 0)


def _text_file(cell_count: int, filled: set[int]) -> bytes:
    return b"".join(
        struct.pack("<Q", 6) + b"CO_Hit" if index in filled else struct.pack("<Q", 0) for index in range(cell_count)
    )


@pytest.mark.parametrize(
    ("build", "attack", "special"),
    [
        (_pabr_file, (10, 100, 100), (10, 501, 100)),
        (_pabr_file, (10, 100, 100), (10, 100, 100)),
        (_pabr_file, (10, 100, 100), None),
        (_pabr_file, (1, 100, 100), None),
        (_text_file, (1, 100, 100), None),
        (_text_file, (1, 35, 35), None),
    ],
    ids=["layout 6", "layout 5", "layout 4", "layout 3", "layout 2", "layout 1"],
)
def test_every_layout_places_the_last_cell_of_each_grid(
    build: Callable[[int, set[int]], bytes], attack: tuple[int, int, int], special: tuple[int, int, int] | None
) -> None:
    grids = [(ATTACK_TABLES, attack), *([(SPECIAL_ATTACK_TABLES, special)] if special else [])]
    end, filled, expected = 0, set(), []
    for name, (tables, rows, columns) in grids:
        end += tables * rows * columns
        filled.add(end - 1)
        expected.append((name, tables - 1, rows - 1, columns - 1))
    end += _GROUND_ROW_COUNT * _GROUND_COLUMNS
    filled.add(end - 1)
    expected.append((GROUND_ROWS, None, _GROUND_ROW_COUNT - 1, _GROUND_COLUMNS - 1))

    cells = parse_effectfilename_cells(build(end, filled))

    assert [(c["grid"], c["table_index"], c["row_index"], c["column_index"]) for c in cells] == expected
    assert {c["effect"] for c in cells} == {"CO_Hit"}
    assert {c["effect_ref"] for c in cells} == ({1} if build is _pabr_file else {None})
