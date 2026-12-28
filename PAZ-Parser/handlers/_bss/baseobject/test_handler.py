from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from _common.pabr_offset import parse_pabr_offset_rows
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

from .installation_types import INSTALLATION_TYPE_NAMES
from .parser import FILE_NAME, KEY_FIELD, LAYOUTS, PLACE_FLAG_FIELDS, RowLayout, parse_baseobject_records


_COUNT_OFFSET = 4
_OBJECT_OFFSET_FILE = "characterobjectoffset.dbss"
_IDENTITY = [[1.0 if row == col else 0.0 for col in range(4)] for row in range(4)]
_NO_HOUSEHOLD = -1
# gc::ObjectKind values of the 2016 client.
_KIND_INSTALLATION = 2
_KIND_INN_ROOM = 5
_INSTALLATION_TYPE_MAID = 30
# Morning Light Nampo 1, a house with hull layers; Golden Hand Vase, a vase.
_NAMPO_HOUSE = 3823
_GOLDEN_HAND_VASE = 16111
# [Oasis] Ethan the Butler, a maid doll.
_OASIS_ETHAN = 18977

_FLAG_TESTS = [RangeTest(col=field, min_val=0, max_val=1) for field in ("is_collision", "is_siege_tent", "unknown_8b", *PLACE_FLAG_FIELDS)]

CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=[],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(
            required_keys=[
                KEY_FIELD,
                "armor_material",
                "object_kind",
                "installation_type",
                "parent_world_tm",
                "child_world_tm",
                "household_index",
                "is_collision",
                "is_siege_tent",
                "unknown_8b",
                "floor_count",
                "layer_count",
                "hull_count",
                "face_count",
                "maid_key",
                *PLACE_FLAG_FIELDS,
                "icon_path",
                "name",
                "object_kind_name",
                "installation_type_name",
                "placement",
            ]
        ),
        DeclaredCountTest(declared=header_count(offset=_COUNT_OFFSET)),
        RangeTest(col="installation_type", min_val=0, max_val=len(INSTALLATION_TYPE_NAMES) - 1),
        *_FLAG_TESTS,
        TargetTest(
            col=KEY_FIELD,
            value=_NAMPO_HOUSE,
            expected={"object_kind": _KIND_INN_ROOM, "object_kind_name": "InnRoom"},
        ),
        TargetTest(
            col=KEY_FIELD,
            value=_GOLDEN_HAND_VASE,
            expected={"object_kind": _KIND_INSTALLATION, "layer_count": 0, "parent_world_tm": _IDENTITY},
        ),
        TargetTest(
            col=KEY_FIELD,
            value=_OASIS_ETHAN,
            expected={"installation_type": _INSTALLATION_TYPE_MAID, "installation_type_name": "Maid", "maid_key": _OASIS_ETHAN},
        ),
    ],
)


@pytest.fixture(scope="module")
def baseobject_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_baseobject_bss(spec: Any, baseobject_result: HandlerResult) -> None:
    baseobject_result.check(spec)


def test_keys_are_the_characterobject_keys(baseobject_result: HandlerResult) -> None:
    keys = [record[KEY_FIELD] for record in baseobject_result.records]
    object_keys = {row.entry_id for row in parse_pabr_offset_rows(load_binary_fixture(_OBJECT_OFFSET_FILE))}
    assert len(keys) == len(set(keys))
    assert set(keys) == object_keys


def test_floor_and_layer_counts_agree(baseobject_result: HandlerResult) -> None:
    wrong = [record[KEY_FIELD] for record in baseobject_result.records if record["floor_count"] != record["layer_count"]]
    assert not wrong, wrong[:5]


def test_only_houses_carry_matrices_and_a_household(baseobject_result: HandlerResult) -> None:
    """A row without hull layers keeps both identity matrices and no household index."""
    wrong = [
        record[KEY_FIELD]
        for record in baseobject_result.records
        if record["layer_count"] == 0
        and (record["parent_world_tm"] != _IDENTITY or record["child_world_tm"] != _IDENTITY or record["household_index"] != _NO_HOUSEHOLD)
    ]
    assert not wrong, wrong[:5]


