"""Unpack, repack and restore: `paz/writer/unpack.py` and the commands in `cli/mods.py`."""
from __future__ import annotations

from pathlib import Path

import pytest

import bdo_app
from cli import mods
from paz.bdo_paz_extract import parse_meta_file
from paz.bdo_payload_reader import read_entry_payload
from paz.writer import WriterError
from paz.writer.unpack import MANIFEST_FOLDER, note_repacked, plan_repack, unpack_files
from tests.paz_client import ARCHIVES, VERSION, build_client, client_files

BONES = "character/bonecontrol.xml"
BUFF = "gamecommondata/binary/buff.dbss"


@pytest.fixture
def paz(tmp_path: Path) -> Path:
    return build_client(tmp_path / "Paz")


@pytest.fixture
def folder(paz: Path, tmp_path: Path) -> Path:
    target = tmp_path / "work"
    counts = unpack_files(paz, VERSION, parse_meta_file(paz / "pad00000.meta"), target)
    assert (counts.unpacked, counts.failed) == (sum(map(len, ARCHIVES.values())), 0)
    return target


def _content(paz: Path, path: str) -> bytes | None:
    entry = next((entry for entry in parse_meta_file(paz / "pad00000.meta") if entry.internal_path == path), None)
    return read_entry_payload(paz / entry.archive_name.upper(), entry) if entry is not None else None


def test_an_untouched_folder_changes_nothing(paz: Path, folder: Path) -> None:
    plan = plan_repack(folder, VERSION, lambda path: _content(paz, path))

    assert (plan.changed, plan.added, plan.missing, plan.ignored) == ({}, {}, (), ())


def test_the_plan_tells_changed_added_missing_and_ignored_files_apart(paz: Path, folder: Path) -> None:
    (folder / BONES).write_bytes(b"<new/>")
    (folder / "character" / "extra.xml").write_bytes(b"<extra/>")
    (folder / "notes.txt").write_bytes(b"mine")
    (folder / BUFF).unlink()

    plan = plan_repack(folder, VERSION, lambda path: _content(paz, path))

    assert (list(plan.changed), list(plan.added), plan.missing, plan.ignored) == (
        [BONES], ["character/extra.xml"], (BUFF,), ("notes.txt",)
    )
    assert plan.changes(delete_missing=False).delete == frozenset()
    assert plan.changes(delete_missing=True).delete == {BUFF}


def test_unpacking_again_keeps_an_edited_file(paz: Path, folder: Path) -> None:
    (folder / BONES).write_bytes(b"<new/>")

    counts = unpack_files(paz, VERSION, parse_meta_file(paz / "pad00000.meta"), folder)

    assert counts.unpacked == 0
    assert (folder / BONES).read_bytes() == b"<new/>"


def test_a_file_that_changed_in_the_client_too_is_a_conflict(folder: Path) -> None:
    (folder / BONES).write_bytes(b"<new/>")

    assert plan_repack(folder, VERSION, lambda _path: b"<other/>").conflicts == (BONES,)


def test_a_noted_repack_leaves_nothing_for_the_next_one(paz: Path, folder: Path) -> None:
    (folder / BONES).write_bytes(b"<new/>")
    note_repacked(folder, plan_repack(folder, VERSION, lambda path: _content(paz, path)), delete_missing=False)

    assert plan_repack(folder, VERSION, lambda path: _content(paz, path)).changed == {}


def test_a_folder_of_another_client_or_none_is_refused(folder: Path, tmp_path: Path) -> None:
    with pytest.raises(WriterError):
        plan_repack(folder, VERSION + 1, lambda _path: None)
    with pytest.raises(WriterError):
        plan_repack(tmp_path, VERSION, lambda _path: None)


# ── Commands ─────────────────────────────────────────────────────────────────

@pytest.fixture
def run(paz: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "local"))
    monkeypatch.setattr(mods, "newest_client", lambda _folder: VERSION + 1)

    def call(*args: str) -> int:
        parsed = bdo_app.parse_args([*args, "--paz-folder", str(paz)])
        command = next(getattr(mods, name) for name in ("run_unpack", "run_repack", "run_restore") if getattr(parsed, name[4:]))
        return command(parsed)

    return call


def test_unpack_repack_and_restore_from_the_command_line(run, paz: Path, tmp_path: Path) -> None:
    before = client_files(paz)
    work = tmp_path / "cli"

    assert run("--unpack", "*.xml", "--dir", str(work)) == 0
    (work / BONES).write_bytes(b"<new/>")
    assert run("--repack", str(work), "--dry-run") == 0
    assert client_files(paz) == before
    assert run("--repack", str(work)) == 0
    assert (_content(paz, BONES) or b"").rstrip(b"\x00") == b"<new/>"
    assert run("--restore", "bonecontrol.xml") == 0
    assert client_files(paz) == before


def test_repack_refuses_a_live_client(run, paz: Path, folder: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(mods, "newest_client", lambda _folder: VERSION)
    (folder / BONES).write_bytes(b"<new/>")
    before = client_files(paz)

    assert run("--repack", str(folder)) == 1
    assert client_files(paz) == before
    assert run("--repack", str(folder), "--allow-live") == 0


def test_unpacked_folders_keep_their_manifest_apart(folder: Path) -> None:
    assert (folder / MANIFEST_FOLDER).is_dir()
