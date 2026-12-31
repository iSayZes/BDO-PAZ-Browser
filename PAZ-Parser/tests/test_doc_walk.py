"""The layout walk and the Versions section, on bytes the tests build."""
from __future__ import annotations

import struct
from dataclasses import replace
from pathlib import Path
from typing import Any

import pytest

from format_docs import fit as doc_fit
from format_docs import check_doc, check_run, read_layouts
from format_docs.check_run import Client, Status, UnreadableFile, check_doc_file
from format_docs.fit import fit_layouts
from format_docs.doc_index import doc_files, index_rows
from _common.layout.model import Layout
from format_docs.versions import (
    ClientCheck,
    VersionRow,
    current_rows,
    merge_clients,
    merge_rows,
    read_clients,
    read_rows,
    render_rows,
    write_rows,
)
from _common.layout.walk_model import FileFit, LayoutFit, LayoutMiss, Unwalkable
from paz import native_backend

VERSIONS = (
    "## Versions\n\n"
    "<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->\n\n"
    "<!-- versions:end -->\n"
)


@pytest.fixture(autouse=True, params=["python", "native"])
def _each_walk(request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch) -> None:
    """Runs every test on both walks: `walker.py`, and `_bdo_native.walk_layout` where it is built."""
    if request.param == "python":
        monkeypatch.setattr(native_backend, "WALK_LAYOUT", None)
    elif native_backend.WALK_LAYOUT is None:
        pytest.skip("_bdo_native.walk_layout is not built")


def _table(heading: str, *rows: tuple[str, str, str]) -> str:
    lines = [f"### {heading}", "", "| Offset | Type | Field | Notes |", "| --- | --- | --- | --- |"]
    lines += [f"| `{offset}` | {type_text} | {name} | note |" for offset, type_text, name in rows]
    return "\n".join(lines) + "\n"


def _doc(*structures: str, layouts: str | None = None) -> str:
    body = layouts if layouts is not None else "## Layout 1\n\n" + "\n".join(structures)
    return f"# `test.bss` Format\n\n## Purpose\n\nRows.\n\n{VERSIONS}\n{body}"


def _fit(text: str, files: dict[str, bytes]) -> LayoutFit | tuple[LayoutMiss, ...]:
    layouts, problems = read_layouts(text)
    assert problems == ()
    return fit_layouts(layouts, files)


def _str16(text: str) -> bytes:
    return struct.pack("<Q", len(text)) + text.encode("utf-16-le")


def _pstr(text: str) -> bytes:
    raw = text.encode("utf-8")
    return struct.pack("<BI", 0, len(raw)) + raw


COUNTED = _table("File Layout", ("+0x00", "u32", "count"), ("+0x04", "Row[count]", "rows"))
ROW = _table("Row (8 bytes)", ("+0x00", "u32", "key"), ("+0x04", "u32", "unknown_04"))


def test_a_file_that_walks_to_its_end_fits_with_known_and_unknown_bytes() -> None:
    data = struct.pack("<I", 2) + struct.pack("<II", 1, 0) * 2

    fit = _fit(_doc(COUNTED, ROW), {"test.bss": data})

    assert isinstance(fit, LayoutFit)
    file = fit.files[0]
    assert (file.known, file.unknown, file.size) == (12, 8, 20)
    assert file.rows["Row"].count == 2


def test_a_file_with_bytes_left_over_names_where_the_fields_end() -> None:
    data = struct.pack("<I", 1) + struct.pack("<II", 1, 0) + b"\x00"

    misses = _fit(_doc(COUNTED, ROW), {"test.bss": data})

    assert isinstance(misses, tuple)
    assert misses[0].error.message == "the fields end at 0xC, the file ends at 0xD"


def test_a_count_past_the_end_names_the_field_and_the_missing_bytes() -> None:
    misses = _fit(_doc(COUNTED, ROW), {"test.bss": struct.pack("<I", 2) + struct.pack("<II", 1, 0)})

    assert isinstance(misses, tuple)
    assert (misses[0].error.structure, misses[0].error.field) == ("Row", "key")


def test_strings_need_a_zero_high_word_and_follow_on_by_their_length() -> None:
    row = _table("Row (variable: 12 bytes + name)", ("+0x00", "u32", "key"), ("+0x04", "str16", "name_kr"), ("name_kr+0x00", "u8", "unknown_after_name_kr"))
    good = struct.pack("<I", 1) + struct.pack("<I", 7) + _str16("ab") + b"\x01"
    bad = struct.pack("<I", 1) + struct.pack("<I", 7) + struct.pack("<II", 2, 1) + b"a\x00b\x00\x01"

    assert isinstance(_fit(_doc(COUNTED, row), {"test.bss": good}), LayoutFit)
    misses = _fit(_doc(COUNTED, row), {"test.bss": bad})
    assert isinstance(misses, tuple) and "high word" in misses[0].error.message


def test_a_pabr_string_table_and_a_trailer_read_from_the_end() -> None:
    layout = _table(
        "File Layout",
        ("+0x00", "char[4]", "magic"), ("+0x04", "u32", "count"), ("+0x08", "Row[count]", "rows"),
        ("rows+0x00", "String Table", "string_table"), ("string_table+0x00", "u32", "table_start"), ("string_table+0x04", "u32", "zero"),
    )
    strings = _table("String Table (variable: 4 bytes + strings)", ("+0x00", "u32", "string_count"), ("+0x04", "pstr[string_count]", "strings"))
    data = b"PABR" + struct.pack("<I", 1) + struct.pack("<II", 5, 0)
    data += struct.pack("<I", 2) + _pstr("a") + _pstr("bc") + struct.pack("<II", len(data), 0)

    assert isinstance(_fit(_doc(layout, ROW, strings), {"test.bss": data}), LayoutFit)


