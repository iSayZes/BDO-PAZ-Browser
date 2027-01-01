"""`_bdo_native.walk_layout` against the reference, `walker.py`: the same totals, or both break."""
from __future__ import annotations

import random
import struct
from collections.abc import Mapping

import pytest

from _common.layout import walker
from _common.layout.model import FILE_LAYOUT, Field, SizeSpec, Structure
from format_docs.native_walk import NativeBreak, walk_file
from _common.layout.row_places import NativePlaces, RowGroups, row_places
from _common.layout.walk_model import FileFit, Unwalkable, WalkError
from paz import native_backend

pytestmark = pytest.mark.skipif(native_backend.WALK_LAYOUT is None, reason="_bdo_native.walk_layout is not built")

Rows = tuple[tuple[str, str, str], ...]
Walked = tuple[FileFit, dict[int, int], tuple[object, ...]] | str
SEED = 519
FILES_PER_LAYOUT = 400
OPEN = SizeSpec(True, 0)
NUMBERS = ("u8", "i8", "u16", "i16", "u32", "i32", "u64", "i64", "f16", "f32", "f64")


def _structure(name: str, size: SizeSpec | None, rows: Rows) -> Structure:
    return Structure(name, 1, size, tuple(Field(1, offset, type_text, field, "") for offset, type_text, field in rows))


def _layout(top: Rows, **others: tuple[SizeSpec, Rows]) -> dict[str, Structure]:
    structures = {FILE_LAYOUT: _structure(FILE_LAYOUT, None, top)}
    structures.update((name, _structure(name, size, rows)) for name, (size, rows) in others.items())
    return structures


# One layout per rule of the walk. The counts are u8, so that random bytes often fit.
LAYOUTS: Mapping[str, dict[str, Structure]] = {
    "numbers": _layout((("+0x00", "Row[..end]", "rows"),), Row=(OPEN, tuple(("+0x00", name, f"unknown_{name}") for name in NUMBERS))),
    "constant": _layout((("+0x00", "Row[..end]", "rows"),), Row=(OPEN, (("+0x00", "u8 = 1", "one"), ("+0x01", "u8", "key")))),
    "conditions": _layout(
        (("+0x00", "Row[..end]", "rows"),),
        Row=(OPEN, (
            ("+0x00", "u8", "kind"), ("+0x01", "i8", "other"), ("+0x02", "u16 if kind = 1 or kind = 2 and other != 0", "extra"),
            ("+0x02", "u8 if extra = 0x1", "unread"),
        )),
    ),
    "float condition": _layout((("+0x00", "f16", "ratio"), ("+0x02", "u8 if ratio != 0.0", "flag"), ("+0x02", "bytes[rest]", "unknown_02"))),
    "text": _layout((
        ("+0x00", "char[2]", "magic"), ("+0x02", "u8 if magic ^= \"a\"", "flag"), ("+0x02", "char16[1]", "wide"),
        ("+0x04", "u8 if wide !^= \"b\"", "other"), ("+0x04", "bytes[rest]", "unknown_04"),
    )),
    "strings": _layout(
        (("+0x00", "u8", "count"), ("+0x01", "Row[count]", "rows")),
        Row=(OPEN, (("+0x00", "pstr", "name"), ("name+0x00", "u8 if name = \"a\"", "flag"), ("+0x00", "str8", "note"), ("+0x00", "str16[1]", "wide"))),
    ),
    "tied and inner counts": _layout((
        ("+0x00", "u8", "count"), ("+0x01", "u8", "same"), ("+0x02", "u8", "width"),
        ("+0x03", "u8[count = same][width]", "cells"), ("cells+0x00", "u16[count][2]", "unknown_pairs"),
    )),
    "sum": _layout(
        (("+0x00", "u8", "count"), ("+0x01", "Part[count]", "parts"), ("parts+0x00", "u8[sum size]", "unknown_values")),
        Part=(SizeSpec(False, 2), (("+0x00", "u8", "size"), ("+0x01", "u8", "unknown_01"))),
    ),
    "while": _layout(
        (("+0x00", "Row[while key != 0]", "rows"), ("rows+0x00", "bytes[rest]", "unknown_tail")),
        Row=(SizeSpec(False, 2), (("+0x00", "u8", "unknown_00"), ("+0x01", "u8", "key"))),
    ),
    "until and trailer": _layout((
        ("+0x00", "u8", "unknown_00"), ("+0x01", "u16[..table_offset]", "unknown_values"), ("+0x00", "bytes[..end]", "unknown_table"),
        ("EOF-0x02", "u8", "table_offset"), ("EOF-0x01", "u8", "unknown_last"),
    )),
    "offset file": _layout(
        (("+0x00", "u8", "count"), ("+0x01", "Entry[count]", "rows")),
        Entry=(SizeSpec(False, 3), (("+0x00", "u8", "key"), ("+0x01", "u8", "offset"), ("+0x02", "u8", "data_size"))),
    ),
    "external size": _layout(
        (("+0x00", "u8", "count"), ("+0x01", "Payload[count]", "rows")),
        Payload=(SizeSpec(True, 1, "test.dbss"), (("+0x00", "u8", "key"), ("+0x01", "bytes[rest]", "unknown_01"), ("end-0x01", "u8", "last"))),
    ),
    "no heading": _layout((("+0x00", "u8", "count"), ("+0x01", "Lost[count]", "rows"))),
    "zero bytes": _layout((("+0x00", "Row[..end]", "rows"),), Row=(OPEN, (("+0x00", "bytes[0]", "unknown_00"),))),
}


