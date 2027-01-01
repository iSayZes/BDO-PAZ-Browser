"""`--coverage`: the tables without a handler, the empty lookup indexes, and how the report shows them."""
from __future__ import annotations

import argparse
import csv
import io
from collections.abc import Iterator
from pathlib import Path
from types import SimpleNamespace

import pytest

import cli.coverage as coverage
from _common.lookup_builders import IndexSpec
from _common.lookup_index import IndexKind, clear_indexes, init_index
from bdo_models import PazEntry
from cli.coverage_indexes import EmptyCause, EmptyIndex, SourceTables, empty_cause, empty_indexes
from cli.coverage_report import (
    MAX_UNHANDLED_ROWS,
    CoverageReport,
    FileResult,
    coverage_document,
    csv_rows,
    summary_line,
    text_sections,
)
from cli.coverage_targets import UnhandledTable, unhandled_tables
from record_export import records_to_csv

_FOLDER = "gamecommondata/binary/"
_PASSED = FileResult("a.bss", "a.bss", True, 3, None, 0.01)
_FAILED = FileResult("b.dbss", ".dbss", False, None, "ValueError: x", 0.02)
_RENAMED = UnhandledTable("made_up.bss", "made_up.dbss")
_UNKNOWN = UnhandledTable("brand_new.bss", None)
_BROKEN = EmptyIndex("item_icon", EmptyCause.RENAMED_TABLE, ("made_up.dbss",))
_HARMLESS = EmptyIndex("menu_icon", EmptyCause.MISSING_TABLE, ("made_up_menu.bss",))


def _entry(path: str) -> PazEntry:
    return PazEntry(
        archive_name="pad00001.paz",
        internal_path=path,
        offset=0,
        compressed_size=1,
        uncompressed_size=1,
        compression_type=0,
        encryption_type=0,
    )


def _report(
    *results: FileResult, unhandled: tuple[UnhandledTable, ...] = (), indexes: tuple[EmptyIndex, ...] = ()
) -> CoverageReport:
    return CoverageReport(1784, "NA", list(results), list(unhandled), list(indexes))


@pytest.fixture(autouse=True)
def _no_indexes() -> Iterator[None]:
    clear_indexes()
    yield
    clear_indexes()


# ── Tables without a handler ─────────────────────────────────────────────────

def _unhandled(paths: list[str], handled: set[str]) -> list[UnhandledTable]:
    return unhandled_tables([_entry(path) for path in paths], handled.__contains__)


def test_only_tables_without_a_handler_are_listed() -> None:
    paths = [_FOLDER + "known.bss", _FOLDER + "new.bss", "texture/new.dds", "model/new.pac"]

    assert _unhandled(paths, {"known.bss"}) == [UnhandledTable(_FOLDER + "new.bss", None)]


@pytest.mark.parametrize(("shipped", "handled"), [("moved.bss", "moved.dbss"), ("moved.dbss", "moved.bss")])
def test_a_handler_under_the_other_extension_is_named(shipped: str, handled: str) -> None:
    assert _unhandled([_FOLDER + shipped], {handled}) == [UnhandledTable(_FOLDER + shipped, handled)]


def test_an_na_copy_names_the_plain_handler() -> None:
    assert _unhandled([_FOLDER + "#na#moved.bss"], {"moved.dbss"})[0].handler_exists_for == "moved.dbss"


# ── Empty indexes ────────────────────────────────────────────────────────────

_SPEC = IndexSpec(
    IndexKind.ITEM_ICON, (_FOLDER + "made_up.dbss", _FOLDER + "made_upoffset.dbss"), dict, (_FOLDER + "made_up_old.bss",)
)


def _cause(shipped: list[str], *, is_built: bool = False, failed: tuple[str, ...] = ()) -> tuple[EmptyCause, list[str]]:
    paths = {_FOLDER + name for name in shipped}
    tables = SourceTables(paths.__contains__, frozenset(_FOLDER + name for name in failed))
    cause, causing = empty_cause(_SPEC, is_built, tables)
    return cause, [path.removeprefix(_FOLDER) for path in causing]


def test_a_source_under_the_other_extension_is_a_rename() -> None:
    assert _cause(["made_up.bss", "made_upoffset.bss"]) == (
        EmptyCause.RENAMED_TABLE, ["made_up.dbss", "made_upoffset.dbss"]
    )


def test_a_table_without_its_offset_table_is_a_fault() -> None:
    assert _cause(["made_up.dbss"]) == (EmptyCause.MISSING_OFFSET_TABLE, ["made_upoffset.dbss"])


def test_a_client_without_the_tables_is_no_fault() -> None:
    cause, tables = _cause([])

    assert cause is EmptyCause.MISSING_TABLE
    assert tables == ["made_up.dbss", "made_upoffset.dbss", "made_up_old.bss"]


def test_an_index_that_did_not_build_from_present_tables_is_unreadable() -> None:
    assert _cause(["made_up_old.bss"]) == (EmptyCause.UNREADABLE_TABLE, ["made_up_old.bss"])


@pytest.mark.parametrize("failed", ["made_up.dbss", "made_up.bss"])
def test_a_built_index_over_a_failed_table_is_unreadable(failed: str) -> None:
    shipped = ["made_up.dbss", "made_upoffset.dbss"]

    assert _cause(shipped, is_built=True) == (EmptyCause.NO_ENTRIES, shipped)
    assert _cause(shipped, is_built=True, failed=(failed,)) == (EmptyCause.UNREADABLE_TABLE, ["made_up.dbss"])


