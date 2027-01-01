"""Drafts of the Edit tab (`table_edit/`), and the API calls around them on a small client the tests build."""
from __future__ import annotations

import time
from collections.abc import Iterator
from pathlib import Path

import pytest

import table_edit.session as session_module
from _common.layout import enums, links
from _common.layout.table_file import open_table
from _common.layout.values import ValueProblem
from api import bdo_api_writer
from api.bdo_api import Api
from api.bdo_config import is_live_folder_accepted, load_config
from app_dirs import data_dir
from table_edit.draft import TableDraft
from table_edit.row_form import FormOptions, row_diff, row_form
from table_edit.row_list import row_page
from table_edit.usage import find_usage
from tests.layout_tables import (
    GEAR, GEAR_OFFSET, GEARS, SIGN, STORIES, STORY, TEXTS, gear_files, layouts_of, reader, sign_file, story_file,
)
from tests.paz_client import VERSION, build_client, client_files

ROWS = "rows"
FOLDER = "gamecommondata/binary/"
GEAR_PATH = FOLDER + GEAR
STORY_PATH = FOLDER + STORY
STORY_LINKS = {"quest_chain_id+quest_id": "quest", "next_quest": "quest"}


def _draft(files: dict[str, bytes], original: dict[str, bytes] | None = None, name: str = GEAR) -> TableDraft:
    layouts = layouts_of(name)
    assert layouts is not None
    table = open_table(name, layouts, None, reader(files))
    return TableDraft(table, open_table(name, layouts, None, reader(original)) if original is not None else None)


def _value(draft: TableDraft, row: str, name: str) -> dict:
    fields = row_form(draft, ROWS, row, FormOptions(show_unknown=True))
    return next(field for group in fields for field in (group, *group.get("fields", ())) if field["name"] == name)


# ── Drafts ───────────────────────────────────────────────────────────────────

def test_setting_a_value_back_leaves_nothing_to_write() -> None:
    draft = _draft(gear_files())

    draft.set_value(ROWS, "0", ("body", "name"), "Dagger")
    assert (draft.change_count, draft.status(ROWS, "0")) == (1, "changed")
    draft.restore_field(ROWS, "0", ("body", "name"))

    assert (draft.change_count, draft.write()) == (0, {})


def test_a_new_key_reaches_every_field_that_holds_it() -> None:
    draft = _draft(gear_files())

    row = draft.duplicate_row(ROWS, "0")
    written = draft.write()

    assert draft.row_key(ROWS, row) == (11,)
    assert written == gear_files([GEARS[0], (11, *GEARS[0][1:]), *GEARS[1:]])


def test_an_item_added_to_an_empty_list_copies_one_of_another_row() -> None:
    draft = _draft(gear_files())

    draft.add_item(ROWS, "1", ("body", "parts"))

    assert _value(draft, "1", "parts")["total"] == 1


def test_a_key_another_row_has_is_refused() -> None:
    draft = _draft(gear_files())

    with pytest.raises(ValueProblem) as problem:
        draft.set_value(ROWS, "0", ("gear_key",), "20")

    assert problem.value.key == "keyTaken"


def test_a_shared_text_gets_an_entry_of_its_own() -> None:
    draft = _draft({SIGN: sign_file()}, name=SIGN)

    draft.set_text(ROWS, "0", ("title_index",), "Tavern")

    assert draft.write() == {SIGN: sign_file(((1, 2), (2, 1), (3, 0), (4, 1)), [*TEXTS, "Tavern"])}


def test_rows_of_an_edited_file_compare_with_the_original() -> None:
    edited = gear_files([(10, "Dagger", 1.5, GEARS[0][3]), GEARS[1], (35, "Axe", 1.0, ()), GEARS[3]])
    draft = _draft(edited, gear_files())

    status = {row: draft.status(ROWS, row) for row in draft.row_ids(ROWS)}
    assert status == {"0": "changed", "1": "", "-2": "removed", "2": "added", "3": ""}
    assert _value(draft, "0", "name")["original"] == "Sword"

    draft.restore_row(ROWS, "0")
    draft.restore_row(ROWS, "-2")
    draft.restore_row(ROWS, "2")
    assert draft.write() == gear_files()


def test_unknown_fields_show_and_open_only_when_asked() -> None:
    draft = _draft(gear_files())

    def names(options: FormOptions) -> dict[str, bool]:
        body = next(field for field in row_form(draft, ROWS, "0", options) if field["name"] == "body")
        return {field["name"]: field.get("readonly", False) for field in body["fields"]}

    assert "unknown_tail" not in names(FormOptions())
    assert names(FormOptions(show_unknown=True))["unknown_tail"] is True
    assert names(FormOptions(show_unknown=True, can_edit_unknown=True))["unknown_tail"] is False