def test_an_array_runs_up_to_a_field_read_from_the_end_of_the_file() -> None:
    layout = _table("File Layout", ("+0x00", "u32[..end_of_data]", "values"), ("EOF-0x08", "u32", "end_of_data"), ("EOF-0x04", "u32", "zero"))
    data = struct.pack("<III", 1, 2, 3) + struct.pack("<II", 12, 0)

    fit = _fit(_doc(layout), {"test.bss": data})

    assert isinstance(fit, LayoutFit) and fit.files[0].known == 20


def test_while_stops_before_the_row_that_holds_the_stop_value() -> None:
    layout = _table("File Layout", ("+0x00", "Row[while key != 200]", "rows"), ("rows+0x00", "Row[..end]", "slots"))
    data = struct.pack("<II", 1, 0) + struct.pack("<II", 2, 0) + struct.pack("<II", 200, 0)

    fit = _fit(_doc(layout, ROW), {"test.bss": data})

    assert isinstance(fit, LayoutFit) and fit.files[0].rows["Row"].count == 3


def test_conditions_and_a_union_pick_one_branch() -> None:
    row = _table(
        "Row (variable: 1 bytes + body)",
        ("+0x00", "u8", "kind"), ("+0x01", "u32 if kind = 2", "body_a"), ("body_a+0x00", "u16 if kind != 2", "body_b"),
    )
    data = struct.pack("<I", 2) + struct.pack("<BI", 2, 9) + struct.pack("<BH", 1, 9)

    fit = _fit(_doc(COUNTED, row), {"test.bss": data})

    assert isinstance(fit, LayoutFit) and fit.files[0].rows["Row"].smallest == 3


def test_a_clause_outside_the_grammar_is_reported() -> None:
    row = _table(
        "Row (variable: 9 bytes + name and tail)",
        ("+0x00", "u8", "kind"), ("+0x01", "str8", "name"),
        ("name+0x00", "u16 if name !^= HH_ and kind > 5", "unknown_other"),
    )

    messages = [problem.message for problem in check_doc(_doc(COUNTED, row))]
    assert any("is not `field = value`" in message for message in messages)


def test_or_conditions_pick_the_branch_for_each_row() -> None:
    row = _table(
        "Row (variable: 9 bytes + name and tail)",
        ("+0x00", "u8", "kind"), ("+0x01", "str8", "name"),
        ("name+0x00", "u32 if name ^= HH_ or kind = 5", "unknown_house"),
        ("unknown_house+0x00", "u16 if name !^= HH_ and kind != 5", "unknown_other"),
    )
    house = struct.pack("<B", 1) + struct.pack("<Q", 4) + b"HH_a" + struct.pack("<I", 7)
    empty = struct.pack("<B", 5) + struct.pack("<Q", 0) + struct.pack("<I", 7)
    other = struct.pack("<B", 1) + struct.pack("<Q", 1) + b"x" + struct.pack("<H", 7)
    data = struct.pack("<I", 3) + house + empty + other

    fit = _fit(_doc(COUNTED, row), {"test.bss": data})

    assert isinstance(fit, LayoutFit)
    assert (fit.files[0].rows["Row"].smallest, fit.files[0].rows["Row"].largest) == (12, 17)


def test_a_two_dimensional_array_takes_both_counts_from_fields() -> None:
    grid = _table(
        "File Layout", ("+0x00", "u8", "width"), ("+0x01", "u8", "height"), ("+0x02", "u16[height][width]", "cells"),
    )
    data = struct.pack("<BB", 3, 2) + struct.pack("<6H", *range(6))

    assert isinstance(_fit(_doc(grid), {"test.bss": data}), LayoutFit)


def test_a_structure_sized_by_its_offset_file_reads_rest_and_end_rows() -> None:
    main = _table("File Layout", ("+0x00", "u32", "count"), ("+0x04", "Payload[count]", "payloads"))
    payload = _table(
        "Payload (variable: 6 bytes, size from `testoffset.dbss`)",
        ("+0x00", "u32", "key"), ("+0x04", "bytes[rest]", "unknown_04"), ("end-0x02", "u16", "unknown_end"),
    )
    offsets = _table("`testoffset.dbss`", ("+0x00", "u32", "count"), ("+0x04", "Offset Row[count]", "rows"))
    offset_row = _table("Offset Row (8 bytes)", ("+0x00", "u32", "data_offset"), ("+0x04", "u32", "data_size"))
    data = struct.pack("<I", 2) + struct.pack("<I", 1) + b"xyz" + struct.pack("<H", 0) + struct.pack("<I", 2) + struct.pack("<H", 0)
    offset_file = struct.pack("<I", 2) + struct.pack("<II", 4, 9) + struct.pack("<II", 13, 6)

    fit = _fit(_doc(main, payload, offsets, offset_row), {"test.bss": data, "testoffset.dbss": offset_file})

    assert isinstance(fit, LayoutFit)
    assert fit.files[0].rows["Payload"].smallest == 6 and fit.files[0].rows["Payload"].largest == 9


OFFSETS = _table("`testoffset.dbss`", ("+0x00", "u32", "count"), ("+0x04", "Offset Row[count]", "rows"))
OFFSET_ROW = _table("Offset Row (8 bytes)", ("+0x00", "u32", "data_offset"), ("+0x04", "u32", "data_size"))
PAYLOADS = _table("File Layout", ("+0x00", "u32", "count"), ("+0x04", "Payload[count]", "payloads"))
PAYLOAD_HEADING = "Payload (variable: 8 bytes, size from `testoffset.dbss`)"


