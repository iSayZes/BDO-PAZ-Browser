"""Client 3569's renamed tables (`paz/table_rename.py`): the rule, handler lookups, and a small client that ships them."""
from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import pytest

import bdo_preview
import table_edit.session as session_module
from _common.layout import rebuilt_index
from api import bdo_api_handler_updates
from api.bdo_api import Api
from api.bdo_file_names import path_matcher
from bdo_preview import HexHandler, get_handler, handler_client, is_handled_file
from cli.parsed_file import find_entry
from paz.table_rename import (
    RENAME_CLIENT, are_tables_renamed, find_table, has_renamed_tables, known_name, new_table_name, old_table_name,
    set_tables_renamed, table_client,
)
from tests.layout_tables import GEAR, GEAR_OFFSET, GEARS, gear_files, layouts_of
from updates.handler_versions import ActiveHandlerVersion
from tests.paz_client import VERSION, build_client, client_files

_BINARY = "gamecommondata/binary/"
_MARKER = f"{_BINARY}seasonpass.bss"
_GEAR_BSS = f"{_BINARY}gear.bss"
# Asia's client number when NA/EU was at 3569.
_ASIA_CLIENT = 1378


@pytest.fixture
def renamed() -> Iterator[None]:
    set_tables_renamed(True)
    yield
    set_tables_renamed(False)


# ── The rule ─────────────────────────────────────────────────────────────────

def test_a_client_is_renamed_when_a_late_table_is_a_bss_file() -> None:
    assert has_renamed_tables({_MARKER}.__contains__)
    # Old clients ship `title.bss` too, in an older format.
    assert not has_renamed_tables({f"{_BINARY}title.bss", f"{_BINARY}seasonpass.dbss"}.__contains__)


def test_a_renamed_client_reads_at_least_as_the_one_that_renamed_the_tables() -> None:
    assert table_client(_ASIA_CLIENT, True) == RENAME_CLIENT
    assert table_client(RENAME_CLIENT + 1, True) == RENAME_CLIENT + 1
    assert table_client(_ASIA_CLIENT, False) == _ASIA_CLIENT


def test_names_stay_on_a_client_without_the_rename() -> None:
    assert old_table_name("title.bss") is None
    assert new_table_name("title.dbss") is None
    assert find_table({"title.bss": 1}.get, "title.dbss") is None


@pytest.mark.usefixtures("renamed")
def test_a_renamed_table_goes_by_its_old_name_unless_its_new_one_is_known() -> None:
    assert known_name("title.bss", {"title.dbss"}.__contains__) == "title.dbss"
    assert known_name("#na#title.bss", {"title.dbss"}.__contains__) == "title.dbss"
    assert known_name("servant.bss", {"servant.bss", "servant.dbss"}.__contains__) == "servant.bss"
    assert known_name("other.bss", {"title.dbss"}.__contains__) == "other.bss"
    assert find_table({"title.bss": 1}.get, "title.dbss") == 1
    assert find_table({"title.bss": 1}.get, "titleoffset.dbss") is None
    assert find_table({"title.bss": 1}.get, "title.dbss", {"title.bss"}.__contains__) is None


@pytest.mark.usefixtures("renamed")
def test_a_renamed_table_opens_with_the_handler_of_its_old_name(monkeypatch: pytest.MonkeyPatch) -> None:
    handler = HexHandler()
    monkeypatch.setitem(bdo_preview._REGISTRY, "gear.dbss", handler)

    assert get_handler("Gear.bss", ".bss") is handler
    assert is_handled_file("gear.bss")
    assert path_matcher("gear.bss")(_GEAR_BSS)
    assert not path_matcher("gear.dbss")(_GEAR_BSS)
    set_tables_renamed(False)
    assert get_handler("gear.bss", ".bss") is not handler


# ── A client ─────────────────────────────────────────────────────────────────

@pytest.fixture
def api(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[Api]:
    """A client as 3569 ships it, numbered as Asia's: `gear.bss` and no offset file."""
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "local"))
    monkeypatch.setattr(session_module, "layouts_of", layouts_of)
    monkeypatch.setattr(rebuilt_index, "layouts_of", layouts_of)
    monkeypatch.setattr(rebuilt_index, "FORMATS", {"gear": rebuilt_index._bare("I", lead=4)})
    files = {1: {_GEAR_BSS: gear_files()[GEAR], _MARKER: b"PABR"}}
    api = _open(build_client(tmp_path / "Paz", _ASIA_CLIENT, files))
    monkeypatch.setattr(api, "_load_lookup_indexes", lambda _version: None)
    yield api
    api._folder_text_ready.wait()
    api._close_records_cache()


def _open(paz: Path) -> Api:
    api = Api()
    api.load_folder(paz, load_loc=False, load_indexes=False)
    return api


def test_a_renamed_client_gives_tables_and_companions_by_their_old_names(api: Api) -> None:
    assert (are_tables_renamed(), handler_client()) == (True, RENAME_CLIENT)
    entry = api.get_entry(_BINARY + GEAR)
    assert entry is not None and entry.internal_path == _GEAR_BSS
    assert find_entry(api.entries, GEAR).internal_path == _GEAR_BSS
    assert api._load_companion_sync(_BINARY + GEAR_OFFSET) == gear_files()[GEAR_OFFSET]
    # The records cache keys the companion on the table it is built from.
    assert api._companion_source(_BINARY + GEAR_OFFSET) == entry
    assert api._load_companion_sync(f"{_BINARY}otheroffset.dbss") is None
    assert [api.has_table_file(_BINARY + name) for name in (GEAR, GEAR_OFFSET, "otheroffset.dbss")] == [True, True, False]


def test_the_page_shows_the_name_the_client_has(api: Api, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        bdo_api_handler_updates, "handler_version", lambda _name: ActiveHandlerVersion("gear.dbss", "2027.01.01")
    )

    assert api.client_file_name(_BINARY + GEAR) == {"path": _GEAR_BSS, "name": "gear.bss"}
    assert api.client_file_name("ui/absent.xml") == {"path": "ui/absent.xml", "name": "absent.xml"}
    assert api.get_handler_version("gear.bss") == {"key": "gear.bss", "version": "2027.01.01"}
    set_tables_renamed(False)
    assert api.get_handler_version("gear.dbss") == {"key": "gear.dbss", "version": "2027.01.01"}


def test_an_edit_of_a_renamed_table_writes_the_table_alone(api: Api) -> None:
    paz = api._paz_root
    assert paz is not None
    before = set(client_files(paz))
    assert api._can_edit(_GEAR_BSS)

    api._session().draft(_GEAR_BSS).set_value("rows", "0", ("body", "name"), "A longer name")
    assert api.apply_edits(allow_live=True)["ok"]

    reopened = _open(paz)
    table = gear_files([(GEARS[0][0], "A longer name", *GEARS[0][2:]), *GEARS[1:]])
    assert reopened.client_file(_GEAR_BSS) == table[GEAR]
    assert [entry.internal_path for entry in reopened.entries if "gear" in entry.internal_path] == [_GEAR_BSS]
    assert not any("offset" in name for name in set(client_files(paz)) - before)


def test_loading_an_older_client_ends_the_rule(api: Api, tmp_path: Path) -> None:
    assert are_tables_renamed()

    older = _open(build_client(tmp_path / "Old" / "Paz"))

    assert (are_tables_renamed(), handler_client()) == (False, VERSION)
    assert older.get_entry(f"{_BINARY}title.dbss") is None