def _walk(is_native: bool, structures: dict[str, Structure], data: bytes) -> Walked:
    """What a walk gives; `break` where the bytes do not fit, as only the Python one says why."""
    walk = walk_file if is_native else walker.walk_file
    sizes_by_file = {"test.dbss": {1: 2, 3: 2, 5: 3}}
    try:
        fit, sizes = walk("test.bss", data, structures[FILE_LAYOUT], structures, sizes_by_file)
    except (NativeBreak, WalkError):
        return "break"
    except Unwalkable:
        return "unwalkable"
    return fit, sizes, tuple(fit.fields)


@pytest.mark.parametrize("name", LAYOUTS)
def test_both_walks_agree_on_random_files(name: str) -> None:
    source = random.Random(SEED)
    for _ in range(FILES_PER_LAYOUT):
        # Mostly small values, so that counts and conditions are met.
        data = bytes(source.choice((0, 1, 2, 3, 97, 98, source.randrange(256))) for _ in range(source.randrange(0, 40)))
        assert _walk(True, LAYOUTS[name], data) == _walk(False, LAYOUTS[name], data), data.hex()


@pytest.mark.parametrize(("name", "data"), [
    ("numbers", bytes(range(44)) * 3),
    ("constant", b"\x01\x05\x01\x06"),
    ("conditions", b"\x01\x00\x01\x00\x07" + b"\x02\x01\x05\x00"),
    ("float condition", struct.pack("<e", 0.5) + b"\x01\x02"),
    ("text", b"ab\x01b\x00\x07"),
    ("strings", b"\x01" + struct.pack("<BI", 0, 1) + b"a\x01" + struct.pack("<Q", 1) + b"n" + struct.pack("<Q", 1) + b"w\x00"),
    ("tied and inner counts", b"\x02\x02\x03" + bytes(6) + bytes(8)),
    ("sum", b"\x02\x01\x00\x02\x00" + bytes(3)),
    ("while", b"\x05\x01\x05\x02\x05\x00\x09"),
    ("until and trailer", b"\x00\x01\x02\x03\x04\x07\x05\x08"),
    ("offset file", b"\x02\x01\x04\x05\x02\x09\x06"),
    ("external size", b"\x03\x01\x02\x03\x04\x05\x06\x07"),
])
def test_the_rust_walk_reads_a_file_that_fits(name: str, data: bytes) -> None:
    walked = _walk(False, LAYOUTS[name], data)

    assert isinstance(walked, tuple)
    assert _walk(True, LAYOUTS[name], data) == walked


def test_a_layout_the_rust_walk_cannot_follow_is_walked_in_python(monkeypatch: pytest.MonkeyPatch) -> None:
    def unsupported(*_: object) -> None:
        raise NotImplementedError

    monkeypatch.setattr(native_backend, "WALK_LAYOUT", unsupported)

    assert isinstance(_walk(True, LAYOUTS["constant"], b"\x01\x05"), tuple)


@pytest.mark.parametrize("depth", (1, 2))
@pytest.mark.parametrize("name", sorted(LAYOUTS.keys() - {"external size"}))
def test_both_walks_place_the_same_rows(name: str, depth: int) -> None:
    source = random.Random(SEED)
    for _ in range(FILES_PER_LAYOUT):
        data = bytes(source.choice((0, 1, 2, 3, 97, 98, source.randrange(256))) for _ in range(source.randrange(0, 40)))
        assert _places(data, name, depth, native_backend.LAYOUT_PLACES) == _places(data, name, depth, None), data.hex()


def _places(data: bytes, name: str, depth: int, native: NativePlaces | None) -> RowGroups | str:
    try:
        return row_places(data, LAYOUTS[name], depth, native)
    except (WalkError, Unwalkable) as error:
        return type(error).__name__
