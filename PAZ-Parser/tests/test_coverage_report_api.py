"""Create report in the Settings: the saved file, one run at a time, and a run that is cancelled."""
from __future__ import annotations

import json
import threading
from collections.abc import Iterator
from pathlib import Path

import pytest

import api.bdo_api_coverage as coverage
from api.bdo_api import Api

from tests.paz_client import build_client

_BINARY = "gamecommondata/binary/"


@pytest.fixture
def api(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[Api]:
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "local"))
    # `title.dbss` has a handler, and four bytes of it do not parse.
    paz = build_client(tmp_path / "Paz", 1784, {1: {_BINARY + "made_up.bss": b"PABR", _BINARY + "title.dbss": b"PABR"}})
    loaded = Api()
    monkeypatch.setattr(loaded, "_show_in_explorer", lambda path: {"ok": True})
    loaded.load_folder(paz, load_loc=False, load_indexes=False)
    yield loaded


@pytest.fixture
def pushed(api: Api, monkeypatch: pytest.MonkeyPatch) -> list[str]:
    calls: list[str] = []
    monkeypatch.setattr(api, "_push_js", calls.append)
    return calls


def _done(pushed: list[str]) -> dict:
    return json.loads(pushed[-1].removeprefix("app.onCoverageDone(").removesuffix(")"))


def test_the_report_names_the_versions_and_the_table_without_a_handler(api: Api, pushed: list[str]) -> None:
    api._run_coverage(threading.Event())

    done = _done(pushed)
    text = Path(done["path"]).read_text(encoding="utf-8")
    assert done["ok"] and Path(done["path"]).name == coverage.REPORT_FILE
    assert text.startswith("NOT OK (client 1784, files matching '*bss'): ")
    assert "Client:    1784\n" in text
    assert "made_up.bss" in text
    assert any(call.startswith("app.onCoverageProgress(0, ") for call in pushed)


def test_the_report_masks_the_home_folder(api: Api, pushed: list[str], monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(api, "_report_text", lambda report: str(Path.home() / "Paz" / "pad00001.paz"))

    api._run_coverage(threading.Event())

    assert Path(_done(pushed)["path"]).read_text(encoding="utf-8").startswith("%USERPROFILE%")


def test_a_cancelled_run_saves_nothing(api: Api, pushed: list[str]) -> None:
    stop = threading.Event()
    stop.set()

    api._run_coverage(stop)

    assert _done(pushed) == {"ok": False, "cancelled": True}
    assert not coverage.log_file().with_name(coverage.REPORT_FILE).exists()


def test_a_second_start_joins_the_running_report(api: Api, monkeypatch: pytest.MonkeyPatch) -> None:
    runs: list[threading.Event] = []
    monkeypatch.setattr(api, "_run_coverage", runs.append)

    assert api.start_coverage_report() == api.start_coverage_report() == {"ok": True}
    api.cancel_coverage_report()

    assert api._coverage_stop is not None and api._coverage_stop.is_set()
    assert len(runs) == 1


def test_without_a_folder_there_is_nothing_to_report() -> None:
    assert not Api().start_coverage_report()["ok"]