def test_a_garbage_count_stops_at_the_end_of_its_sized_structure() -> None:
    payload = _table(PAYLOAD_HEADING, ("+0x00", "u32", "part_count"), ("+0x04", "Part[part_count]", "parts"))
    part = _table("Part (4 bytes)", ("+0x00", "u32", "value"))
    # The first payload holds one part but counts 1,000, and the second one is long enough to feed them all.
    data = struct.pack("<I", 2) + struct.pack("<II", 1000, 7) + struct.pack("<I", 2000) + bytes(4 * 2000)
    offset_file = struct.pack("<I", 2) + struct.pack("<II", 4, 8) + struct.pack("<II", 12, 8004)

    misses = _fit(_doc(PAYLOADS, payload, part, OFFSETS, OFFSET_ROW), {"test.bss": data, "testoffset.dbss": offset_file})

    assert isinstance(misses, tuple)
    assert (misses[0].error.structure, misses[0].error.offset) == ("Part", 12)


@pytest.mark.parametrize(("older_row", "walks"), [("", 1), (OFFSET_ROW.replace("data_size", "payload_size"), 2)])
def test_an_offset_file_is_walked_again_only_by_a_layout_that_changes_it(
    older_row: str, walks: int, monkeypatch: pytest.MonkeyPatch
) -> None:
    newest = _table(PAYLOAD_HEADING, ("+0x00", "u32", "key"), ("+0x04", "u8 = 9", "flag"), ("+0x05", "bytes[rest]", "unknown_05"))
    older = _table(PAYLOAD_HEADING, ("+0x00", "u32", "key"), ("+0x04", "bytes[rest]", "unknown_04"))
    layouts = "## Layout 2\n\n" + "\n".join((PAYLOADS, newest, OFFSETS, OFFSET_ROW)) + "\n## Layout 1\n\n" + "\n".join((older, older_row))
    data = struct.pack("<I", 1) + struct.pack("<II", 5, 0)
    offset_file = struct.pack("<I", 1) + struct.pack("<II", 4, 8)
    walked: list[str] = []
    walk_file = doc_fit.walk_file

    def counted(name: str, *args: Any) -> tuple[FileFit, dict[int, int]]:
        walked.append(name)
        return walk_file(name, *args)

    monkeypatch.setattr(doc_fit, "walk_file", counted)
    fit = _fit(_doc(layouts=layouts), {"test.bss": data, "testoffset.dbss": offset_file})

    assert isinstance(fit, LayoutFit)
    assert fit.layout == 1 and [file.file for file in fit.files] == ["test.bss", "testoffset.dbss"]
    assert walked.count("testoffset.dbss") == walks


def test_an_older_layout_fits_when_the_newest_does_not() -> None:
    old_row = _table("Row (6 bytes)", ("+0x00", "u16", "key"), ("+0x02", "u32", "unknown_04"))
    layouts = f"## Layout 2\n\n{COUNTED}\n{ROW}\n## Layout 1\n\n{old_row}"
    data = struct.pack("<I", 2) + struct.pack("<HI", 1, 0) * 2

    fit = _fit(_doc(layouts=layouts), {"test.bss": data})

    assert isinstance(fit, LayoutFit) and fit.layout == 1


def test_scanned_bytes_cannot_be_walked() -> None:
    row = _table("Row (variable: 4 bytes + scan)", ("+0x00", "bytes[scan]", "unknown_gap"), ("unknown_gap+0x00", "u32", "key"))

    with pytest.raises(Unwalkable):
        _fit(_doc(COUNTED, row), {"test.bss": struct.pack("<I", 1) + b"\x00" * 4})


def _version(layout: int, client: int, size: int) -> VersionRow:
    return VersionRow(layout, client, client, "test.bss", size, "2 Row", "8", size - 4, 4)


def test_a_client_widens_its_layouts_range_and_an_older_one_keeps_the_newer_sizes() -> None:
    merged = merge_rows([_version(2, 3464, 100)], [_version(2, 3473, 120)])
    older = merge_rows(merged, [_version(2, 3401, 90)])

    assert [(row.first, row.checked, row.size) for row in older] == [(3401, 3473, 120)]


def test_rows_of_other_layouts_are_never_dropped() -> None:
    merged = merge_rows([_version(1, 3401, 90)], [_version(2, 3464, 100)])

    assert [row.layout for row in merged] == [2, 1]


def test_a_row_whose_checked_client_moved_to_another_layout_is_dropped() -> None:
    # Layout 1 became Layout 2 when an older Layout 1 was found: the old row still names client 3464.
    stale = VersionRow(1, 3401, 3464, "test.bss", 90, "2 Row", "8", 86, 4)
    clients = merge_clients([], [ClientCheck(3464, 2, True), ClientCheck(3401, 1, True)])

    assert current_rows([stale, _version(2, 3464, 100)], clients) == (_version(2, 3464, 100),)


def test_a_range_whose_first_client_moved_starts_at_the_first_client_that_still_fits() -> None:
    row = VersionRow(2, 3356, 3483, "test.bss", 100, "2 Row", "8", 96, 4)
    clients = merge_clients([], [ClientCheck(3483, 2, True), ClientCheck(3402, 2, True), ClientCheck(3356, 1, True)])

    assert [(kept.first, kept.checked) for kept in current_rows([row], clients)] == [(3402, 3483)]


