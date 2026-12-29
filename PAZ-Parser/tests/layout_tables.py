"""Small made-up tables with their layouts: an offset table, a PABR table with a string table and one set of options."""
from __future__ import annotations

import struct
from collections.abc import Callable, Mapping, Sequence

from _common.layout.model import Field, Layout, SizeSpec, Structure
from _common.layout.store import CompiledLayouts

GEAR = "gear.dbss"
GEAR_OFFSET = "gearoffset.dbss"
SIGN = "sign.bss"
OPTION = "option.bss"
STORY = "story.bss"


def _structure(name: str, size: SizeSpec | None, *fields: tuple[str, str, str] | tuple[str, str, str, bool]) -> Structure:
    return Structure(name, 0, size, tuple(Field(0, at, kind, field, "", is_text_ref=bool(rest)) for at, kind, field, *rest in fields))


_GEAR_LAYOUT = Layout(1, 0, (
    _structure("File Layout", None, ("+0x00", "u32", "row_count"), ("+0x04", "Row[row_count]", "rows")),
    _structure(
        "Row", SizeSpec(True, 16),
        ("+0x00", "u32", "gear_key"), ("+0x04", "Body", "body"),
    ),
    _structure(
        "Body", SizeSpec(True, 12),
        ("+0x00", "u32", "gear_key"), ("+0x04", "str16", "name"), ("name+0x00", "f32", "weight"), ("name+0x04", "u32", "part_count"),
        ("name+0x08", "Part[part_count]", "parts"), ("parts+0x00", "u16", "unknown_tail"),
    ),
    _structure("Part", SizeSpec(False, 6), ("+0x00", "u32", "item_key"), ("+0x04", "u16", "amount")),
    _structure("`gearoffset.dbss`", None, ("+0x00", "u32", "row_count"), ("+0x04", "Offset Row[row_count]", "rows")),
    _structure("Offset Row", SizeSpec(False, 12), ("+0x00", "u32", "gear_key"), ("+0x04", "u32", "offset"), ("+0x08", "u32", "size")),
))
_SIGN_LAYOUT = Layout(1, 0, (
    _structure(
        "File Layout", None,
        ("+0x00", "char[4]", "magic"), ("+0x04", "u32", "row_count"), ("+0x08", "Row[row_count]", "rows"),
        ("rows+0x00", "String Table", "string_table"), ("string_table+0x00", "u32", "table_start"), ("string_table+0x04", "u32", "zero"),
    ),
    _structure("Row", SizeSpec(False, 8), ("+0x00", "u32", "sign_id"), ("+0x04", "u32", "title_index", True)),
    _structure("String Table", SizeSpec(True, 4), ("+0x00", "u32", "string_count"), ("+0x04", "pstr[string_count]", "strings")),
))
_OPTION_LAYOUT = Layout(1, 0, (
    _structure("File Layout", None, ("+0x00", "u32", "wave_count"), ("+0x04", "u32", "id_count"), ("+0x08", "u32[id_count]", "ids")),
))
# A quest as a pair of fields and as one packed ID.
_STORY_LAYOUT = Layout(1, 0, (
    _structure("File Layout", None, ("+0x00", "u32", "row_count"), ("+0x04", "Row[row_count]", "rows")),
    _structure(
        "Row", SizeSpec(False, 9),
        ("+0x00", "u8", "kind"), ("+0x01", "u16", "quest_chain_id"), ("+0x03", "u16", "quest_id"), ("+0x05", "u32", "next_quest"),
    ),
))

_LAYOUTS = {
    GEAR: CompiledLayouts((_GEAR_LAYOUT,), ()),
    SIGN: CompiledLayouts((_SIGN_LAYOUT,), ()),
    OPTION: CompiledLayouts((_OPTION_LAYOUT,), ()),
    STORY: CompiledLayouts((_STORY_LAYOUT,), ()),
}

Part = tuple[int, int]
Gear = tuple[int, str, float, Sequence[Part]]
GEARS: Sequence[Gear] = (
    (10, "Sword", 1.5, ((501, 2), (502, 1))),
    (20, "Shield", 4.0, ()),
    (30, "Bow", 2.25, ((501, 9),)),
    (40, "Staff", 0.1, ((777, 1), (778, 2), (779, 3))),
)
SIGNS: Sequence[tuple[int, int]] = ((1, 0), (2, 1), (3, 0), (4, 1))
TEXTS: Sequence[str] = ("Inn", "Stable")
# (kind, quest chain, quest, packed ID of the next quest)
STORIES: Sequence[tuple[int, int, int, int]] = ((1, 700, 2, 3 << 16 | 700), (1, 700, 3, 0), (2, 800, 1, 2 << 16 | 700))


def layouts_of(file: str) -> CompiledLayouts | None:
    return _LAYOUTS.get(file.lower())


def gear_row(gear: Gear) -> bytes:
    key, name, weight, parts = gear
    text = struct.pack("<Q", len(name)) + name.encode("utf-16-le")
    body = struct.pack("<I", key) + text + struct.pack("<fI", weight, len(parts)) + b"".join(struct.pack("<IH", *part) for part in parts)
    return struct.pack("<I", key) + body + b"\xab\xcd"


def gear_files(gears: Sequence[Gear] = GEARS) -> dict[str, bytes]:
    """The table and its companion, whose offsets skip each row's leading key."""
    table = struct.pack("<I", len(gears))
    index = table
    for gear in gears:
        row = gear_row(gear)
        index += struct.pack("<III", gear[0], len(table) + 4, len(row) - 4)
        table += row
    return {GEAR: table, GEAR_OFFSET: index}


def sign_file(signs: Sequence[tuple[int, int]] = SIGNS, texts: Sequence[str] = TEXTS) -> bytes:
    rows = b"PABR" + struct.pack("<I", len(signs)) + b"".join(struct.pack("<II", *sign) for sign in signs)
    strings = struct.pack("<I", len(texts)) + b"".join(struct.pack("<BI", 0, len(text)) + text.encode() for text in texts)
    return rows + strings + struct.pack("<II", len(rows), 0)


def story_file(stories: Sequence[tuple[int, int, int, int]] = STORIES) -> bytes:
    return struct.pack("<I", len(stories)) + b"".join(struct.pack("<BHHI", *story) for story in stories)


def reader(files: Mapping[str, bytes]) -> Callable[[str], bytes | None]:
    return files.get
