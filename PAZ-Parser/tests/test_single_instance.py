"""One app window: who gets the mutex, and what a second start does."""
from __future__ import annotations

import subprocess
import sys
import uuid
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

import pytest

import single_instance
from single_instance import claim_single_instance

if sys.platform != "win32":
    pytest.skip("the mutex is Windows only", allow_module_level=True)

# Another process that takes the mutex, says so, and holds it until its input closes.
_HOLDER = """
import sys
sys.path.insert(0, sys.argv[1])
import single_instance
print(single_instance._take_mutex(sys.argv[2], 0), flush=True)
sys.stdin.read()
"""


@pytest.fixture(autouse=True)
def mutex_name(monkeypatch: pytest.MonkeyPatch) -> str:
    """A name of its own, so an open app doesn't matter, and short waits."""
    name = f"Local\\BDO-PAZ-Browser-test-{uuid.uuid4()}"
    monkeypatch.setattr(single_instance, "MUTEX_NAME", name)
    monkeypatch.setattr(single_instance, "_WAIT_S", 0.2)
    monkeypatch.setattr(single_instance, "_POLL_MS", 20)
    return name


@contextmanager
def _other_app(name: str) -> Iterator[subprocess.Popen[str]]:
    folder = str(Path(single_instance.__file__).parent)
    with subprocess.Popen(
        [sys.executable, "-c", _HOLDER, folder, name], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True,
    ) as process:
        assert process.stdout is not None and process.stdout.readline().strip() == "True"
        try:
            yield process
        finally:
            process.kill()


def _set_window(monkeypatch: pytest.MonkeyPatch, is_open: bool) -> list[bool]:
    """Pretend the app window is open or not; returns the list of looks for it."""
    looks: list[bool] = []

    def show() -> bool:
        looks.append(is_open)
        return is_open

    monkeypatch.setattr(single_instance, "_show_open_window", show)
    return looks


def test_the_first_app_opens(monkeypatch: pytest.MonkeyPatch) -> None:
    looks = _set_window(monkeypatch, is_open=True)

    assert claim_single_instance()
    assert looks == []


def test_a_second_app_shows_the_open_window(mutex_name: str, monkeypatch: pytest.MonkeyPatch) -> None:
    looks = _set_window(monkeypatch, is_open=True)

    with _other_app(mutex_name):
        assert not claim_single_instance()

    assert looks == [True]


def test_an_app_without_a_window_does_not_block(mutex_name: str, monkeypatch: pytest.MonkeyPatch) -> None:
    _set_window(monkeypatch, is_open=False)

    with _other_app(mutex_name):
        assert claim_single_instance()


def test_a_killed_app_does_not_block(mutex_name: str, monkeypatch: pytest.MonkeyPatch) -> None:
    looks = _set_window(monkeypatch, is_open=True)

    with _other_app(mutex_name) as process:
        process.kill()
        process.wait()
        assert claim_single_instance()

    assert looks == []


def test_a_restart_waits_for_the_old_app(mutex_name: str, monkeypatch: pytest.MonkeyPatch) -> None:
    looks = _set_window(monkeypatch, is_open=True)
    take_mutex = single_instance._take_mutex
    tries: list[bool] = []

    with _other_app(mutex_name) as process:

        def take(name: str, wait_ms: int) -> bool:
            if len(tries) == 3:
                process.kill()
                process.wait()
            tries.append(take_mutex(name, wait_ms))
            return tries[-1]

        monkeypatch.setattr(single_instance, "_take_mutex", take)
        assert claim_single_instance(is_restart=True)

    assert tries == [False, False, False, True]
    assert looks == []