def test_a_row_whose_checked_client_now_fits_no_layout_is_dropped() -> None:
    row = VersionRow(2, 1991, 2372, "test.bss", 100, "2 Row", "8", 96, 4)
    clients = merge_clients([], [ClientCheck(2372, None, True), ClientCheck(2335, 2, True), ClientCheck(1991, 2, True)])

    assert current_rows([row], clients) == ()


def test_a_range_whose_first_client_now_fits_no_layout_starts_at_the_first_client_that_still_fits() -> None:
    row = VersionRow(4, 2932, 3381, "test.bss", 100, "2 Row", "8", 96, 4)
    clients = merge_clients([], [ClientCheck(3381, 4, True), ClientCheck(3258, 4, True), ClientCheck(2932, None, True)])

    assert [(kept.first, kept.checked) for kept in current_rows([row], clients)] == [(3258, 3381)]


def test_clients_the_table_does_not_hold_or_without_the_file_leave_a_row_as_it_is() -> None:
    row = VersionRow(1, 1784, 3002, "test.bss", 100, "2 Row", "8", 96, 4)
    # A doc of several files: client 1784 misses another file, so the doc reads No file there.
    clients = merge_clients([], [ClientCheck(3002, 1, True), ClientCheck(1784, None, False), ClientCheck(805, 1, True)])

    assert current_rows([row], ()) == (row,)
    assert current_rows([row], clients) == (row,)


def test_a_renumber_read_newest_first_keeps_every_layouts_rows_across_flushes() -> None:
    # An older Layout 1 was found at 3300: Layouts 1 and 2 became 2 and 3. check_docs writes in timed flushes,
    # so each client lands on a text whose older clients still hold the stale numbers.
    stale_rows = [VersionRow(2, 3464, 3483, "test.bss", 110, "2 Row", "8", 106, 4), _version(1, 3401, 90)]
    stale_rows[1] = replace(stale_rows[1], checked=3458)
    stale_clients = merge_clients([], [ClientCheck(3483, 2, True), ClientCheck(3458, 1, True), ClientCheck(3401, 1, True)])
    text = write_rows(_doc(COUNTED, ROW), stale_rows, stale_clients, newest_layout=2)
    fresh = ((3483, 3, 110), (3458, 2, 90), (3401, 2, 90), (3300, 1, 70))

    for client, layout, size in fresh:
        update = check_run.VersionsUpdate(3, ClientCheck(client, layout, True), (_version(layout, client, size),))
        text = check_run.apply_updates(text, [update])

    assert [(row.layout, row.first, row.checked, row.size) for row in read_rows(text)] == [
        (3, 3483, 3483, 110), (2, 3401, 3458, 90), (1, 3300, 3300, 70)
    ]


def test_the_versions_block_round_trips_and_names_the_newest_layout_and_later() -> None:
    rows = merge_rows([], [_version(2, 3464, 1_000), _version(1, 3401, 900)])
    clients = merge_clients([], [ClientCheck(3464, 2, True), ClientCheck(3401, 1, True), ClientCheck(2107, None, True), ClientCheck(1230, None, False)])
    text = write_rows(_doc(COUNTED, ROW), rows, clients, newest_layout=2)

    assert "3464 and later" in render_rows(rows, clients, 2)
    assert read_rows(text) == rows
    assert read_clients(text) == clients
    assert write_rows(text, read_rows(text), read_clients(text), newest_layout=2) == text


def test_a_client_read_again_keeps_only_its_new_result_and_the_newest_client_comes_first() -> None:
    merged = merge_clients([ClientCheck(1784, 1, True), ClientCheck(1230, None, False)], [ClientCheck(1230, 1, True), ClientCheck(3474, 2, True)])

    assert merged == (ClientCheck(3474, 2, True), ClientCheck(1784, 1, True), ClientCheck(1230, 1, True))


ONE_ROW = struct.pack("<I", 1) + struct.pack("<II", 1, 0)
ROWS_INDEX = {"test_bss.md": [("test.bss", "Rows")]}


def _client(number: int, reads: list[int] | None = None) -> Client:
    """A client holding `test.bss` with one row; `reads` collects its number on every read."""
    def read_file(name: str) -> bytes | None:
        if reads is not None:
            reads.append(number)
        return ONE_ROW if name == "test.bss" else None

    return Client(number, read_file)


def test_check_doc_file_writes_versions_once_and_then_reports_ok(tmp_path: Path) -> None:
    doc = tmp_path / "test_bss.md"
    doc.write_text(_doc(COUNTED, ROW), encoding="utf-8")

    first = check_doc_file(doc, ROWS_INDEX, _client(3473))
    second = check_doc_file(doc, ROWS_INDEX, _client(3473), recheck=True)

    assert (first.status, second.status) == (Status.UPDATED, Status.OK)
    assert "| 1      | 3473 and later | `test.bss`" in doc.read_text(encoding="utf-8")
    assert read_clients(doc.read_text(encoding="utf-8")) == (ClientCheck(3473, 1, True),)


def test_a_client_checked_against_the_same_layouts_is_not_read_again(tmp_path: Path) -> None:
    doc = tmp_path / "test_bss.md"
    doc.write_text(_doc(COUNTED, ROW), encoding="utf-8")
    reads: list[int] = []
    check_doc_file(doc, ROWS_INDEX, _client(3473, reads))
    reads.clear()

    again = check_doc_file(doc, ROWS_INDEX, _client(3473, reads))
    forced = check_doc_file(doc, ROWS_INDEX, _client(3473, reads), recheck=True)

    assert again.status is Status.CHECKED_BEFORE
    assert not again.status.stops_commit
    assert forced.status is Status.OK
    assert reads == [3473]
    assert len(_fingerprints(doc)) == 1


