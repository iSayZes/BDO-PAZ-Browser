"""check_docs.py picking test client folders for --versions, and its worker processes."""
from __future__ import annotations

import struct
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))

import check_docs  # noqa: E402
from check_docs import CheckError, PazSource, client_folders  # noqa: E402
from format_docs.check_run import Client, Status  # noqa: E402

_TABLE = "| Offset | Type | Field | Notes |\n| --- | --- | --- | --- |\n"
DOC = (
    "# `test.bss` Format\n\n## Purpose\n\nRows.\n\n## Versions\n\n"
    "<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->\n\n"
    "<!-- versions:end -->\n\n## Layout 1\n\n"
    f"### File Layout\n\n{_TABLE}| `+0x00` | u32 | count | note |\n| `+0x04` | Row[count] | rows | note |\n\n"
    f"### Row (8 bytes)\n\n{_TABLE}| `+0x00` | u32 | key | note |\n| `+0x04` | u32 | unknown_04 | note |\n"
)
ROW_FILE = struct.pack("<I", 1) + struct.pack("<II", 1, 0)


@pytest.fixture
def test_clients(tmp_path: Path) -> Path:
    for region, name in (("NAEU", "3251"), ("NAEU", "794"), ("KR", "1230")):
        (tmp_path / region / name / "Paz").mkdir(parents=True)
    (tmp_path / "NAEU" / "2107").mkdir()
    return tmp_path


def paz(root: Path, region: str, client: int) -> tuple[int, Path]:
    return client, root / region / str(client) / "Paz"


def test_all_takes_every_numbered_folder_with_a_paz_folder_of_every_region_newest_first(test_clients: Path) -> None:
    found = client_folders(test_clients, None)

    assert found == [paz(test_clients, "NAEU", 3251), paz(test_clients, "KR", 1230), paz(test_clients, "NAEU", 794)]


def test_a_list_takes_those_folders_newest_first_and_a_missing_one_is_an_error(test_clients: Path) -> None:
    assert client_folders(test_clients, [1230]) == [paz(test_clients, "KR", 1230)]
    assert client_folders(test_clients, [794, 3251]) == [paz(test_clients, "NAEU", 3251), paz(test_clients, "NAEU", 794)]
    with pytest.raises(CheckError, match="2107"):
        client_folders(test_clients, [3251, 2107])


def test_all_from_a_number_starts_at_that_client_and_goes_on_to_older_ones(test_clients: Path) -> None:
    assert client_folders(test_clients, None, 3000) == [paz(test_clients, "KR", 1230), paz(test_clients, "NAEU", 794)]
    assert client_folders(test_clients, None, 1230)[0] == paz(test_clients, "KR", 1230)
    with pytest.raises(CheckError):
        client_folders(test_clients, None, 500)


def test_all_to_a_number_stops_at_that_client_and_with_from_takes_the_range(test_clients: Path) -> None:
    assert client_folders(test_clients, None, last=1000) == [paz(test_clients, "NAEU", 3251), paz(test_clients, "KR", 1230)]
    assert client_folders(test_clients, None, 3000, 1230) == [paz(test_clients, "KR", 1230)]
    with pytest.raises(CheckError):
        client_folders(test_clients, None, 3000, 2000)


