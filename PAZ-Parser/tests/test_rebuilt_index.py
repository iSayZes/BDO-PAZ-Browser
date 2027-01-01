"""Offset companions built from their table (`_common/layout/rebuilt_index.py`) against the ones clients shipped."""
from __future__ import annotations

import struct

import pytest

from _common.layout import rebuilt_index, store
from _common.layout.rebuilt_index import FORMATS, CompanionFormat, build_companion, table_of_companion
from _common.layout.values import ValueProblem
from paz import native_backend
from tests.fixtures import FIXTURES_DIR
from tests.layout_tables import GEAR, GEAR_OFFSET, gear_files, layouts_of

_NATIVE = [
    pytest.param(None, id="python"),
    pytest.param(native_backend.LAYOUT_PLACES, id="native", marks=pytest.mark.skipif(
        native_backend.LAYOUT_PLACES is None, reason="_bdo_native.layout_places is not built")),
]
# 200 MB and 90 MB: too slow for the Python walk in a test run.
_LARGE = ("itemenchant", "itemenchantbackend")
_GROUP_HEAD = struct.Struct("<I")


@pytest.fixture
def gear(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(rebuilt_index, "layouts_of", layouts_of)
    monkeypatch.setattr(rebuilt_index, "FORMATS", {"gear": rebuilt_index._bare("I", lead=4)})


@pytest.mark.usefixtures("gear")
@pytest.mark.parametrize("native", _NATIVE)
def test_the_companion_of_a_table_is_built_as_shipped(native: rebuilt_index.NativePlaces | None) -> None:
    files = gear_files()

    assert build_companion(GEAR, files[GEAR], None, native) == files[GEAR_OFFSET]


@pytest.mark.usefixtures("gear")
@pytest.mark.parametrize("native", _NATIVE)
def test_a_table_no_layout_reads_is_refused(native: rebuilt_index.NativePlaces | None) -> None:
    with pytest.raises(ValueProblem) as problem:
        build_companion(GEAR, gear_files()[GEAR] + b"\x00", None, native)

    assert problem.value.key == "noLayout"


def test_only_companions_with_a_known_format_are_built() -> None:
    assert table_of_companion("titleoffset.dbss") == "title.dbss"
    assert table_of_companion("TitleOffset.dbss") == "title.dbss"
    assert table_of_companion("title.dbss") is None
    assert table_of_companion("gearoffset.dbss") is None


@pytest.mark.parametrize("stem", FORMATS)
def test_every_companion_format_has_a_table_layout(stem: str) -> None:
    assert store.layouts_of(f"{stem}.dbss") is not None


@pytest.mark.parametrize("native", _NATIVE)
@pytest.mark.parametrize("stem", FORMATS)
def test_a_built_companion_lists_the_rows_of_the_shipped_one(stem: str, native: rebuilt_index.NativePlaces | None) -> None:
    table, companion = FIXTURES_DIR / f"{stem}.dbss", FIXTURES_DIR / f"{stem}offset.dbss"
    if not table.exists() or not companion.exists():
        pytest.skip("no fixtures of it")
    if native is None and stem in _LARGE:
        pytest.skip("too large for the Python walk")

    built = build_companion(table.name, table.read_bytes(), None, native)

    shipped = _rows(FORMATS[stem], companion.read_bytes())
    # `actionexp.dbss` of client 3561 has one empty block more than its companion listed.
    assert [group for group in _rows(FORMATS[stem], built) if group[1]] == [group for group in shipped if group[1]]


def _rows(fmt: CompanionFormat, data: bytes) -> list[tuple[int | None, list[tuple[int, int, int]]]]:
    """Per group its own key and its rows, sorted: a shipped companion is not in file order."""
    row = struct.Struct(f"<{fmt.key_code}II")
    pos = 4 if fmt.is_pabr or fmt.has_group_count else 0
    groups: list[tuple[int | None, list[tuple[int, int, int]]]] = []
    while pos < len(data) and (fmt.is_grouped or not groups):
        key = None
        if fmt.read_group_key is not None:
            key = _GROUP_HEAD.unpack_from(data, pos)[0]
            pos += 4
        end = pos + 4 + _GROUP_HEAD.unpack_from(data, pos)[0] * row.size
        groups.append((key, sorted(row.iter_unpack(data[pos + 4 : end]))))
        pos = end
    return groups
