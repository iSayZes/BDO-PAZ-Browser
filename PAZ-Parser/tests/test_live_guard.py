"""Which clients count as live before a write: the login server, the age of the exe, the `.meta` version."""
from __future__ import annotations

import struct
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

from paz.service_ini import login_server, parse_service_ini
from paz.writer.live_guard import EXE_GRACE, exe_build_time, is_live_client

_NEWEST = 3569
# Asia's live client number when NA/EU was at 3569.
_ASIA = 1378
_OFFICIAL = "gameauth.eu.playblackdesert.com"


@pytest.fixture
def paz(tmp_path: Path) -> Path:
    return tmp_path / "Paz"


def _service_ini(paz: Path, server: str) -> None:
    text = f"[SERVICE]\nTYPE=NA\n\n[NA]\nAUTHENTIC_DOMAIN={server}\n"
    (paz.parent / "service.ini").write_text(text, encoding="utf-8")


def _exe(paz: Path, age: timedelta, name: str = "bin64/BlackDesert64.exe") -> Path:
    exe = paz.parent / name
    exe.parent.mkdir(exist_ok=True)
    built = int((datetime.now(UTC) - age).timestamp())
    exe.write_bytes(b"MZ".ljust(0x3C, b"\0") + struct.pack("<I", 0x40) + b"PE\0\0" + struct.pack("<HHI", 0x8664, 1, built))
    return exe


# A private server can have a public address, which settles nothing either.
@pytest.mark.parametrize("server", [_OFFICIAL, "8.8.8.8"])
def test_a_login_server_elsewhere_needs_a_recent_exe_or_the_newest_version(paz: Path, server: str) -> None:
    _service_ini(paz, server)
    assert not is_live_client(paz, _ASIA, _NEWEST)
    assert is_live_client(paz, _NEWEST, _NEWEST)

    _exe(paz, timedelta(days=900))
    assert not is_live_client(paz, _ASIA, _NEWEST)

    _exe(paz, timedelta(days=1))
    assert is_live_client(paz, _ASIA, _NEWEST)


@pytest.mark.parametrize("server", ["127.0.0.1", "127.0.0.1:8888", "localhost", "LOCALHOST", "192.168.0.20", "10.0.0.5"])
def test_a_local_login_server_is_never_live(paz: Path, server: str) -> None:
    _service_ini(paz, server)
    _exe(paz, timedelta(days=1))

    assert not is_live_client(paz, _NEWEST, _NEWEST)


@pytest.mark.parametrize(("age", "is_live"), [(EXE_GRACE - timedelta(days=1), True), (EXE_GRACE + timedelta(days=1), False)])
@pytest.mark.parametrize("name", ["bin64/BlackDesert64.exe", "bin/BlackDesert32.exe"])
def test_without_a_login_server_a_recent_exe_is_live(paz: Path, age: timedelta, is_live: bool, name: str) -> None:
    _exe(paz, age, name)

    assert is_live_client(paz, _ASIA, _NEWEST) is is_live


def test_an_exe_without_a_readable_date_is_live(paz: Path) -> None:
    exe = _exe(paz, timedelta(days=900))
    exe.write_bytes(b"MZ")

    assert exe_build_time(exe) is None
    assert is_live_client(paz, _ASIA, _NEWEST)


@pytest.mark.parametrize(("version", "newest", "is_live"), [(3568, 3569, False), (3569, 3569, True), (3570, 3569, True), (1, None, True)])
def test_a_bare_folder_goes_by_the_version(paz: Path, version: int, newest: int | None, is_live: bool) -> None:
    assert is_live_client(paz, version, newest) is is_live


def test_the_login_server_is_read_from_the_section_type_names() -> None:
    text = "[SERVICE]\nTYPE=GT\n[NA]\nAUTHENTIC_DOMAIN=wrong\n[GT]\n;AUTHENTIC_DOMAIN=commented\nAUTHENTIC_DOMAIN = Right.example\n"

    assert login_server(parse_service_ini(text)) == "right.example"
    assert login_server({}) is None