def test_the_row_list_finds_keys_and_texts() -> None:
    draft = _draft(gear_files())

    assert [row["key"] for row in row_page(draft, ROWS, "20", False, 0, 10).rows] == ["20"]
    assert [row["name"] for row in row_page(draft, ROWS, "sWoRd", False, 0, 10).rows] == ["Sword"]
    draft.set_value(ROWS, "3", ("body", "weight"), "7")
    assert [row["key"] for row in row_page(draft, ROWS, "", True, 0, 10).rows] == ["40"]


def test_the_review_lists_old_and_new_values() -> None:
    draft = _draft(gear_files())
    draft.set_value(ROWS, "0", ("body", "name"), "Dagger")
    ((_row, old, new),) = draft.unsaved(ROWS)
    assert old is not None and new is not None

    assert row_diff(draft, ROWS, old, new) == [{"field": "body.name", "old": "Sword", "new": "Dagger"}]


def test_a_pair_shows_one_link_with_the_packed_id(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(links._kinds(), STORY, STORY_LINKS)  # type: ignore[arg-type]
    draft = _draft({STORY: story_file()}, name=STORY)

    found = {field["name"]: field.get("link", {}).get("value") for field in row_form(draft, ROWS, "0", FormOptions())}

    assert found == {"kind": None, "quest_chain_id": str(2 << 16 | 700), "quest_id": None, "next_quest": str(3 << 16 | 700)}


def test_uses_of_a_quest_are_found_in_pairs_and_packed_ids(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(links._kinds(), STORY, STORY_LINKS)  # type: ignore[arg-type]
    table = _draft({STORY: story_file()}, name=STORY).table

    uses, is_cut = find_usage("quest", 2 << 16 | 700, lambda file: file if file == STORY else None, lambda _path: table, 10)

    assert [(use.row, use.field) for use in uses] == [(0, "quest_chain_id"), (2, "next_quest")]
    assert not is_cut


def test_named_values_follow_the_layout_of_the_file(monkeypatch: pytest.MonkeyPatch) -> None:
    ranges = ((1, 1, {1: "Main", 2: "Side"}), (2, None, {1: "Side"}))
    monkeypatch.setitem(enums._enums(), (STORY, "kind"), ranges)  # type: ignore[arg-type]
    draft = _draft({STORY: story_file()}, name=STORY)

    kind = next(field for field in row_form(draft, ROWS, "0", FormOptions()) if field["name"] == "kind")

    assert kind["options"] == [["1", "Main"], ["2", "Side"]]
    assert enums.names_of(STORY, "kind", 5) == {1: "Side"}


# ── The API ──────────────────────────────────────────────────────────────────

class _Window:
    def evaluate_js(self, _code: str) -> None:
        pass


@pytest.fixture
def api(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[Api]:
    files = {**gear_files(), SIGN: sign_file(), STORY: story_file()}
    paz = build_client(tmp_path / "Paz", archives={1: {FOLDER + name: data for name, data in files.items()}, 2: {"ui/a.xml": b"<a/>"}})
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "local"))
    monkeypatch.setattr(session_module, "layouts_of", layouts_of)
    monkeypatch.setattr(bdo_api_writer, "newest_client", lambda _folder: VERSION + 1)
    monkeypatch.setitem(links._kinds(), GEAR, {"item_key": "item"})  # type: ignore[arg-type]
    monkeypatch.setitem(links._kinds(), STORY, STORY_LINKS)  # type: ignore[arg-type]
    api = Api()
    assert data_dir().is_relative_to(tmp_path)
    api.load_folder(paz, load_loc=False, load_indexes=False)
    monkeypatch.setattr(api, "_load_lookup_indexes", lambda _version: None)
    yield api
    api._folder_text_ready.wait()
    api._close_records_cache()


def _root(api: Api) -> Path:
    assert api.paz_root is not None
    return api.paz_root


def test_apply_writes_table_and_companion_and_restore_brings_them_back(api: Api) -> None:
    before = client_files(_root(api))

    answer = api.edit_row(GEAR_PATH, ROWS, "0", "set", {"path": ["body", "name"], "value": "Longsword"})
    assert (answer["changes"], answer["files"]) == (1, 1)
    applied = api.apply_edits()
    assert applied["changed"] == 2
    assert float(applied["seconds"]) >= 0

    assert api.read_entry(GEAR_PATH) == gear_files([(10, "Longsword", *GEARS[0][2:]), *GEARS[1:]])[GEAR]
    assert [file["path"] for file in api.get_modified_files()["files"]] == [GEAR_PATH, FOLDER + GEAR_OFFSET]
    assert next(row for row in api.get_children("gamecommondata/binary") if row["name"] == GEAR)["edited"] is True
    assert api.get_edit_state(GEAR_PATH)["changes"] == 0
    assert api.get_edit_row(GEAR_PATH, ROWS, "0")["row"]["status"] == "changed"

    assert api.restore_files([GEAR_PATH])["restored"] == 2
    assert client_files(_root(api)) == before
    assert api.get_edit_row(GEAR_PATH, ROWS, "0")["row"]["status"] == ""


def test_changes_to_other_tables_survive_a_restore(api: Api) -> None:
    api.edit_row(GEAR_PATH, ROWS, "0", "set", {"path": ["body", "name"], "value": "Longsword"})
    api.apply_edits()
    api.edit_row(FOLDER + SIGN, ROWS, "0", "set", {"path": ["sign_id"], "value": "9"})

    api.restore_files([GEAR_PATH])

    assert [file["name"] for file in api.get_edit_changes()["files"]] == [SIGN]


def test_a_restored_client_takes_its_backup_again(api: Api) -> None:
    api.edit_row(GEAR_PATH, ROWS, "0", "set", {"path": ["body", "name"], "value": "Longsword"})
    api.apply_edits()
    edited = client_files(_root(api))

    assert api.restore_all_files(True)["restored"] == 2
    (backup,) = api.get_modified_files()["backups"]
    api.apply_backup(backup["name"])

    assert client_files(_root(api)) == edited


def test_a_live_client_is_written_only_after_a_yes(api: Api, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(bdo_api_writer, "newest_client", lambda _folder: VERSION)
    before = client_files(_root(api))
    api.edit_row(GEAR_PATH, ROWS, "0", "set", {"path": ["body", "weight"], "value": "3"})

    assert api.apply_edits() == {"needs_live": VERSION}
    assert client_files(_root(api)) == before
    assert api.apply_edits(True)["ok"] is True


def test_a_yes_for_a_live_client_holds_for_its_folder_alone(api: Api, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(bdo_api_writer, "newest_client", lambda _folder: VERSION)
    api.edit_row(GEAR_PATH, ROWS, "0", "set", {"path": ["body", "weight"], "value": "3"})
    api.apply_edits(True)

    api.edit_row(GEAR_PATH, ROWS, "0", "set", {"path": ["body", "weight"], "value": "4"})
    assert api.apply_edits()["ok"] is True
    assert api.restore_all_files()["ok"] is True
    assert not is_live_folder_accepted(load_config(), _root(api).parent / "Other")


def test_a_refused_value_answers_its_text(api: Api) -> None:
    answer = api.edit_row(GEAR_PATH, ROWS, "0", "set", {"path": ["gear_key"], "value": "many"})

    assert "many" in answer["error"]
    assert api.get_edit_changes() == {"files": []}


def test_an_id_without_a_row_gives_a_warning(api: Api, monkeypatch: pytest.MonkeyPatch) -> None:
    # The gears stand in for the table of the items, and every ID has a name, as in a LOC newer than the table.
    monkeypatch.setitem(links.TARGETS, "item", links.LinkTarget("item", GEAR, str))  # type: ignore[index]
    path = ["body", "parts", "0", "item_key"]

    missing = api.edit_row(GEAR_PATH, ROWS, "0", "set", {"path": path, "value": "99"})
    known = api.edit_row(GEAR_PATH, ROWS, "0", "set", {"path": path, "value": "30"})

    assert "99" in missing["missing"]
    assert known["missing"] is None


def test_a_picked_quest_fills_both_fields_of_a_pair(api: Api, monkeypatch: pytest.MonkeyPatch) -> None:
    # The gears stand in for the quests: only the packed IDs 10 to 40 have a row.
    monkeypatch.setitem(links.TARGETS, "quest", links.LinkTarget("quest", GEAR, str))  # type: ignore[index]

    known = api.edit_row(STORY_PATH, ROWS, "0", "set_link", {"path": ["quest_chain_id"], "value": "30"})
    missing = api.edit_row(STORY_PATH, ROWS, "0", "set", {"path": ["quest_id"], "value": "5"})
    api.apply_edits()

    assert known["missing"] is None
    assert "30/5" in missing["missing"]
    assert api.read_entry(STORY_PATH) == story_file([(1, 30, 5, STORIES[0][3]), *STORIES[1:]])


def test_only_tables_with_a_layout_get_an_edit_tab(api: Api) -> None:
    assert api._can_edit(GEAR_PATH)
    assert not api._can_edit(FOLDER + GEAR_OFFSET)
    assert not api._can_edit("ui/a.xml")


def test_unpack_and_repack_go_through_the_api(api: Api, tmp_path: Path) -> None:
    folder = tmp_path / "work"
    assert api.unpack_entries(["ui"], str(folder)) == {"ok": True, "count": 1}
    for _ in range(200):
        if (folder / ".pazmod" / "manifest.json").exists():
            break
        time.sleep(0.01)
    (folder / "ui" / "a.xml").write_bytes(b"<b/>")

    assert api.plan_repack(str(folder))["changed"] == {"count": 1, "paths": ["ui/a.xml"]}
    assert api.repack_folder(str(folder))["changed"] == 1
    assert api.read_entry("ui/a.xml")[:4] == b"<b/>"
