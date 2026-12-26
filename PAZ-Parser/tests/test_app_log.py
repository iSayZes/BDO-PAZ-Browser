"""The log file for bug reports: what lands in `app.log`, and the path in the messages on screen."""
from __future__ import annotations

import logging
import threading
from collections.abc import Iterator
from pathlib import Path

import pytest

import app_log
from api.bdo_api import Api
from api.bdo_api_log import _MAX_PAGE_ERRORS
from app_dirs import log_file


@pytest.fixture
def log(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[Path]:
    """A running log in a fresh home folder; the logging setup is put back after."""
    home = tmp_path / "Some User"
    monkeypatch.setenv("LOCALAPPDATA", str(home / "AppData" / "Local"))
    monkeypatch.setattr(Path, "home", lambda: home)
    root = logging.getLogger()
    level, handlers = root.level, [(handler, handler.level) for handler in root.handlers]
    app_log.start_file_log()
    yield log_file()
    app_log.stop_file_log()
    root.setLevel(level)
    for handler, handler_level in handlers:
        handler.setLevel(handler_level)


def _fail(message: str) -> ValueError:
    try:
        raise ValueError(message)
    except ValueError as ex:
        return ex


def test_an_error_is_logged_with_its_traceback_and_names_the_file(log: Path) -> None:
    shown = app_log.logged_error("Could not read a.dbss", _fail("bad header"))
    assert "bad header" in shown and str(log) in shown
    text = log.read_text(encoding="utf-8")
    assert "Could not read a.dbss" in text and "in _fail" in text


def test_a_given_message_replaces_the_exception_text_on_screen_only(log: Path) -> None:
    shown = app_log.logged_error("import", _fail("line 1 column 16"), "Not a JSON file")
    assert shown.startswith("Not a JSON file") and "column" not in shown
    assert "line 1 column 16" in log.read_text(encoding="utf-8")


def test_without_a_log_file_the_message_has_no_path() -> None:
    assert app_log.logged_error("x", _fail("bad header")) == "bad header"


def test_the_home_folder_is_masked_in_every_spelling(log: Path) -> None:
    home = str(Path.home())
    for spelling in (home, home.lower(), home.replace("\\", "/"), repr(home)):
        logging.warning("opened %s", spelling)
    logging.warning("in %s", _fail(f"{home}\\Desktop\\a.json"), exc_info=_fail(f"{home}\\b.json"))
    text = log.read_text(encoding="utf-8")
    assert "some user" not in text.lower()
    assert "%USERPROFILE%\\Desktop\\a.json" in text


def test_a_folder_that_only_starts_like_the_home_folder_stays(log: Path) -> None:
    logging.warning("opened %s2", Path.home())
    assert "Some User2" in log.read_text(encoding="utf-8")


def test_an_exception_that_ends_a_thread_is_logged(log: Path) -> None:
    thread = threading.Thread(target=_raise)
    thread.start()
    thread.join()
    assert "thread went down" in log.read_text(encoding="utf-8")


def _raise() -> None:
    raise RuntimeError("thread went down")


def test_a_library_logs_from_warning_and_the_app_from_info(log: Path) -> None:
    library = logging.getLogger("some_library")
    library.info("library chatter")
    library.warning("library trouble")
    logging.info("app step")
    text = log.read_text(encoding="utf-8")
    assert "library chatter" not in text
    assert "library trouble" in text and "app step" in text


def test_page_errors_stop_after_the_limit(log: Path) -> None:
    api = Api()
    for number in range(_MAX_PAGE_ERRORS + 5):
        api.log_page_error(f"TypeError {number}")
    assert log.read_text(encoding="utf-8").count("Page error:") == _MAX_PAGE_ERRORS


def test_an_unwritable_log_does_not_stop_the_app(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    blocker = tmp_path / "file"
    blocker.write_text("")
    monkeypatch.setenv("LOCALAPPDATA", str(blocker))
    app_log.start_file_log()
    assert app_log.logged_error("x", _fail("bad header")) == "bad header"
