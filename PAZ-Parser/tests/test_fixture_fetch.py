"""Two test processes that fetch the same fixture at once."""
from __future__ import annotations

import os
from pathlib import Path

import pytest

import _common.pa_text as pa_text
import tests.fixtures as fixtures
from _common.pa_text import set_show_pa_tags
from bdo_preview import handler_client, set_handler_client
from paz.table_rename import are_tables_renamed, set_tables_renamed
from tests.process_state import kept_process_state

_NAME = "table.bss"


@pytest.fixture
def fetched(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> list[str]:
    """The names fetched into `tmp_path`, each file holding `new`."""
    names: list[str] = []

    def fetch(name: str, output_dir: Path) -> None:
        names.append(name)
        (output_dir / name).write_bytes(b"new")

    monkeypatch.setattr(fixtures, "FIXTURES_DIR", tmp_path)
    monkeypatch.setattr(fixtures, "_fetch_fixture", fetch)
    return names


def _deny_replace(monkeypatch: pytest.MonkeyPatch, target: Path, content: bytes | None) -> None:
    """`os.replace` fails as on a file another process holds open, after that process wrote `content`."""
    def replace(source: Path, destination: Path) -> None:
        if content is not None:
            target.write_bytes(content)
        raise PermissionError(f"{destination} is in use")

    monkeypatch.setattr(os, "replace", replace)


def test_a_fixture_another_process_moved_in_first_is_kept(
    tmp_path: Path, fetched: list[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    _deny_replace(monkeypatch, tmp_path / _NAME, b"theirs")

    fixtures.fetch_fixtures([_NAME], keep_existing=True)

    assert (tmp_path / _NAME).read_bytes() == b"theirs"


def test_a_fixture_fetched_in_the_meantime_is_not_fetched_again(tmp_path: Path, fetched: list[str]) -> None:
    (tmp_path / _NAME).write_bytes(b"theirs")

    fixtures.fetch_fixtures([_NAME], keep_existing=True)

    assert fetched == []


def test_a_denied_move_without_a_file_in_place_fails(
    tmp_path: Path, fetched: list[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    _deny_replace(monkeypatch, tmp_path / _NAME, None)

    with pytest.raises(PermissionError):
        fixtures.fetch_fixtures([_NAME], keep_existing=True)


def test_a_refresh_replaces_the_old_file_and_fails_when_it_cannot(
    tmp_path: Path, fetched: list[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    (tmp_path / _NAME).write_bytes(b"old")
    fixtures.fetch_fixtures([_NAME])
    assert (tmp_path / _NAME).read_bytes() == b"new"

    _deny_replace(monkeypatch, tmp_path / _NAME, None)
    with pytest.raises(PermissionError):
        fixtures.fetch_fixtures([_NAME])


def _drop(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    def fetch(name: str, _output_dir: Path) -> None:
        raise fixtures.FixtureDroppedError(name)

    monkeypatch.setattr(fixtures, "FIXTURES_DIR", tmp_path)
    monkeypatch.setattr(fixtures, "_fetch_fixture", fetch)
    monkeypatch.setattr(fixtures, "installed_paz_folder", lambda: tmp_path)


def test_a_refresh_deletes_a_fixture_the_client_no_longer_ships(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    (tmp_path / "gearoffset.dbss").write_bytes(b"old client")
    _drop(monkeypatch, tmp_path)

    fixtures.fetch_fixtures(["gearoffset.dbss"])

    assert not (tmp_path / "gearoffset.dbss").exists()


def test_a_test_of_a_file_the_client_no_longer_ships_is_skipped(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _drop(monkeypatch, tmp_path)

    with pytest.raises(pytest.skip.Exception):
        fixtures.fetch_missing(["gearoffset.dbss"])


def test_opening_a_client_for_a_fixture_leaves_the_settings_of_the_test() -> None:
    with kept_process_state():
        set_show_pa_tags(True)
        set_tables_renamed(True)
        set_handler_client(3569)

    assert (pa_text._show_pa_tags, are_tables_renamed(), handler_client()) == (False, False, None)