def test_a_client_without_the_file_reads_its_na_copy_under_the_doc_file_name(tmp_path: Path) -> None:
    doc = tmp_path / "test_bss.md"
    doc.write_text(_doc(COUNTED, ROW), encoding="utf-8")
    na_only = Client(1000, lambda name: ONE_ROW if name == "#na#test.bss" else None)

    outcome = check_doc_file(doc, ROWS_INDEX, na_only)

    assert outcome.status is Status.UPDATED
    assert "| 1      | 1000 and later | `test.bss`" in doc.read_text(encoding="utf-8")
    assert read_clients(doc.read_text(encoding="utf-8")) == (ClientCheck(1000, 1, True),)


def test_a_client_with_both_copies_reads_the_plain_one(tmp_path: Path) -> None:
    doc = tmp_path / "test_bss.md"
    doc.write_text(_doc(COUNTED, ROW), encoding="utf-8")
    both = Client(1000, lambda name: {"test.bss": ONE_ROW, "#na#test.bss": b""}.get(name))

    outcome = check_doc_file(doc, ROWS_INDEX, both)

    assert outcome.status is Status.UPDATED
    assert read_clients(doc.read_text(encoding="utf-8")) == (ClientCheck(1000, 1, True),)


def _fingerprints(doc: Path) -> dict[int, str]:
    return {check.client: check.fingerprint for check in read_clients(doc.read_text(encoding="utf-8"))}


def test_a_note_edit_keeps_the_clients_and_a_layout_edit_reads_each_one_again(tmp_path: Path) -> None:
    doc = tmp_path / "test_bss.md"
    doc.write_text(_doc(COUNTED, ROW), encoding="utf-8")
    for number in (1784, 3473):
        check_doc_file(doc, ROWS_INDEX, _client(number))
    noted = doc.read_text(encoding="utf-8").replace("| u32 | key | note |", "| u32 | key | the row key |")
    doc.write_text(noted, encoding="utf-8")

    assert check_doc_file(doc, ROWS_INDEX, _client(1784)).status is Status.CHECKED_BEFORE

    old = _fingerprints(doc)
    doc.write_text(noted.replace("| unknown_04 |", "| value |"), encoding="utf-8")
    first = check_doc_file(doc, ROWS_INDEX, _client(3473))
    between = _fingerprints(doc)
    second = check_doc_file(doc, ROWS_INDEX, _client(1784))

    assert (first.status, second.status) == (Status.UPDATED, Status.UPDATED)
    assert between[1784] == old[1784] != between[3473]
    assert _fingerprints(doc) == {1784: between[3473], 3473: between[3473]}


LAYOUT_1 = "## Layout 1\n\n" + COUNTED + "\n" + ROW
TRIMMED_1 = "## Layout 1\n\n" + ROW
WIDE_ROW = _table("Row (12 bytes)", ("+0x00", "u32", "key"), ("+0x04", "u32", "unknown_04"), ("+0x08", "u32", "unknown_08"))
SAME_SIZE_ROW = _table("Row (8 bytes)", ("+0x00", "u32", "key"), ("+0x04", "u16", "value"), ("+0x06", "u16", "unknown_06"))


def _add_layout_2(doc: Path, row: str) -> None:
    """Gives the doc a Layout 2 with its own Row, and Layout 1 only the Row that differs."""
    text = doc.read_text(encoding="utf-8")
    layout_2 = "## Layout 2\n\n" + COUNTED + "\n" + row
    doc.write_text(text[: text.index("## Layout 1")] + layout_2 + "\n" + TRIMMED_1, encoding="utf-8")


def _checked_doc(tmp_path: Path, client: Client) -> Path:
    doc = tmp_path / "test_bss.md"
    doc.write_text(_doc(layouts=LAYOUT_1), encoding="utf-8")
    check_doc_file(doc, ROWS_INDEX, client)
    return doc


def _layouts_walked(monkeypatch: pytest.MonkeyPatch) -> list[tuple[int, ...]]:
    walked: list[tuple[int, ...]] = []

    def spy(layouts: tuple[Layout, ...], files: dict[str, bytes]) -> LayoutFit | tuple[LayoutMiss, ...]:
        walked.append(tuple(layout.number for layout in layouts))
        return fit_layouts(layouts, files)

    monkeypatch.setattr(check_run, "fit_layouts", spy)
    return walked


