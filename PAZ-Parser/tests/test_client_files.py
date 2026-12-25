"""docs/client-files.json: the runs it is written as and the names its tables go by."""
from __future__ import annotations

from pathlib import Path

from format_docs.client_files import ClientFiles, DocBytes, read_client_files, size_runs, table_keys, write_client_files


def test_the_file_reads_back_as_written_and_an_equal_one_is_not_written_again(tmp_path: Path) -> None:
    path = tmp_path / "client-files.json"
    files = ClientFiles(
        {30: frozenset({"new.bss", "buff.dbss"}), 20: frozenset({"buff.dbss"}), 10: frozenset({"buff.dbss", "old.bss"})},
        {"buff_dbss.md": {30: DocBytes(8, 4), 20: DocBytes(8, 4)}, "old_bss.md": {10: DocBytes(16, 0)}},
    )

    assert write_client_files(path, files)
    assert read_client_files(path) == files
    assert not write_client_files(path, files)
    assert '"old.bss": [0,2,1]' in path.read_text(encoding="utf-8")


def test_a_missing_file_is_empty(tmp_path: Path) -> None:
    assert read_client_files(tmp_path / "client-files.json").clients == ()


def test_none_takes_a_clients_bytes_out() -> None:
    files = ClientFiles().with_doc_bytes("a_bss.md", {20: DocBytes(1, 0), 10: DocBytes(1, 0)})

    assert files.with_doc_bytes("a_bss.md", {20: None}).docs == {"a_bss.md": {10: DocBytes(1, 0)}}


def test_runs_keep_the_clients_without_bytes_apart() -> None:
    sizes = {40: DocBytes(8, 4), 30: DocBytes(8, 4), 10: DocBytes(8, 4)}

    assert size_runs([40, 30, 20, 10], sizes) == [[2, 8, 4], [1], [1, 8, 4]]


def test_numbered_files_and_na_copies_go_by_the_name_of_their_format() -> None:
    names = ["553_364.bss", "554_364.bss", "11001_0_detail_dialog.bss", "#na#quest.bss", "Buff.dbss", "npc.xml"]

    assert table_keys(names) == {"x_y.bss", "x_y_detail_dialog.bss", "quest.bss", "buff.dbss"}
