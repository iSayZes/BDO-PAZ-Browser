from __future__ import annotations

import json
from pathlib import Path

import pytest

import file_retry
from app_dirs import KNOWLEDGE_PROGRESS_FILE, copy_user_files
from knowledge_progress import KnowledgeProgress, imported_card_ids, imported_grades
from tests.files_in_use import refuse_reads


@pytest.fixture
def path(tmp_path: Path) -> Path:
    return tmp_path / KNOWLEDGE_PROGRESS_FILE


def _progress(path: Path) -> KnowledgeProgress:
    return KnowledgeProgress(lambda: path)


def test_learned_cards_come_back_in_the_next_run(path: Path) -> None:
    progress = _progress(path)

    assert progress.mark([30, 31, 32], True)
    assert progress.mark([31], False)

    assert _progress(path).learned() == {30, 32}


def test_a_grade_marks_its_card_learned_and_comes_back(path: Path) -> None:
    progress = _progress(path)

    assert progress.set_grade(30, "A+")
    assert progress.set_grade(31, "S")
    assert progress.set_grade(31, None)

    again = _progress(path)
    assert again.learned() == {30, 31}
    assert again.grades() == {30: "A+"}


def test_a_card_marked_not_learned_keeps_its_grade_for_later(path: Path) -> None:
    progress = _progress(path)
    progress.set_grade(30, "S")

    progress.mark([30], False)

    assert _progress(path).learned() == frozenset()
    assert _progress(path).grades() == {30: "S"}


def test_an_import_keeps_the_higher_grade(path: Path) -> None:
    progress = _progress(path)
    progress.set_grade(30, "A+")
    progress.set_grade(31, "C")

    assert progress.add([40], {30: "A", 31: "S", 32: "B"})

    assert progress.learned() == {30, 31, 32, 40}
    assert progress.grades() == {30: "A+", 31: "S", 32: "B"}


@pytest.mark.parametrize(
    ("data", "expected"),
    [
        ({"checked": [30], "grades": [[30, "S"], [31, "D"], ["32", "A"], [33], 5]}, {30: "S"}),
        ({"learned": [30], "grades": {"30": "A+", "x": "S", "0": "S", "31": ["S"]}}, {30: "A+"}),
        ({"learned": [30]}, {}),
        ([30], {}),
    ],
    ids=["old-tracker-export", "own-file", "no-grades", "bare-list"],
)
def test_only_card_ids_with_a_known_grade_are_read(data: object, expected: dict[int, str]) -> None:
    assert imported_grades(data) == expected


def test_a_change_that_changes_nothing_does_not_write(path: Path) -> None:
    assert _progress(path).mark([30], False)

    assert not path.exists()


def test_bad_ids_in_the_file_are_dropped(path: Path) -> None:
    path.write_text(json.dumps({"version": 1, "learned": [30, "31", True, -1, None]}), encoding="utf-8")

    assert _progress(path).learned() == {30}


@pytest.mark.parametrize("text", ["{not json", "[1, 2]", '{"learned": 5}'])
def test_an_unusable_file_is_set_aside(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")

    progress = _progress(path)
    progress.mark([30], True)

    assert path.with_name(f"{path.name}.bad").read_text(encoding="utf-8") == text
    assert _progress(path).learned() == {30}


def test_a_file_that_cannot_be_opened_is_not_overwritten(path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _progress(path).mark([30], True)
    refuse_reads(monkeypatch, file_retry.FILE_TRIES)

    assert not _progress(path).mark([31], True)

    assert _progress(path).learned() == {30}


def test_a_new_data_folder_gets_a_copy(path: Path, tmp_path: Path) -> None:
    _progress(path).mark([30], True)

    copy_user_files(tmp_path, tmp_path / "new")

    assert _progress(tmp_path / "new" / path.name).learned() == {30}


@pytest.mark.parametrize(
    ("data", "expected"),
    [
        ({"checked": [30, 31], "hidden": [5], "grades": [], "titlesChecked": [7]}, {30, 31}),
        ({"version": 1, "learned": [30]}, {30}),
        ([30, 31], {30, 31}),
        ({"hidden": [5]}, None),
        ("30", None),
    ],
    ids=["old-tracker-export", "own-file", "bare-list", "no-list", "not-a-list"],
)
def test_import_reads_the_known_shapes(data: object, expected: set[int] | None) -> None:
    assert imported_card_ids(data) == expected