def test_a_new_layout_is_the_only_one_tried_on_a_client_checked_before(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    doc = _checked_doc(tmp_path, _client(3473))
    _add_layout_2(doc, WIDE_ROW)
    walked = _layouts_walked(monkeypatch)

    outcome = check_doc_file(doc, ROWS_INDEX, _client(3473))
    added = doc.read_text(encoding="utf-8")
    full = check_doc_file(doc, ROWS_INDEX, _client(3473), recheck=True)

    assert walked == [(2,), (2, 1)]
    assert (outcome.status, full.status) == (Status.UPDATED, Status.OK)
    assert read_clients(added) == (ClientCheck(3473, 1, True),)
    assert "| 1      | 3473    | `test.bss`" in added


def test_a_client_that_fits_the_old_and_the_new_layout_stops_the_check(tmp_path: Path) -> None:
    doc = _checked_doc(tmp_path, _client(3473))
    _add_layout_2(doc, SAME_SIZE_ROW)
    before = doc.read_text(encoding="utf-8")

    outcome = check_doc_file(doc, ROWS_INDEX, _client(3473))

    assert outcome.status is Status.TWO_FIT and outcome.status.stops_commit
    assert outcome.messages[0] == "client 3473 fits Layout 1 and the new Layout 2"
    assert doc.read_text(encoding="utf-8") == before


def test_a_table_without_rows_keeps_its_older_layout(tmp_path: Path) -> None:
    empty = Client(3473, lambda name: struct.pack("<I", 0) if name == "test.bss" else None)
    doc = _checked_doc(tmp_path, empty)
    _add_layout_2(doc, WIDE_ROW)

    assert check_doc_file(doc, ROWS_INDEX, empty).status is Status.UPDATED
    assert read_clients(doc.read_text(encoding="utf-8")) == (ClientCheck(3473, 1, True),)


def test_a_table_without_rows_takes_the_layout_of_its_neighbour_and_widens_that_range(tmp_path: Path) -> None:
    def client(number: int, data: bytes) -> Client:
        return Client(number, lambda name: data if name == "test.bss" else None)

    empty = struct.pack("<I", 0)
    doc = tmp_path / "test_bss.md"
    doc.write_text(_doc(layouts=LAYOUT_1), encoding="utf-8")
    _add_layout_2(doc, WIDE_ROW)
    wide, narrow = struct.pack("<4I", 1, 1, 0, 0), struct.pack("<3I", 1, 1, 0)

    for number, data in ((3561, empty), (3483, wide), (3464, empty), (3458, narrow), (3401, empty)):
        check_doc_file(doc, ROWS_INDEX, client(number, data))

    text = doc.read_text(encoding="utf-8")
    assert {check.client: check.layout for check in read_clients(text)} == {3561: 2, 3483: 2, 3464: 2, 3458: 1, 3401: 1}
    assert [(row.layout, row.first, row.checked) for row in read_rows(text)] == [(2, 3464, 3561), (1, 3401, 3458)]


def test_a_deferred_check_hands_over_a_table_without_rows_even_when_the_doc_would_not_change(tmp_path: Path) -> None:
    # The newer neighbour's change to Layout 1 can still wait in the caller, so the caller has to place this one.
    empty = Client(3401, lambda name: struct.pack("<I", 0) if name == "test.bss" else None)
    doc = tmp_path / "test_bss.md"
    doc.write_text(_doc(layouts=LAYOUT_1), encoding="utf-8")
    _add_layout_2(doc, WIDE_ROW)
    check_doc_file(doc, ROWS_INDEX, empty)
    text = doc.read_text(encoding="utf-8")

    outcome = check_doc_file(doc, ROWS_INDEX, empty, recheck=True, defer_write=True)

    assert outcome.update is not None
    narrow = check_run.VersionsUpdate(2, replace(outcome.update.check, client=3458, layout=1), (_version(1, 3458, 12),))
    merged = check_run.apply_updates(text, [narrow, outcome.update])
    assert {check.client: check.layout for check in read_clients(merged)} == {3458: 1, 3401: 1}


def test_a_file_that_left_the_doc_loses_its_rows(tmp_path: Path) -> None:
    doc = _checked_doc(tmp_path, _client(3473))
    moved = replace(_version(1, 3473, 20), file="moved.bss")
    text = doc.read_text(encoding="utf-8")
    doc.write_text(write_rows(text, [*read_rows(text), moved], read_clients(text), newest_layout=1), encoding="utf-8")
    assert len(read_rows(doc.read_text(encoding="utf-8"))) == 2

    check_doc_file(doc, ROWS_INDEX, _client(3473), recheck=True)

    assert [row.file for row in read_rows(doc.read_text(encoding="utf-8"))] == ["test.bss"]


def test_a_client_without_a_layout_takes_the_new_one_when_it_fits(tmp_path: Path) -> None:
    wide = Client(3561, lambda name: struct.pack("<4I", 1, 1, 0, 0) if name == "test.bss" else None)
    doc = _checked_doc(tmp_path, wide)
    assert read_clients(doc.read_text(encoding="utf-8")) == (ClientCheck(3561, None, True),)
    _add_layout_2(doc, WIDE_ROW)

    assert check_doc_file(doc, ROWS_INDEX, wide).status is Status.UPDATED
    text = doc.read_text(encoding="utf-8")
    assert read_clients(text) == (ClientCheck(3561, 2, True),)
    assert "| 2      | 3561 and later | `test.bss`" in text


def test_a_client_without_the_file_is_not_opened_for_a_new_layout(tmp_path: Path) -> None:
    doc = _checked_doc(tmp_path, Client(435, lambda name: None))
    _add_layout_2(doc, WIDE_ROW)
    reads: list[int] = []

    assert check_doc_file(doc, ROWS_INDEX, _client(435, reads)).status is Status.UPDATED
    assert reads == []
    assert read_clients(doc.read_text(encoding="utf-8")) == (ClientCheck(435, None, False),)


def test_a_change_to_an_older_layout_reads_every_layout_again(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    doc = _checked_doc(tmp_path, _client(3473))
    _add_layout_2(doc, WIDE_ROW)
    text = doc.read_text(encoding="utf-8")
    start = text.index("## Layout 1")
    doc.write_text(text[:start] + text[start:].replace("unknown_04", "value"), encoding="utf-8")
    walked = _layouts_walked(monkeypatch)

    check_doc_file(doc, ROWS_INDEX, _client(3473))

    assert walked == [(2, 1)]


def _sizes_block(sizes: str) -> str:
    coverage = "| Layout | File | Known | Unknown |\n| --- | --- | --- | --- |\n| 2 | `test.bss` | 96 B | 4 B |\n| 1 | `test.bss` | 86 B | 4 B |\n"
    clients = (
        "| Client | Result | Checked against |\n| --- | --- | --- |\n"
        "| 3483 | Layout 2 | - |\n| 3464 | Layout 2 | - |\n| 3458 | Layout 1 | - |\n| 3401 | Layout 1 | - |\n"
    )
    return _doc(COUNTED, ROW).replace("-->\n\n<!-- versions:end", f"-->\n\n{sizes}\n{coverage}\n{clients}\n<!-- versions:end")


def test_the_sizes_rows_take_their_newest_client_from_the_range_end_or_the_clients_table() -> None:
    sizes = (
        "| Layout | Clients | File | Bytes | Records | Row bytes |\n| --- | --- | --- | --- | --- | --- |\n"
        "| 2 | 3464 and later | `test.bss` | 100 | 2 Row | 8 |\n| 1 | 3401 to 3458 | `test.bss` | 90 | 2 Row | 8 |\n"
    )

    assert [(row.layout, row.first, row.checked) for row in read_rows(_sizes_block(sizes))] == [(2, 3464, 3483), (1, 3401, 3458)]


def test_a_sizes_table_with_the_old_checked_column_is_still_read() -> None:
    sizes = (
        "| Layout | Clients | Checked | File | Bytes | Records | Row bytes |\n| --- | --- | --- | --- | --- | --- | --- |\n"
        "| 2 | 3464 and later | 3483 | `test.bss` | 100 | 2 Row | 8 |\n| 1 | 3401 to 3458 | 3458 | `test.bss` | 90 | 2 Row | 8 |\n"
    )

    assert [(row.layout, row.first, row.checked) for row in read_rows(_sizes_block(sizes))] == [(2, 3464, 3483), (1, 3401, 3458)]


def test_a_doc_whose_layouts_read_back_empty_is_skipped_and_writes_nothing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    doc = tmp_path / "test_bss.md"
    doc.write_text(_doc(COUNTED, ROW), encoding="utf-8")
    before = doc.read_text(encoding="utf-8")
    # what a worker read while another rewrote the doc it shares layouts with
    monkeypatch.setattr(check_run, "read_layouts", lambda text, folder=None: ((), ()))

    outcome = check_doc_file(doc, ROWS_INDEX, Client(1058, lambda name: None))

    assert outcome.status is Status.SKIPPED
    assert doc.read_text(encoding="utf-8") == before


def test_a_deferred_write_leaves_the_doc_and_hands_back_what_a_direct_write_stores(tmp_path: Path) -> None:
    deferred, direct = tmp_path / "deferred" / "test_bss.md", tmp_path / "direct" / "test_bss.md"
    for doc in (deferred, direct):
        doc.parent.mkdir()
        doc.write_text(_doc(COUNTED, ROW), encoding="utf-8")
    before = deferred.read_text(encoding="utf-8")

    held = check_doc_file(deferred, ROWS_INDEX, _client(3473), defer_write=True)
    written = check_doc_file(direct, ROWS_INDEX, _client(3473))

    assert held.status is written.status is Status.UPDATED
    assert deferred.read_text(encoding="utf-8") == before
    assert held.update is not None and held.update.apply(before) == direct.read_text(encoding="utf-8")
    assert written.update is None


def test_a_clients_table_without_fingerprints_is_read_and_each_row_checked_again(tmp_path: Path) -> None:
    doc = tmp_path / "test_bss.md"
    old_table = (
        "Every client the doc check read, and the layout its files fit.\n\n"
        "| Client | Result   |\n| ------ | -------- |\n| 3473   | Layout 1 |\n"
    )
    doc.write_text(_doc(COUNTED, ROW).replace("-->\n\n<!-- versions:end", f"-->\n\n{old_table}\n<!-- versions:end"), encoding="utf-8")

    assert read_clients(doc.read_text(encoding="utf-8")) == (ClientCheck(3473, 1, True),)
    assert _fingerprints(doc) == {3473: ""}
    assert check_doc_file(doc, ROWS_INDEX, _client(3473)).status is Status.UPDATED
    assert "| Client | Result   | Checked against |" in doc.read_text(encoding="utf-8")
    assert _fingerprints(doc)[3473] != ""


def test_updates_applied_in_one_go_match_them_applied_one_by_one(tmp_path: Path) -> None:
    doc = tmp_path / "test_bss.md"
    doc.write_text(_doc(COUNTED, ROW), encoding="utf-8")
    before = doc.read_text(encoding="utf-8")
    updates = []
    for number in (1784, 3473, 3483):
        outcome = check_doc_file(doc, ROWS_INDEX, _client(number), defer_write=True)
        assert outcome.update is not None
        updates.append(outcome.update)

    one_by_one = before
    for update in updates:
        one_by_one = update.apply(one_by_one)

    assert check_run.apply_updates(before, updates) == one_by_one
    assert check_run.apply_updates(before, []) == before


# Two kinds of part, picked by `kind`, then one f16 value per vertex both kinds count.
SUMMED = _table(
    "File Layout",
    ("+0x00", "u8", "kind"),
    ("+0x01", "u8", "part_count"),
    ("+0x02", "Part[part_count] if kind = 0", "parts"),
    ("parts+0x00", "Wide Part[part_count] if kind = 1", "wide_parts"),
    ("wide_parts+0x00", "f16[sum vertex_count]", "vertices"),
)
PART = _table("Part (2 bytes)", ("+0x00", "u16", "vertex_count"))
WIDE_PART = _table("Wide Part (4 bytes)", ("+0x00", "u16", "vertex_count"), ("+0x02", "u16", "unknown_02"))


@pytest.mark.parametrize(
    ("data", "vertices"),
    [
        (bytes([0, 2]) + struct.pack("<HH", 1, 2) + struct.pack("<3e", 0.5, 1.0, 1.5), 3),
        (bytes([1, 1]) + struct.pack("<HH", 2, 9) + struct.pack("<2e", 0.5, 1.0), 2),
    ],
)
def test_a_sum_count_adds_up_a_field_of_the_parts_read_before_it(data: bytes, vertices: int) -> None:
    fit = _fit(_doc(SUMMED, PART, WIDE_PART), {"test.bss": data})

    assert isinstance(fit, LayoutFit)
    assert fit.files[0].size == len(data)
    assert vertices * 2 == len(data) - 2 - fit.files[0].rows["Part" if data[0] == 0 else "Wide Part"].total


def test_a_sum_count_that_reads_past_the_file_does_not_fit() -> None:
    data = bytes([0, 1]) + struct.pack("<H", 4) + struct.pack("<3e", 0.5, 1.0, 1.5)

    misses = _fit(_doc(SUMMED, PART, WIDE_PART), {"test.bss": data})

    assert isinstance(misses, tuple)


def test_a_sum_count_needs_an_earlier_repeated_structure_with_the_field() -> None:
    layout = SUMMED.replace("f16[sum vertex_count]", "f16[sum index_count]")

    problems = [str(problem) for problem in check_doc(_doc(layout, PART, WIDE_PART))]

    assert any("`[sum index_count]` needs an earlier repeated structure with a field `index_count`" in p for p in problems)


def test_a_sum_count_over_no_parts_is_zero() -> None:
    fit = _fit(_doc(SUMMED, PART, WIDE_PART), {"test.bss": bytes([0, 0])})

    assert isinstance(fit, LayoutFit)


CONSTANT = _table("File Layout", ("+0x00", "u8 = 1", "is_set"), ("+0x01", "u8", "value"))


@pytest.mark.parametrize(("is_set", "fits"), [(1, True), (0, False)])
def test_a_constant_breaks_the_walk_on_another_value(is_set: int, fits: bool) -> None:
    fit = _fit(_doc(CONSTANT), {"test.bss": bytes([is_set, 7])})

    assert isinstance(fit, LayoutFit) == fits
    if not fits:
        assert isinstance(fit, tuple)
        assert fit[0].error.message == "holds 0, not 1"


TIED = _table(
    "File Layout", ("+0x00", "u32", "count"), ("+0x04", "u32", "copy"), ("+0x08", "Row[copy = count]", "rows")
)


@pytest.mark.parametrize(("copy", "fits"), [(2, True), (1, False)])
def test_a_tied_count_breaks_the_walk_where_its_two_fields_differ(copy: int, fits: bool) -> None:
    # One row of 8 bytes each way: only the copy that equals the count reads both rows.
    data = struct.pack("<II", 2, copy) + struct.pack("<II", 1, 0) * 2

    fit = _fit(_doc(TIED, ROW), {"test.bss": data})

    assert isinstance(fit, LayoutFit) == fits
    if not fits:
        assert isinstance(fit, tuple)
        assert fit[0].error.message == "`copy` holds 1, `count` holds 2"


def test_a_pattern_row_reads_the_sample_files_named_after_it() -> None:
    index = (
        "| File | Description | Docs | Open Questions | In-Game Checks |\n"
        "| --- | --- | --- | --- | --- |\n"
        "| `*.pam` (`a.pam`, `b.pam`) | Meshes | [mesh](file-formats/other/mesh_pam.md) | 0 | 0 |\n"
        "| `*.ai` | Scripts | [aiscript](file-formats/other/aiscript_ai.md) | 0 | 0 |\n"
        "| `quest.bss` (`#na#quest.bss`) | Quests | [quest](file-formats/bss/quest_bss.md) | 0 | 0 |\n"
    )
    rows = index_rows(index)

    assert doc_files("mesh_pam.md", (), rows) == ("a.pam", "b.pam")
    assert doc_files("aiscript_ai.md", (), rows) == ()
    assert doc_files("quest_bss.md", (), rows) == ("quest.bss",)


def test_a_listed_file_without_its_archive_leaves_the_client_unchecked(tmp_path: Path) -> None:
    doc = tmp_path / "test_bss.md"
    doc.write_text(_doc(COUNTED, ROW), encoding="utf-8")
    before = doc.read_text(encoding="utf-8")

    for listed in ("test.bss", "#na#test.bss"):
        outcome = check_doc_file(doc, ROWS_INDEX, Client(3482, lambda name: None, listed.__eq__))
        assert outcome.status is Status.SKIPPED
        assert "archives" in outcome.messages[0]
        assert doc.read_text(encoding="utf-8") == before

    check_doc_file(doc, ROWS_INDEX, Client(3482, lambda name: None, lambda name: False))
    assert read_clients(doc.read_text(encoding="utf-8")) == (ClientCheck(3482, None, False),)


def test_a_small_file_that_breaks_saves_the_walk_of_a_large_one() -> None:
    text = _doc(
        _table("File Layout", ("+0x00", "u32", "count")),
        _table("`large.bss`", ("+0x00", "u32", "count")),
    )
    misses = _fit(text, {"large.bss": bytes(100), "small.bss": bytes(6)})
    assert isinstance(misses, tuple)
    assert [miss.file for miss in misses] == ["small.bss"]