def test_all_starts_with_the_live_client_unless_the_run_resumes_at_an_older_one(
    test_clients: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    live = PazSource("live", 3483)
    monkeypatch.setattr(check_docs, "TEST_CLIENTS", test_clients)
    monkeypatch.setattr(check_docs, "_meta_client", lambda folder: int(folder.parent.name))
    monkeypatch.setattr(
        check_docs,
        "_live_client",
        lambda numbers, first, last: iter([live] if check_docs._in_range(live.number, first, last) else []),
    )

    def numbers(*flags: str) -> list[int]:
        sources = check_docs._each_client(check_docs._arguments(["--files", "all", "--versions", "all", *flags]), 1)
        return [source.number for source in sources if source is not None]

    assert numbers() == [3483, 3251, 1230, 794]
    assert numbers("--from", "1230") == [1230, 794]
    assert numbers("--to", "1230") == [3483, 3251, 1230]


def test_a_versions_list_runs_newest_first_with_live_in_its_place(test_clients: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(check_docs, "TEST_CLIENTS", test_clients)
    monkeypatch.setattr(check_docs, "_meta_client", lambda folder: int(folder.parent.name))
    monkeypatch.setattr(check_docs, "_source", lambda folder, number, docs_only: PazSource("live", 3000))

    def numbers(*versions: str) -> list[int]:
        args = check_docs._arguments(["--files", "all", "--versions", *versions])
        return [source.number for source in check_docs._each_client(args, 1) if source is not None]

    assert numbers("794,live,3251") == [3251, 3000, 794]
    assert numbers("794", "3251") == [3251, 794]
    with pytest.raises(CheckError, match="2107"):
        numbers("3251,2107")


def test_a_versions_list_stops_before_the_first_check_on_a_folder_with_another_client(
    test_clients: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(check_docs, "TEST_CLIENTS", test_clients)
    monkeypatch.setattr(check_docs, "_meta_client", lambda folder: 3251)

    with pytest.raises(CheckError, match="794: its .meta says client 3251"):
        next(check_docs._each_client(check_docs._arguments(["--files", "all", "--versions", "3251,794"]), 1))


def test_files_and_versions_take_commas_or_spaces() -> None:
    for files in (["a_bss.md,b_bss.md"], ["a_bss.md", "b_bss.md"], ["a_bss.md,", "b_bss.md"]):
        args = check_docs._arguments(["--files", *files, "--versions", "live"])
        assert (args.files, args.versions) == (["a_bss.md", "b_bss.md"], ["live"])


@pytest.mark.parametrize(
    ("argv", "message"),
    [
        (["--all"], "--all is now --files all"),
        (["--files", "all", "--version", "all"], "--version is now --versions"),
        (["--files", "all", "--version=2107"], "--version is now --versions"),
        (["buffsimply_bss.md"], "--files buffsimply_bss.md"),
        ([], "pass --files or --staged"),
        (["--files", "all,buffsimply_bss.md"], "not both"),
        (["--files", "all", "--versions", "latest"], "not latest"),
        (["--files", "all", "--versions", "3251", "--from", "3000"], "--from needs --versions all"),
    ],
)
def test_an_old_or_wrong_command_names_what_to_type(argv: list[str], message: str, capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit):
        check_docs._arguments(argv)
    assert message in capsys.readouterr().err


def test_one_number_in_two_regions_or_a_client_outside_a_region_is_an_error(test_clients: Path, tmp_path: Path) -> None:
    (test_clients / "KR" / "3251" / "Paz").mkdir(parents=True)
    with pytest.raises(CheckError, match="3251 is in"):
        client_folders(test_clients, None)

    loose = tmp_path / "loose"
    (loose / "1784" / "Paz").mkdir(parents=True)
    with pytest.raises(CheckError, match="not a region"):
        client_folders(loose, [1784])


def test_jobs_takes_at_least_one_worker() -> None:
    with pytest.raises(SystemExit):
        check_docs._arguments(["--files", "all", "--jobs", "0"])
    assert check_docs._arguments(["--files", "all", "--jobs", "1"]).jobs == 1


@pytest.mark.parametrize(("versions", "doc_count", "workers"), [
    (["all"], 1, 16),
    (["3561", "3537"], 1, 2),
    (["3561"], 1, 1),
    (["3561", "3537"], 100, 16),
])
def test_workers_are_shared_out_over_docs_and_clients(versions: list[str], doc_count: int, workers: int) -> None:
    args = check_docs._arguments(["--files", "a.md", "--versions", *versions, "--jobs", "16"])

    assert check_docs._worker_count(args, doc_count) == workers


def test_a_run_over_one_doc_queues_enough_clients_for_every_worker() -> None:
    assert check_docs._clients_in_flight(16, 1) >= 16
    assert check_docs._clients_in_flight(16, 200) == check_docs.CLIENTS_IN_FLIGHT


def test_the_paz_index_is_read_from_the_folder_without_opening_the_archives(tmp_path: Path) -> None:
    # The folder has no archives: opening them would fail, so a read that works never tried.
    (tmp_path / "pad00000.meta").write_bytes(b"meta")
    read_file = check_docs._open_client(PazSource(str(tmp_path), 3483)).read_file
    empty = tmp_path / "empty"
    empty.mkdir()

    assert read_file("pad00000.meta") == b"meta"
    assert check_docs._open_client(PazSource(str(empty), 3483)).read_file("pad00000.meta") is None


def test_a_worker_keeps_the_clients_in_flight_open_and_lets_the_oldest_go(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    opened: list[PazSource] = []

    def open_client(source: PazSource, quiet: bool = False) -> Client:
        opened.append(source)
        return Client(source.number, lambda name: None)

    monkeypatch.setattr(check_docs, "_open_client", open_client)
    monkeypatch.setattr(check_docs, "_worker_clients", check_docs.OrderedDict())
    monkeypatch.setattr(check_docs, "CLIENTS_IN_FLIGHT", 3)
    doc = tmp_path / "x_bss.md"
    doc.write_text("# x.bss\n", encoding="utf-8")
    a, b, c, d = (PazSource(f"{number}/Paz", number) for number in (1230, 1784, 2107, 3251))

    outcomes = [check_docs._check_in_worker(doc, source, False) for source in (a, b, a, c, a, d, a, b)]

    assert opened == [a, b, c, d, b]  # d lets b go (a was used since), so b opens again
    assert {outcome.status for outcome in outcomes} == {Status.NOT_CONVERTED}


def test_pending_docs_merge_each_clients_change_and_write_them_on_flush(tmp_path: Path) -> None:
    from format_docs.check_run import check_and_measure
    from format_docs.client_files import ClientFiles, DocBytes, read_client_files
    from format_docs.versions import ClientCheck, read_clients

    doc = tmp_path / "test_bss.md"
    doc.write_text(DOC, encoding="utf-8")
    before = doc.read_text(encoding="utf-8")
    rows = {"test_bss.md": [("test.bss", "Rows")]}
    client_files = tmp_path / "client-files.json"
    pending = check_docs.PendingDocs(ClientFiles(), client_files, flush_seconds=3600)

    for number in (1784, 3473):
        client = Client(number, lambda name: ROW_FILE if name == "test.bss" else None)
        pending.add([check_and_measure(doc, rows, client)], number)
        pending.flush_if_due()

    assert doc.read_text(encoding="utf-8") == before
    pending.flush()
    assert read_clients(doc.read_text(encoding="utf-8")) == (ClientCheck(3473, 1, True), ClientCheck(1784, 1, True))
    measured = read_client_files(client_files)
    assert [measured.doc_bytes("test_bss.md", number) for number in (3473, 1784)] == [DocBytes(8, 4), DocBytes(8, 4)]


def test_a_read_only_run_writes_neither_the_doc_nor_the_client_files(tmp_path: Path) -> None:
    from format_docs.check_run import check_and_measure
    from format_docs.client_files import ClientFiles

    doc = tmp_path / "test_bss.md"
    doc.write_text(DOC, encoding="utf-8")
    before = doc.read_bytes()
    client_files = tmp_path / "client-files.json"
    pending = check_docs.PendingDocs(ClientFiles(), client_files, flush_seconds=0, is_read_only=True)

    client = Client(1784, lambda name: ROW_FILE if name == "test.bss" else None)
    pending.add([check_and_measure(doc, {"test_bss.md": [("test.bss", "Rows")]}, client)], 1784)
    pending.flush_if_due()
    pending.flush()

    assert doc.read_bytes() == before
    assert not client_files.exists() and not pending.has_new_client_files


def test_a_client_checked_before_is_walked_again_only_while_its_bytes_are_missing(tmp_path: Path) -> None:
    from format_docs.check_run import check_and_measure, check_doc_file
    from format_docs.client_files import DocBytes

    doc = tmp_path / "test_bss.md"
    doc.write_text(DOC, encoding="utf-8")
    rows = {"test_bss.md": [("test.bss", "Rows")]}
    read: list[str] = []

    def read_file(name: str) -> bytes | None:
        read.append(name)
        return ROW_FILE if name == "test.bss" else None

    client = Client(1784, read_file)
    check_doc_file(doc, rows, client)
    read.clear()

    kept = check_and_measure(doc, rows, client, is_measured=True)
    assert (kept.status, kept.measured, read) == (Status.CHECKED_BEFORE, None, [])
    missing = check_and_measure(doc, rows, client)
    assert (missing.status, missing.measured, read) == (Status.CHECKED_BEFORE, DocBytes(8, 4), ["test.bss"])


def test_a_file_that_fits_no_layout_counts_as_unknown_with_its_full_size(tmp_path: Path) -> None:
    from format_docs.check_run import check_and_measure, check_doc_file
    from format_docs.client_files import DocBytes

    doc = tmp_path / "test_bss.md"
    doc.write_text(DOC, encoding="utf-8")
    rows = {"test_bss.md": [("test.bss", "Rows")]}
    too_long = ROW_FILE + b"\1\2\3"
    client = Client(1784, lambda name: too_long if name == "test.bss" else None)

    # Bytes on file from a layout that read the client before are replaced.
    first = check_and_measure(doc, rows, client, is_measured=True)
    assert (first.status, first.measured) == (Status.NO_FIT, DocBytes(0, len(too_long)))

    check_doc_file(doc, rows, client)
    later = check_and_measure(doc, rows, client)
    assert (later.status, later.measured) == (Status.CHECKED_BEFORE, DocBytes(0, len(too_long)))
    assert check_and_measure(doc, rows, client, is_measured=True).measured is None


def test_a_client_without_the_file_has_no_bytes(tmp_path: Path) -> None:
    from format_docs.check_run import check_and_measure

    doc = tmp_path / "test_bss.md"
    doc.write_text(DOC, encoding="utf-8")

    outcome = check_and_measure(doc, {"test_bss.md": [("test.bss", "Rows")]}, Client(1784, lambda name: None))

    assert outcome.update is not None and not outcome.update.check.has_file
    assert outcome.measured is None
