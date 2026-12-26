"""`paz_config.json` while it is in use: other threads, and a file another program holds."""
from __future__ import annotations

import json
import logging
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest

import api.bdo_config as bdo_config
from api.bdo_config import load_config, save_config, save_table_sort
from table_sort import TableSort

SAVED = {"config_version": 1, "language": "de", "last_folder": "C:/Paz"}


@pytest.fixture
def config_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    path = tmp_path / "paz_config.json"
    path.write_text(json.dumps(SAVED), encoding="utf-8")
    monkeypatch.setattr(bdo_config, "config_file", lambda: path)
    monkeypatch.setattr(bdo_config, "_FILE_RETRY_DELAY_S", 0)
    return path


def _refuse_reads(monkeypatch: pytest.MonkeyPatch, times: int) -> None:
    """The next `times` reads of any file fail as they do on a file in use."""
    read_text = Path.read_text
    left = times

    def refused(self: Path, *args, **kwargs) -> str:
        nonlocal left
        if left > 0:
            left -= 1
            raise PermissionError(13, "Permission denied")
        return read_text(self, *args, **kwargs)

    monkeypatch.setattr(Path, "read_text", refused)


def test_threads_keep_each_others_changes(config_file: Path, caplog: pytest.LogCaptureFixture) -> None:
    def save_and_load(number: int) -> None:
        save_config({f"key_{number}": number})
        save_table_sort(f"file_{number}.bss", TableSort("id", "desc"))
        assert load_config()["language"] == "de"

    with caplog.at_level(logging.WARNING), ThreadPoolExecutor(8) as pool:
        list(pool.map(save_and_load, range(40)))

    cfg = json.loads(config_file.read_text(encoding="utf-8"))
    assert {f"key_{number}" for number in range(40)} <= cfg.keys()
    assert len(cfg["table_sort"]) == 40
    assert not caplog.records


def test_read_is_tried_again(config_file: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _refuse_reads(monkeypatch, bdo_config._FILE_TRIES - 1)

    assert load_config() == SAVED


def test_save_keeps_the_file_when_it_cannot_be_read(config_file: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _refuse_reads(monkeypatch, bdo_config._FILE_TRIES)

    save_config({"language": "fr"})

    assert json.loads(config_file.read_text(encoding="utf-8")) == SAVED


def test_replace_is_tried_again(config_file: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    replace = bdo_config.os.replace
    refusals = iter([True, True])

    def refused(source: Path, target: Path) -> None:
        if next(refusals, False):
            raise PermissionError(5, "Access is denied")
        replace(source, target)

    monkeypatch.setattr(bdo_config.os, "replace", refused)

    save_config({"language": "fr"})

    assert load_config()["language"] == "fr"
