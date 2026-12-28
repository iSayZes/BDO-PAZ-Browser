"""Rows of a table file changed and written back by its layout (`handlers/_common/layout/`)."""
from __future__ import annotations

import struct

import pytest

from _common.layout.offset_index import read_entries
from _common.layout.row_edit import add_item, find_node, remove_item, set_value, value_text
from _common.layout.row_key import find_row_key, read_keys
from _common.layout.store import layouts_of as compiled_layouts_of
from _common.layout.table_file import TableFile, open_table
from _common.layout.table_write import SectionEdit, write_table
from _common.layout.values import (
    ValueProblem,
    decode_chars,
    decode_string,
    encode_chars,
    encode_hex,
    encode_number,
    encode_string,
    number_text,
)
from tests.fixtures import load_binary_fixture
from tests.layout_tables import GEAR, GEAR_OFFSET, GEARS, OPTION, SIGN, SIGNS, TEXTS, gear_files, gear_row, layouts_of, reader, sign_file

ROWS = "rows"


def _gear(files: dict[str, bytes] | None = None) -> TableFile:
    layouts = layouts_of(GEAR)
    assert layouts is not None
    return open_table(GEAR, layouts, None, reader(files or gear_files()))


def _sign(data: bytes | None = None) -> TableFile:
    layouts = layouts_of(SIGN)
    assert layouts is not None
    return open_table(SIGN, layouts, None, reader({SIGN: data or sign_file()}))


# ── Values ───────────────────────────────────────────────────────────────────

@pytest.mark.parametrize(("type_name", "text"), [("u8", "255"), ("i32", "-5"), ("u64", str(2**64 - 1)), ("f32", "0.1"), ("f64", "0.1")])
def test_a_number_reads_back_as_the_text_it_was_written_from(type_name: str, text: str) -> None:
    assert number_text(type_name, encode_number(type_name, text)) == text


def test_the_largest_float_has_a_text() -> None:
    raw = bytes.fromhex("ffff7f7f")

    assert encode_number("f32", number_text("f32", raw)) == raw


@pytest.mark.parametrize(("type_name", "text", "key"), [
    ("u8", "256", "outOfRange"), ("u32", "-1", "outOfRange"), ("u32", "many", "notNumber"), ("f32", "1e99", "notNumber"), ("f32", "nan", "notNumber"),
])
def test_a_number_that_does_not_fit_is_refused(type_name: str, text: str, key: str) -> None:
    with pytest.raises(ValueProblem) as problem:
        encode_number(type_name, text)

    assert problem.value.key == key


def test_a_table_string_turns_wide_only_when_it_has_to() -> None:
    assert encode_string("pstr", "Inn")[0] == 0
    assert encode_string("pstr", "여관")[0] == 1
    assert decode_string("pstr", encode_string("pstr", "여관")) == "여관"


def test_fixed_text_and_hex_must_fit_their_field() -> None:
    assert decode_chars("char", encode_chars("char", "ab", 4)) == "ab"
    with pytest.raises(ValueProblem):
        encode_chars("char", "abcde", 4)
    with pytest.raises(ValueProblem):
        encode_hex("01 02", 3)


# ── Rows ─────────────────────────────────────────────────────────────────────

def test_a_longer_text_moves_the_fields_behind_it() -> None:
    fmt = _gear().row_format(ROWS)

    changed = set_value(fmt, gear_row(GEARS[0]), ("body", "name"), "Longsword")

    assert changed == gear_row((10, "Longsword", 1.5, GEARS[0][3]))


def test_adding_and_removing_an_item_updates_the_count() -> None:
    fmt = _gear().row_format(ROWS)
    row = gear_row(GEARS[0])

    grown = add_item(fmt, row, ("body", "parts"))

    assert grown == gear_row((10, "Sword", 1.5, ((501, 2), (502, 1), (502, 1))))
    assert remove_item(fmt, grown, ("body", "parts"), 2) == row


def test_a_count_cannot_be_typed() -> None:
    fmt = _gear().row_format(ROWS)

    with pytest.raises(ValueProblem) as problem:
        set_value(fmt, gear_row(GEARS[0]), ("body", "part_count"), "9")

    assert problem.value.key == "notEditable"


# ── Files ────────────────────────────────────────────────────────────────────

def test_the_companion_follows_a_row_that_grows() -> None:
    table = _gear()
    gears = [GEARS[0], (20, "Tower Shield", 4.0, ()), *GEARS[2:]]

    written = write_table(table, {ROWS: SectionEdit(changed={1: gear_row(gears[1])})})

    assert written == gear_files(gears)


def test_a_change_of_the_same_size_leaves_the_companion_out() -> None:
    row = gear_row((20, "Shield", 9.0, ()))

    assert list(write_table(_gear(), {ROWS: SectionEdit(changed={1: row})})) == [GEAR]


