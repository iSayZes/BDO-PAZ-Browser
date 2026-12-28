"""The PAZ writer (`paz/writer/`) on a small client the tests build.

`test_the_installed_meta_writes_back_byte_for_byte` reads the installed client and skips without one.
"""
from __future__ import annotations

import os
from pathlib import Path

import pytest

from paz import native_backend
from paz.bdo_checksum import pa_checksum, pa_checksum_python
from paz.bdo_meta_reader import read_meta_entries
from paz.bdo_payload_reader import read_entry_payload
from paz.bdo_paz_extract import find_single_meta_file, parse_meta_file
from paz.writer import ApplyReport, Changes, ModFolder, WriterError, apply_changes, edited_files, recover_client, restore_all
from paz.writer import archive as archive_module
from paz.writer import meta_model, swap
from paz.writer.meta_model import parse_meta, serialize_meta
from paz.writer.splice import splice_archive, splice_python
from tests.fixtures import installed_paz_folder
from tests.paz_client import ARCHIVES, VERSION, build_client, client_files

BUFF = "gamecommondata/binary/buff.dbss"
TITLE = "gamecommondata/binary/title.bss"
ITEM = "gamecommondata/binary/item.dbss"
ICON = "ui_texture/icon.dds"
NEW = "gamecommondata/binary/new.bss"
# A live client newer than the test client, so writes need no confirmation.
NEWEST = VERSION + 1


@pytest.fixture
def paz(tmp_path: Path) -> Path:
    return build_client(tmp_path / "Paz")


def _apply(paz: Path, dry_run: bool = False, **changes) -> ApplyReport:
    return apply_changes(paz, Changes(**changes), newest_client=NEWEST, dry_run=dry_run)


def _contents(paz: Path) -> dict[str, bytes]:
    """Every file of the client, read through the archive headers, which must agree with the `.meta`."""
    meta = paz / "pad00000.meta"
    entries = parse_meta_file(meta)
    from_headers = sorted(entry._replace(archive_name=entry.archive_name.lower()) for entry in entries)
    assert from_headers == sorted(read_meta_entries(meta))
    return {entry.internal_path: read_entry_payload(paz / entry.archive_name.upper(), entry) for entry in entries}


ORIGINAL = {path: data for files in ARCHIVES.values() for path, data in files.items()}


# ── Models ───────────────────────────────────────────────────────────────────

def test_the_meta_model_writes_back_byte_for_byte(paz: Path) -> None:
    data = (paz / "pad00000.meta").read_bytes()

    assert serialize_meta(parse_meta(data, paz)) == data


def test_the_installed_meta_writes_back_byte_for_byte() -> None:
    installed = installed_paz_folder()
    if installed is None:
        pytest.skip("no client installed")
    path = find_single_meta_file(installed)
    data = path.read_bytes()

    assert serialize_meta(parse_meta(data, path)) == data


@pytest.mark.parametrize("size", [1, 11, 12, 13, 24, 25, 1000])
def test_both_checksums_agree(size: int) -> None:
    data = bytes(index * 7 % 251 for index in range(size))

    assert pa_checksum(data) == pa_checksum_python(data)


def test_both_splices_write_the_same_archive(tmp_path: Path) -> None:
    if native_backend.SPLICE_ARCHIVE is None:
        pytest.skip("_bdo_native is not installed")
    source = tmp_path / "source"
    source.write_bytes(bytes(range(256)))
    parts = [(10, 20), b"new bytes", (200, 56)]

    native = splice_archive(source, tmp_path / "native", b"head", parts)
    python = splice_python(source, tmp_path / "python", b"head", parts)

    assert native == python
    assert (tmp_path / "native").read_bytes() == (tmp_path / "python").read_bytes()


# ── Writes ───────────────────────────────────────────────────────────────────

@pytest.mark.parametrize("is_native", [True, False])
def test_replaced_files_read_back_and_the_others_stay(paz: Path, monkeypatch: pytest.MonkeyPatch, is_native: bool) -> None:
    if not is_native:
        monkeypatch.setattr(native_backend, "SPLICE_ARCHIVE", None)
        monkeypatch.setattr(native_backend, "PA_CHECKSUM", None)
    untouched = (paz / "PAD00003.PAZ").read_bytes()

    report = _apply(paz, write={BUFF: b"longer buff rows" * 40, TITLE: b"x"})

    assert report.written == (BUFF, TITLE)
    assert report.archives == ("PAD00001.PAZ",)
    assert _contents(paz) == {**ORIGINAL, BUFF: b"longer buff rows" * 40, TITLE: b"x"}
    assert (paz / "PAD00003.PAZ").read_bytes() == untouched


