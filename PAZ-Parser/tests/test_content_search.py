"""Content search over every file: results, and files that cannot be read."""
from __future__ import annotations

import logging
import threading
from pathlib import Path

import pytest

from api import bdo_api_search
from api.bdo_api import Api
from bdo_models import PazEntry

_CONTENT = {"a.bss": b"one needle", "b.bss": b"nothing", "c.bss": None}


def _run(monkeypatch: pytest.MonkeyPatch, names: list[str]) -> list[dict]:
    """The status lines of a search for `needle` in `names`; a file without content cannot be read."""

    def read(archive_path: Path, entry: PazEntry) -> bytes:
        content = _CONTENT[entry.internal_path]
        if content is None:
            raise ValueError("broken payload")
        return content

    monkeypatch.setattr(bdo_api_search, "read_entry_payload", read)
    api = Api()
    statuses: list[dict] = []
    monkeypatch.setattr(api, "_push_status", lambda status, *_: statuses.append(status))
    monkeypatch.setattr(api, "_push_js", lambda _script: None)
    entries = [PazEntry("test.paz", name, 0, 1, 1, 0, 0) for name in names]
    api._run_global_search([b"needle"], entries, Path("paz"), threading.Event())
    return statuses


def test_a_file_that_cannot_be_read_is_counted_and_logged(
    monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    with caplog.at_level(logging.WARNING):
        statuses = _run(monkeypatch, ["a.bss", "b.bss", "c.bss"])

    assert statuses[-1] == {
        "key": "status.searchDoneUnread", "args": {"matches": 1, "total": 3, "unread": 1}
    }
    assert "c.bss" in caplog.text


def test_a_search_that_read_every_file_says_nothing_of_it(monkeypatch: pytest.MonkeyPatch) -> None:
    statuses = _run(monkeypatch, ["a.bss", "b.bss"])

    assert statuses[-1] == {"key": "status.searchDone", "args": {"matches": 1, "total": 2}}