def test_an_added_row_goes_to_its_keys_place_in_the_companion() -> None:
    written = write_table(_gear(), {ROWS: SectionEdit(added=[(3, gear_row((25, "Axe", 3.0, ())))])})
    index = [struct.unpack_from("<I", written[GEAR_OFFSET], 4 + 12 * row)[0] for row in range(5)]

    assert index == [10, 20, 25, 30, 40]
    assert _gear(written).row_bytes(ROWS, 4) == gear_row((25, "Axe", 3.0, ()))


def test_a_renamed_key_moves_in_the_companion() -> None:
    written = write_table(_gear(), {ROWS: SectionEdit(changed={0: gear_row((35, *GEARS[0][1:]))})})
    index = [struct.unpack_from("<I", written[GEAR_OFFSET], 4 + 12 * row)[0] for row in range(4)]

    assert index == [20, 30, 35, 40]
    assert _gear(written).row_bytes(ROWS, 0) == gear_row((35, *GEARS[0][1:]))


def test_a_taken_key_is_refused() -> None:
    with pytest.raises(ValueProblem) as problem:
        write_table(_gear(), {ROWS: SectionEdit(added=[(0, gear_row(GEARS[1]))])})

    assert problem.value.key == "keyTaken"


def test_removed_rows_and_new_strings_move_the_string_table() -> None:
    written = write_table(_sign(), {ROWS: SectionEdit(removed=frozenset({1}))}, ["Bank"])

    assert written == {SIGN: sign_file([SIGNS[0], *SIGNS[2:]], [*TEXTS, "Bank"])}


def test_a_file_without_rows_is_one_row() -> None:
    layouts = layouts_of(OPTION)
    assert layouts is not None
    data = struct.pack("<4I", 12, 2, 501, 502)
    table = open_table(OPTION, layouts, None, reader({OPTION: data}))
    fmt = table.row_format("file")

    row = add_item(fmt, set_value(fmt, table.row_bytes("file", 0), ("wave_count",), "15"), ("ids",))

    assert write_table(table, {"file": SectionEdit(changed={0: row})}) == {OPTION: struct.pack("<5I", 15, 3, 501, 502, 502)}


def test_a_companion_the_layout_does_not_describe_keeps_the_row_sizes() -> None:
    layouts = layouts_of(SIGN)
    assert layouts is not None
    table = open_table(SIGN, layouts, None, reader({SIGN: sign_file(), "signoffset.bss": b""}))

    assert not table.can_resize
    with pytest.raises(ValueProblem):
        write_table(table, {ROWS: SectionEdit(removed=frozenset({1}))})


def test_the_key_is_found_with_every_field_that_repeats_it() -> None:
    table = _gear()

    key = find_row_key(table, ROWS)

    assert key is not None and key.parts == ((("gear_key",), ("body", "gear_key")),)
    assert read_keys(table, ROWS, key) == [(10,), (20,), (30,), (40,)]


def _index_entries(table: TableFile) -> list[tuple[int, int]]:
    assert table.index is not None
    entries = read_entries(table.index)
    assert entries is not None
    return [(entry.offset, entry.size) for entry in entries]


# ── Tables of the client ─────────────────────────────────────────────────────

@pytest.mark.parametrize("name", ["buffsimply.bss", "skillsimply.dbss", "skill.dbss", "title.dbss", "acceptquest.bss"])
def test_a_removed_row_put_back_gives_the_same_files(name: str) -> None:
    """The table comes back byte for byte. The client's companions follow no key order, so their rows compare sorted."""
    layouts = compiled_layouts_of(name)
    assert layouts is not None
    companion = f"{name.rpartition('.')[0]}offset.dbss"
    files = {name: load_binary_fixture(name)}
    if name.endswith(".dbss"):
        files[companion] = load_binary_fixture(companion)
    table = open_table(name, layouts, None, files.get)
    section = table.row_sections[0]
    row = len(section.spans) // 2

    without = {**files, **write_table(table, {section.name: SectionEdit(removed=frozenset({row}))})}
    smaller = open_table(name, layouts, None, without.get)
    back = write_table(smaller, {section.name: SectionEdit(added=[(row - 1, table.row_bytes(section.name, row))])})

    assert len(smaller.section(section.name).spans) == len(section.spans) - 1
    restored = {**without, **back}
    assert restored[name] == files[name]
    if companion in files:
        assert len(restored[companion]) == len(files[companion])
        assert _index_entries(table) == _index_entries(open_table(name, layouts, None, restored.get))


def test_a_value_set_in_a_client_table_reads_back() -> None:
    data = load_binary_fixture("buffsimply.bss")
    layouts = compiled_layouts_of("buffsimply.bss")
    assert layouts is not None
    table = open_table("buffsimply.bss", layouts, None, {"buffsimply.bss": data}.get)
    section = table.row_sections[0].name
    fmt = table.row_format(section)

    row = set_value(fmt, table.row_bytes(section, 3), ("display_order",), "77")
    written = write_table(table, {section: SectionEdit(changed={3: row})})["buffsimply.bss"]

    again = open_table("buffsimply.bss", layouts, None, {"buffsimply.bss": written}.get)
    changed = again.row_bytes(section, 3)
    assert value_text(find_node(fmt.read(changed), ("display_order",)), changed) == "77"
