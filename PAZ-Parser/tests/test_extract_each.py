"""`extract_each`: every entry extracted once, in order, with failures reported per file."""
from __future__ import annotations

from pathlib import Path

import pytest

from bdo_models import PazEntry
from paz import bdo_paz_extract
from paz.bdo_paz_extract import extract_each

ARCHIVE = "pad00001.paz"
FILE_COUNT = 300


@pytest.fixture
def paz_root(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A folder whose files read back as their archive offset."""

    def read(archive_path: Path, entry: PazEntry) -> bytes:
        return entry.offset.to_bytes(entry.uncompressed_size, "little")

    monkeypatch.setattr(bdo_paz_extract, "read_entry_payload", read)
    root = tmp_path / "Paz"
    root.mkdir()
    (root / ARCHIVE).touch()
    return root


def _entry(path: str, offset: int, archive: str = ARCHIVE) -> PazEntry:
    return PazEntry(archive, path, offset, 4, 4, 0, 0)


def test_every_file_is_written_and_reported_in_order(paz_root: Path, tmp_path: Path) -> None:
    entries = [_entry(f"folder{index % 7}/{index}.bin", index) for index in range(FILE_COUNT)]

    outcomes = list(extract_each(paz_root, tmp_path / "out", entries, overwrite=False))

    assert [outcome.entry for outcome in outcomes] == entries
    assert {outcome.result for outcome in outcomes} == {"extracted"}
    for entry in entries:
        assert (tmp_path / "out" / entry.internal_path).read_bytes() == entry.offset.to_bytes(4, "little")


def test_a_failed_file_does_not_stop_the_others(paz_root: Path, tmp_path: Path) -> None:
    entries = [_entry("a.bin", 1), _entry("b.bin", 2, "pad00002.paz"), _entry("c.bin", 3)]

    outcomes = list(extract_each(paz_root, tmp_path / "out", entries, overwrite=False))

    assert [outcome.result for outcome in outcomes] == ["extracted", None, "extracted"]
    assert isinstance(outcomes[1].error, FileNotFoundError)


@pytest.mark.parametrize(("overwrite", "kept", "results"), [
    (False, 0, ["extracted"] + ["skipped"] * 19),
    (True, 19, ["extracted"] * 20),
])
def test_files_of_one_name_keep_their_order_when_flat(
    paz_root: Path, tmp_path: Path, overwrite: bool, kept: int, results: list[str]
) -> None:
    entries = [_entry(f"folder{index}/{'Same' if index % 2 else 'same'}.bin", index) for index in range(20)]

    outcomes = list(extract_each(paz_root, tmp_path / "out", entries, overwrite=overwrite, flat=True))

    assert [outcome.result for outcome in outcomes] == results
    assert (tmp_path / "out" / "same.bin").read_bytes() == kept.to_bytes(4, "little")


def test_a_large_file_is_written_too(paz_root: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(bdo_paz_extract, "_LARGE_FILE_BYTES", 1)
    entries = [_entry(f"{index}.bin", index) for index in range(20)]

    outcomes = list(extract_each(paz_root, tmp_path / "out", entries, overwrite=False))

    assert {outcome.result for outcome in outcomes} == {"extracted"}