def test_a_file_can_become_empty(paz: Path) -> None:
    _apply(paz, write={TITLE: b"", BUFF: b""})

    assert _contents(paz) == {**ORIGINAL, TITLE: b"", BUFF: b""}


def test_an_added_file_goes_into_a_new_archive_and_leaves_with_it(paz: Path) -> None:
    before = client_files(paz)

    report = _apply(paz, write={NEW: b"new rows", "new_folder/a.xml": b"<a/>"})

    assert report.added == (NEW, "new_folder/a.xml")
    assert report.archives == ("PAD00004.PAZ",)
    assert _contents(paz) == {**ORIGINAL, NEW: b"new rows", "new_folder/a.xml": b"<a/>"}
    _apply(paz, delete=frozenset({NEW, "new_folder/a.xml"}))
    assert client_files(paz) == before


def test_an_added_file_whose_hash_another_file_has_is_a_file_of_its_own(paz: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    taken = pa_checksum(BUFF.encode())

    def colliding(path: bytes) -> int:
        return taken if path == NEW.encode() else pa_checksum(path)

    for module in (archive_module, meta_model):
        monkeypatch.setattr(module, "path_hash", colliding)

    _apply(paz, write={NEW: b"new rows"})
    _apply(paz, write={BUFF: b"changed"})

    assert _contents(paz) == {**ORIGINAL, NEW: b"new rows", BUFF: b"changed"}


def test_a_deleted_file_leaves_the_meta_and_its_archive(paz: Path) -> None:
    _apply(paz, delete=frozenset({ITEM, ICON}))

    assert _contents(paz) == {path: data for path, data in ORIGINAL.items() if path not in (ITEM, ICON)}
    assert edited_files(paz) == {ITEM: "deleted", ICON: "deleted"}


def test_writing_the_same_edits_again_changes_nothing(paz: Path) -> None:
    edits = {BUFF: b"changed", NEW: b"new rows"}
    _apply(paz, write=edits)
    before = client_files(paz)

    assert _apply(paz, write=edits).is_empty
    assert client_files(paz) == before


def test_edits_in_two_writes_give_the_client_one_write_gives(paz: Path, tmp_path: Path) -> None:
    other = build_client(tmp_path / "Other")
    _apply(paz, write={BUFF: b"first", ITEM: b"item"})
    _apply(paz, write={BUFF: b"second", TITLE: b"title", NEW: b"new"})
    _apply(other, write={BUFF: b"second", ITEM: b"item", TITLE: b"title", NEW: b"new"})

    assert client_files(paz) == client_files(other)


def test_a_path_in_another_letter_case_is_the_same_file(paz: Path) -> None:
    _apply(paz, write={BUFF.upper(): b"changed"})

    assert _contents(paz) == {**ORIGINAL, BUFF: b"changed"}


def test_a_dry_run_leaves_the_client_and_the_folder_alone(paz: Path) -> None:
    before = client_files(paz)

    report = _apply(paz, dry_run=True, write={BUFF: b"changed"}, delete=frozenset({ITEM}))

    assert (report.written, report.deleted, report.is_dry_run) == ((BUFF,), (ITEM,), True)
    assert client_files(paz) == before
    assert not ModFolder(paz).root.exists()


# ── Restore ──────────────────────────────────────────────────────────────────

def test_restoring_the_last_edit_of_an_archive_puts_the_original_back(paz: Path) -> None:
    original = (paz / "PAD00001.PAZ").read_bytes()
    _apply(paz, write={BUFF: b"changed", ITEM: b"item"})

    report = _apply(paz, restore=frozenset({BUFF}))

    assert report.restored == (BUFF,)
    assert (paz / "PAD00001.PAZ").read_bytes() == original
    assert _contents(paz) == {**ORIGINAL, ITEM: b"item"}


def test_restoring_one_of_two_edits_keeps_the_other(paz: Path) -> None:
    _apply(paz, write={BUFF: b"changed", TITLE: b"title"})
    _apply(paz, restore=frozenset({BUFF}))

    assert _contents(paz) == {**ORIGINAL, TITLE: b"title"}
    assert edited_files(paz) == {TITLE: "changed"}


def test_writing_the_original_content_counts_as_a_restore(paz: Path) -> None:
    before = client_files(paz)
    _apply(paz, write={BUFF: b"changed"}, delete=frozenset({ITEM}))

    _apply(paz, write={BUFF: ORIGINAL[BUFF], ITEM: ORIGINAL[ITEM]})

    assert client_files(paz) == before
    assert not ModFolder(paz).root.exists()


@pytest.mark.parametrize("keep_backup", [True, False])
def test_restore_all_puts_the_client_back(paz: Path, keep_backup: bool) -> None:
    before = client_files(paz)
    _apply(paz, write={BUFF: b"changed", NEW: b"new"}, delete=frozenset({ICON}))

    report = restore_all(paz, newest_client=NEWEST, keep_backup=keep_backup)

    assert client_files(paz) == before
    assert set(report.restored) == {BUFF, NEW, ICON}
    assert edited_files(paz) == {}
    backups = list(ModFolder(paz).backups.glob("*/files/gamecommondata/binary/*"))
    assert sorted(path.name for path in backups) == (["buff.dbss", "new.bss"] if keep_backup else [])


# ── Refused and broken writes ────────────────────────────────────────────────

@pytest.mark.parametrize("newest", [VERSION, None])
def test_a_live_client_is_only_written_when_asked(paz: Path, newest: int | None) -> None:
    before = client_files(paz)
    changes = Changes(write={BUFF: b"changed"})

    with pytest.raises(WriterError) as refused:
        apply_changes(paz, changes, newest_client=newest)

    assert refused.value.key == "liveClient"
    assert client_files(paz) == before
    apply_changes(paz, changes, newest_client=newest, allow_live=True)
    assert _contents(paz)[BUFF] == b"changed"


def test_an_updated_client_is_not_written_and_its_old_originals_are_dropped(paz: Path, tmp_path: Path) -> None:
    _apply(paz, write={BUFF: b"changed"})
    updated = client_files(build_client(tmp_path / "Updated", VERSION + 1))
    for name, data in updated.items():
        (paz / name).write_bytes(data)

    with pytest.raises(WriterError) as refused:
        _apply(paz, write={BUFF: b"again"})

    assert refused.value.key == "clientChanged"
    restore_all(paz, newest_client=NEWEST + 1)
    assert client_files(paz) == updated
    assert not ModFolder(paz).original.exists()
    assert [path.read_bytes() for path in ModFolder(paz).backups.rglob("buff.dbss")] == [b"changed"]


def _failing_rename(monkeypatch: pytest.MonkeyPatch, fail_at: int, error: type[BaseException]) -> None:
    calls = 0
    rename = os.rename

    def failing(source: Path, target: Path) -> None:
        nonlocal calls
        calls += 1
        if calls == fail_at:
            raise error("the file is in use")
        rename(source, target)

    monkeypatch.setattr(swap.os, "rename", failing)


@pytest.mark.parametrize("fail_at", range(1, 13))
def test_a_file_in_use_undoes_the_whole_write(paz: Path, monkeypatch: pytest.MonkeyPatch, fail_at: int) -> None:
    _apply(paz, write={BUFF: b"first"})
    before, edits = client_files(paz), edited_files(paz)
    with monkeypatch.context() as patch:
        _failing_rename(patch, fail_at, OSError)
        with pytest.raises(WriterError):
            _apply(paz, write={BUFF: b"second", ITEM: b"item", NEW: b"new"})

    assert client_files(paz) == before
    assert edited_files(paz) == edits
    _apply(paz, write={ITEM: b"item"})
    assert _contents(paz) == {**ORIGINAL, BUFF: b"first", ITEM: b"item"}


@pytest.mark.parametrize("fail_at", range(1, 13))
def test_the_next_start_undoes_a_write_a_crash_cut_off(paz: Path, monkeypatch: pytest.MonkeyPatch, fail_at: int) -> None:
    _apply(paz, write={BUFF: b"first"})
    before, edits = client_files(paz), edited_files(paz)
    with monkeypatch.context() as patch:
        _failing_rename(patch, fail_at, KeyboardInterrupt)
        with pytest.raises(KeyboardInterrupt):
            _apply(paz, write={BUFF: b"second", ITEM: b"item", NEW: b"new"})

    assert recover_client(paz)
    assert client_files(paz) == before
    assert edited_files(paz) == edits
    assert not recover_client(paz)


def test_a_second_writer_waits_its_turn(paz: Path) -> None:
    with ModFolder(paz).locked(), pytest.raises(WriterError) as refused:
        _apply(paz, write={BUFF: b"changed"})

    assert refused.value.key == "busy"


@pytest.mark.parametrize("path", ["no_folder.bss", "folder/"])
def test_a_path_an_archive_cannot_hold_is_refused(paz: Path, path: str) -> None:
    with pytest.raises(WriterError):
        _apply(paz, write={path: b"data"})