def test_only_indexes_without_entries_are_listed_faults_first() -> None:
    specs = [
        IndexSpec(IndexKind.MENU_ICON, ("absent.bss",), dict),
        IndexSpec(IndexKind.BUFF_ICON, ("present.bss",), dict),
        IndexSpec(IndexKind.ITEM_ICON, ("moved.dbss",), dict),
    ]
    init_index(IndexKind.BUFF_ICON, {1: "icon.dds"})

    found = empty_indexes(SourceTables({"present.bss", "moved.bss"}.__contains__), specs=specs)

    assert [(index.kind, index.is_fault) for index in found] == [("item_icon", True), ("menu_icon", False)]


def test_a_pattern_keeps_the_indexes_of_its_tables_under_either_extension() -> None:
    specs = [IndexSpec(IndexKind.ITEM_ICON, ("moved.dbss",), dict), IndexSpec(IndexKind.MENU_ICON, ("menu.bss",), dict)]

    found = empty_indexes(SourceTables(lambda path: False), "moved.bss", specs)

    assert [index.kind for index in found] == ["item_icon"]


# ── Report ───────────────────────────────────────────────────────────────────

def test_json_keeps_its_counts_and_lists_the_gaps_apart() -> None:
    document = coverage_document(
        _report(_PASSED, _FAILED, unhandled=(_RENAMED, _UNKNOWN), indexes=(_BROKEN, _HARMLESS))
    )

    assert (document["client_version"], document["region"]) == (1784, "NA")
    assert (document["files"], document["passed"], document["failed"]) == (2, 1, 1)
    assert [row["file"] for row in document["results"]] == ["a.bss", "b.dbss"]
    assert document["results"][1]["error"] == "ValueError: x"
    assert (document["no_handler"], document["renamed"], document["broken_indexes"]) == (2, 1, 1)
    assert document["unhandled"][0] == {"file": "made_up.bss", "handler_exists_for": "made_up.dbss"}
    assert document["empty_indexes"][0] == {
        "kind": "item_icon", "is_fault": True, "cause": "renamed_table", "tables": ["made_up.dbss"]
    }


def test_csv_tells_the_outcomes_apart_by_status() -> None:
    text = records_to_csv(csv_rows(_report(_PASSED, _FAILED, unhandled=(_RENAMED,))))
    rows = list(csv.DictReader(io.StringIO(text)))

    assert [(row["file"], row["status"]) for row in rows] == [
        ("a.bss", "passed"), ("b.dbss", "failed"), ("made_up.bss", "no_handler")
    ]
    assert rows[2]["handler_exists_for"] == "made_up.dbss"


@pytest.mark.parametrize(
    ("report", "part"),
    [
        (_report(_PASSED, _FAILED), "1 failed to parse"),
        (_report(_PASSED, unhandled=(_RENAMED, _UNKNOWN)), "2 without a handler (1 look renamed)"),
        (_report(_PASSED, indexes=(_BROKEN,)), "1 lookup indexes not built"),
    ],
)
def test_the_last_line_says_not_ok_for_every_kind_of_problem(report: CoverageReport, part: str) -> None:
    line = summary_line(report)

    assert line.startswith("NOT OK (client 1784): 1 of ")
    assert part in line


def test_a_harmless_empty_index_keeps_the_last_line_ok() -> None:
    line = summary_line(_report(_PASSED, indexes=(_HARMLESS,)), "a*")

    assert line == (
        "OK (client 1784, files matching 'a*'): 1 of 1 files parse, 1 lookup indexes empty without an error."
    )


def test_text_has_a_section_per_finding_and_none_for_a_clean_run() -> None:
    sections = text_sections(_report(_PASSED, _FAILED, unhandled=(_UNKNOWN, _RENAMED), indexes=(_BROKEN, _HARMLESS)))

    assert [section.splitlines()[0] for section in sections] == [
        "Failed to parse: 1",
        "Without a handler, open as raw hex: 2",
        "Lookup indexes not built: 1",
        "Empty lookup indexes, no error found: 1",
    ]
    assert sections[1].index("made_up.bss") < sections[1].index("brand_new.bss")
    assert text_sections(_report(_PASSED)) == []


def test_text_says_how_many_unhandled_tables_it_leaves_out() -> None:
    tables = tuple(UnhandledTable(f"{number}.bss", None) for number in range(MAX_UNHANDLED_ROWS + 3))

    assert "and 3 more" in text_sections(_report(unhandled=tables))[0]


# ── Command ──────────────────────────────────────────────────────────────────

def test_a_pattern_that_only_matches_an_unhandled_table_still_reports_it(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    table = _entry(_FOLDER + "made_up.bss")
    api = SimpleNamespace(entries=[table, _entry(_FOLDER + "other.bss")], meta_version=1784, has_table_file=lambda path: False)
    monkeypatch.setattr(coverage, "open_session", lambda folder, load_loc: api)
    monkeypatch.setattr(coverage, "coverage_targets", lambda entries: [])
    monkeypatch.setattr(
        coverage, "unhandled_tables", lambda entries: unhandled_tables(entries, {"made_up.dbss"}.__contains__)
    )

    args = argparse.Namespace(coverage="made_up*", paz_folder=str(tmp_path), json=False, csv=False)

    assert coverage.run_coverage(args) == 0
    captured = capsys.readouterr()
    assert "made_up.dbss" in captured.out
    assert "other.bss" not in captured.out
    assert captured.err.splitlines()[-1] == (
        "NOT OK (client 1784, files matching 'made_up*'): 0 of 1 files parse, 1 without a handler (1 look renamed)."
    )
