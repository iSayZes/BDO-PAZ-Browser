"""Changed LOC texts: the file (`paz/writer/loc_file.py`), the write, and the Edit tab's API on a small client."""
from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import pytest

import table_edit.session as session_module
from _common.layout import texts as row_texts_module
from _common.layout.links import TARGETS, target_of
from _common.loc import init_loc, loc_stored
from api import bdo_api_writer
from api.bdo_api import Api
from api.bdo_api_edit_text import TEXT_GROUP
from app_dirs import data_dir
from paz.writer import ApplyReport, Changes, ModFolder, WriterError, apply_changes, edited_files, read_backup, recover_client, restore_all, swap
from paz.writer.loc_file import LocKey, edit_stream, pack_stream, read_stream
from tests.layout_tables import GEAR, gear_files, layouts_of
from tests.loc_data import LocRow, loc_bytes
from tests.paz_client import VERSION, build_client, client_files

LOC = "languagedata_en.loc"
LOC_NODE = f"__disk__/{LOC}"
GEAR_PATH = f"gamecommondata/binary/{GEAR}"
NAME: LocKey = (0, 10, 0, 0, 0)
DESCRIPTION: LocKey = (0, 10, 0, 0, 1)
MISSING: LocKey = (0, 10, 0, 0, 2)
QUEST: LocKey = (18, 2, 7, 0, 3)
# Out of key order, as in the game's files.
ROWS: list[LocRow] = [(*DESCRIPTION, "<b>\n\nA blade \U0001f5e1"), (*QUEST, "Find the sword"), (*NAME, "Sword")]


def _texts(path: Path) -> dict[LocKey, str]:
    init_loc(path.read_bytes())
    keys = [*(row[:5] for row in ROWS), MISSING]
    return {key: text for key in keys if (text := loc_stored(key)) is not None}


ORIGINAL = {row[:5]: row[5] for row in ROWS}


@pytest.fixture(autouse=True)
def no_loc_left() -> Iterator[None]:
    yield
    init_loc(None)


@pytest.fixture
def paz(tmp_path: Path) -> Path:
    paz = build_client(tmp_path / "Paz", archives={1: {f"gamecommondata/binary/{name}": data for name, data in gear_files().items()}})
    (tmp_path / "ads").mkdir()
    _loc(paz).write_bytes(loc_bytes(ROWS))
    return paz


def _loc(paz: Path) -> Path:
    return paz.parent / "ads" / LOC


def _apply(paz: Path, **changes) -> ApplyReport:
    return apply_changes(paz, Changes(**changes), newest_client=VERSION + 1)


# ── The file ─────────────────────────────────────────────────────────────────

def test_only_the_named_records_change() -> None:
    stream = read_stream(loc_bytes(ROWS))

    edited, before = edit_stream(stream, {NAME: "Longer sword \U0001f5e1", MISSING: "new"})

    rows = [ROWS[0], ROWS[1], (*NAME, "Longer sword \U0001f5e1"), (*MISSING, "new")]
    assert before == {NAME: "Sword", MISSING: None}
    assert edited == read_stream(loc_bytes(rows))
    assert read_stream(pack_stream(edited)) == edited


@pytest.mark.parametrize("raw", [b"", b"\x00\x00", b"\x04\x00\x00\x00not zlib", loc_bytes(ROWS)[:-3]])
def test_a_broken_file_is_refused(raw: bytes) -> None:
    with pytest.raises(WriterError):
        read_stream(raw)


# ── The write ────────────────────────────────────────────────────────────────

def test_texts_are_written_without_touching_the_archives(paz: Path) -> None:
    before = client_files(paz)

    report = _apply(paz, texts={LOC: {NAME: "Blade", MISSING: "Use it?"}})

    assert (report.written, report.loc_files, report.archives) == ((LOC,), (LOC,), ())
    assert _texts(_loc(paz)) == {**ORIGINAL, NAME: "Blade", MISSING: "Use it?"}
    assert {name: data for name, data in client_files(paz).items() if name in before} == before
    assert edited_files(paz) == {LOC: "changed"}