def test_both_world_transforms_share_the_rotation(baseobject_result: HandlerResult) -> None:
    """The child transform moves the parent one: only the translation row differs."""
    wrong = [
        record[KEY_FIELD]
        for record in baseobject_result.records
        if record["parent_world_tm"][:3] != record["child_world_tm"][:3]
    ]
    assert not wrong, wrong[:5]


_EVERY_LAYOUT = pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout {layout.number}")
_FLAT_IDENTITY = [value for row in _IDENTITY for value in row]


def _pabr(rows: bytes, row_count: int) -> bytes:
    """A PABR file around `rows` with an empty string table."""
    rows_end = 8 + len(rows)
    return b"PABR" + struct.pack("<I", row_count) + rows + struct.pack("<III", 0, rows_end, 0)


def _has_layers(layout: RowLayout) -> bool:
    return "layer_count" in layout.head_end_fields


def _row(character_id: int, layers: list[list[int]], place_flags: tuple[int, ...], layout: RowLayout) -> bytes:
    """One row; `layers` lists the face count of each hull per layer."""
    values = {
        "household_index": 7, "is_collision": 1, "is_siege_tent": 0, "unknown_8b": 0,
        "floor_count": len(layers), "layer_count": len(layers), "maid_key": 0,
        **dict(zip(PLACE_FLAG_FIELDS, place_flags, strict=True)),
    }
    head_end = [values[field] for field in layout.head_end_fields]
    head = layout.head.pack(character_id, 100, 5, 0, *_FLAT_IDENTITY, *_FLAT_IDENTITY, *head_end)
    body = b"".join(
        struct.pack("<I", len(hulls)) + b"".join(struct.pack("<I", faces) + bytes(faces * layout.face_size) for faces in hulls)
        for hulls in (layers if _has_layers(layout) else [])
    )
    return head + body + layout.tail.pack(*(values[field] for field in layout.tail_fields))


@_EVERY_LAYOUT
def test_a_small_table_reads_back(layout: RowLayout) -> None:
    rows = _row(3823, [[12, 12], [4]], (0, 1, 1, 0, 0, 0), layout) + _row(16111, [], (1, 0, 1, 0, 1, 0), layout)
    house, vase = parse_baseobject_records(_pabr(rows, 2))

    assert (house[KEY_FIELD], house["object_kind"], house["household_index"], house["is_collision"]) == (3823, 5, 7, 1)
    assert house["parent_world_tm"] == _IDENTITY
    assert vase[KEY_FIELD] == 16111

    has_layers = _has_layers(layout)
    layer_values = [house[field] for field in ("floor_count", "layer_count", "hull_count", "face_count")]
    assert layer_values == ([2, 2, 3, 28] if has_layers else [None] * 4)
    assert (vase["layer_count"], vase["face_count"]) == ((0, 0) if has_layers else (None, None))

    has_flags = PLACE_FLAG_FIELDS[0] in layout.tail_fields
    assert [house[field] for field in PLACE_FLAG_FIELDS] == ([0, 1, 1, 0, 0, 0] if has_flags else [None] * 6)
    assert vase["is_on_the_table"] == (1 if has_flags else None)
    assert house["unknown_8b"] == (0 if "unknown_8b" in layout.head_end_fields else None)


@_EVERY_LAYOUT
def test_rows_that_do_not_end_at_the_string_table_fail(layout: RowLayout) -> None:
    row = _row(1, [[12]], (0,) * 6, layout)
    with pytest.raises(ValueError):
        parse_baseobject_records(_pabr(row + b"\x00", 1))
    with pytest.raises(ValueError):
        parse_baseobject_records(_pabr(row[:-1], 1))