def test_later_edits_start_from_the_original_and_undoing_all_cleans_up(paz: Path) -> None:
    original = _loc(paz).read_bytes()
    _apply(paz, texts={LOC: {NAME: "Blade"}})
    _apply(paz, texts={LOC: {QUEST: "Lose the sword"}})
    assert _texts(_loc(paz)) == {**ORIGINAL, NAME: "Blade", QUEST: "Lose the sword"}

    _apply(paz, texts={LOC: {NAME: None}})
    assert _texts(_loc(paz)) == {**ORIGINAL, QUEST: "Lose the sword"}

    report = _apply(paz, texts={LOC: {QUEST: "Find the sword"}})
    assert report.restored == (LOC,)
    assert _loc(paz).read_bytes() == original
    assert not ModFolder(paz).root.exists()


def test_restore_all_keeps_a_backup_that_applies_again(paz: Path) -> None:
    original, before = _loc(paz).read_bytes(), client_files(paz)
    table = f"gamecommondata/binary/{GEAR}"
    _apply(paz, texts={LOC: {NAME: "Blade"}}, write={table: b"other rows"})
    edited = _loc(paz).read_bytes()

    report = restore_all(paz, newest_client=VERSION + 1)

    assert set(report.restored) == {table, LOC}
    assert (_loc(paz).read_bytes(), client_files(paz), edited_files(paz)) == (original, before, {})
    backup = next(ModFolder(paz).backups.iterdir()).name
    apply_changes(paz, read_backup(paz, backup), newest_client=VERSION + 1)
    assert _loc(paz).read_bytes() == edited
    assert edited_files(paz) == {table: "changed", LOC: "changed"}


def test_an_updated_loc_file_is_not_overwritten(paz: Path) -> None:
    _apply(paz, texts={LOC: {NAME: "Blade"}})
    updated = loc_bytes([*ROWS, (6, 1, 0, 0, 0, "New monster")])
    _loc(paz).write_bytes(updated)

    with pytest.raises(WriterError) as refused:
        _apply(paz, texts={LOC: {QUEST: "x"}})
    assert refused.value.key == "clientChanged"

    restore_all(paz, newest_client=VERSION + 1, keep_backup=False)
    assert _loc(paz).read_bytes() == updated
    assert not ModFolder(paz).root.exists()


@pytest.mark.parametrize("stop_at", range(8))
def test_a_write_cut_off_at_any_move_is_undone(paz: Path, monkeypatch: pytest.MonkeyPatch, stop_at: int) -> None:
    before = (client_files(paz), _loc(paz).read_bytes())
    move, calls = swap._move, 0

    class PowerCut(BaseException):
        pass

    def cut(source: Path, target: Path) -> None:
        nonlocal calls
        if calls == stop_at:
            raise PowerCut
        calls += 1
        move(source, target)

    monkeypatch.setattr(swap, "_move", cut)
    with pytest.raises(PowerCut):
        _apply(paz, texts={LOC: {NAME: "Blade"}}, write={f"gamecommondata/binary/{GEAR}": b"other rows"})
    monkeypatch.setattr(swap, "_move", move)

    assert recover_client(paz) is True
    assert _loc(paz).read_bytes() == before[1]
    assert {name: data for name, data in client_files(paz).items() if name in before[0]} == before[0]


def test_a_live_client_needs_a_yes_for_texts_too(paz: Path) -> None:
    with pytest.raises(WriterError) as refused:
        apply_changes(paz, Changes(texts={LOC: {NAME: "Blade"}}), newest_client=VERSION)
    assert refused.value.key == "liveClient"
    assert _texts(_loc(paz)) == ORIGINAL


# ── The API ──────────────────────────────────────────────────────────────────

class _Window:
    def evaluate_js(self, _code: str) -> None:
        pass


@pytest.fixture
def api(paz: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[Api]:
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "local"))
    monkeypatch.setattr(session_module, "layouts_of", layouts_of)
    monkeypatch.setattr(bdo_api_writer, "newest_client", lambda _folder: VERSION + 1)
    monkeypatch.setattr(row_texts_module, "target_of", lambda file: TARGETS["item"] if file == GEAR else target_of(file))
    api = Api()
    assert data_dir().is_relative_to(tmp_path)
    api.load_folder(paz, load_loc=True, load_indexes=False)
    monkeypatch.setattr(api, "_load_lookup_indexes", lambda _version: None)
    yield api
    api._folder_text_ready.wait()
    api._close_records_cache()


def _gear_row(api: Api) -> dict:
    row = next(row for row in api.get_edit_rows(GEAR_PATH, "rows")["rows"] if row["key"] == "10")
    return api.get_edit_row(GEAR_PATH, "rows", row["id"])


def _name_field(answer: dict) -> dict:
    group = answer["fields"][0]
    assert group["path"] == [TEXT_GROUP]
    return group["fields"][0]


def test_a_name_is_edited_on_the_row_of_its_table(api: Api, paz: Path) -> None:
    row = _gear_row(api)
    field = _name_field(row)
    assert (field["value"], field["changed"]) == ("Sword", False)

    answer = api.edit_row(GEAR_PATH, "rows", row["row"]["id"], "set", {"path": field["path"], "value": "Blade"})

    assert (answer["changes"], answer["files"], answer["is_unsaved"]) == (1, 1, True)
    assert (_name_field(answer)["value"], _name_field(answer)["original"]) == ("Blade", "Sword")
    change = api.get_edit_changes()["files"][0]
    assert (change["path"], change["rows"][0]["fields"]) == (LOC_NODE, [{"field": "text", "old": "Sword", "new": "Blade"}])

    applied = api.apply_edits()
    assert (applied["changed"], applied["archives"]) == (1, 0)
    field = _name_field(_gear_row(api))
    assert (field["value"], field["original"], field["changed"]) == ("Blade", "Sword", True)
    assert api.get_modified_files()["files"] == [{"path": LOC, "id": LOC_NODE, "status": "changed"}]

    api.edit_row(GEAR_PATH, "rows", row["row"]["id"], "restore_field", {"path": field["path"]})
    assert api.apply_edits()["restored"] == 1
    assert _texts(_loc(paz)) == ORIGINAL


def test_undoing_a_row_undoes_its_texts(api: Api) -> None:
    row = _gear_row(api)
    api.edit_row(GEAR_PATH, "rows", row["row"]["id"], "set", {"path": _name_field(row)["path"], "value": "Blade"})

    answer = api.edit_row(GEAR_PATH, "rows", row["row"]["id"], "undo_row")

    assert (answer["changes"], _name_field(answer)["value"]) == (0, "Sword")


def test_the_loc_file_has_a_tab_for_every_text(api: Api, paz: Path) -> None:
    assert api.load_entry(LOC_NODE)["can_edit"] is True
    sections = api.get_edit_state(LOC_NODE)["sections"]
    assert [(section["name"], section["count"]) for section in sections] == [("all", 3), ("0", 2), ("18", 1)]
    assert [row["id"] for row in api.get_edit_rows(LOC_NODE, "all", "SWORD")["rows"]] == ["0-10-0-0-0", "18-2-7-0-3"]
    assert api.get_edit_rows(LOC_NODE, "0", "10")["total"] == 2

    answer = api.edit_row(LOC_NODE, "18", "18-2-7-0-3", "set", {"path": ["text"], "value": "Lose it"})

    assert (answer["row"]["status"], answer["fields"][-1]["original"]) == ("changed", "Find the sword")
    assert api.get_edit_rows(LOC_NODE, "all", "", True)["total"] == 1
    assert api.apply_edits()["ok"] is True
    assert _texts(_loc(paz)) == {**ORIGINAL, QUEST: "Lose it"}
    assert api.restore_files([LOC])["restored"] == 1
    assert _texts(_loc(paz)) == ORIGINAL


def test_without_a_loc_file_the_rows_have_no_texts(api: Api) -> None:
    api._disk_companions = {}

    assert all(field["path"] != [TEXT_GROUP] for field in _gear_row(api)["fields"])
