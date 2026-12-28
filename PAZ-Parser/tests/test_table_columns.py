"""The Columns menu: what `table()` shows and offers, and the picks saved per file."""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

import pytest

import api.bdo_config as bdo_config
from api.bdo_api import Api
from api.bdo_config import TABLE_COLUMNS_KEY, TABLE_PINS_KEY, column_picks, load_config
from bdo_models import PazEntry
from bdo_preview import PreviewHandler
from _common.html import Column, table
from _common.table_view import TableView, page_records, table_view

_COLUMNS = [Column("ID", "num", sort_key="id"), Column("AP &amp; DP", sort_key="ap"), Column("Icon")]
_RECORDS = [
    {"id": 1, "ap": 5, "name_kr": "a", "id_dup": 1, "row": 0, "unknown_04": 7, "_name_pa": "a"},
    {"id": 2, "ap": 6, "name_kr": "<b>", "id_dup": 2, "row": 1, "unknown_04": 8, "_name_pa": "b"},
]
_PATH = "gamecommondata/binary/things.dbss"


def _rows(records: list[dict]) -> list[list]:
    return [[str(record["id"]), str(record["ap"]), "icon"] for record in records]


def _render(view: TableView, records: list[dict] | None = None) -> str:
    with table_view(view), page_records(_RECORDS if records is None else records):
        return table("", _COLUMNS, _rows(_RECORDS))


def _menu(page: str) -> dict[str, dict]:
    match = re.search(r'data-columns="([^"]*)"', page)
    assert match is not None
    return {column["key"]: column for column in json.loads(html.unescape(match.group(1)))}


def _shown(page: str) -> list[str]:
    return [key for key, column in _menu(page).items() if column["shown"]]


def test_without_a_view_a_table_is_the_handlers_own() -> None:
    page = table("", _COLUMNS, _rows(_RECORDS))

    assert "data-columns" not in page
    assert page.count("<th ") == len(_COLUMNS)


def test_default_view_shows_the_handlers_columns_and_offers_the_other_fields() -> None:
    page = _render(TableView())

    assert _shown(page) == ["id", "ap", "#Icon"]
    assert list(_menu(page)) == ["id", "ap", "#Icon", "name_kr", "id_dup"]
    assert _menu(page)["ap"]["label"] == "AP & DP"
    assert page.count("<th ") == len(_COLUMNS)


def _header_keys(page: str) -> list[str]:
    return re.findall(r'<th [^>]*data-sort-key="([^"]+)"', page)


def test_only_the_first_column_is_pinned_by_default_and_can_be_unpinned() -> None:
    page = _render(TableView())

    assert [key for key, column in _menu(page).items() if column["pinned"]] == ["id"]
    assert page.count('style="left:var(--pin-0,auto)"') == 1 + len(_RECORDS)
    assert "pinned" not in _render(TableView(pins={"id": False})).split("<table", 1)[1]


def test_pinned_columns_come_first_in_table_order_with_their_cells() -> None:
    page = _render(TableView({"id_dup": True}, pins={"id_dup": True, "ap": True}))

    assert _header_keys(page) == ["id", "ap", "id_dup"]
    assert re.findall(r"<td [^>]*>([^<]*)</td>", page)[:4] == ["1", "5", "1", "icon"]
    assert "var(--pin-2,auto)" in page


def test_a_hidden_column_is_not_pinned() -> None:
    page = _render(TableView({"ap": False}, pins={"ap": True}))

    assert not _menu(page)["ap"]["pinned"]
    assert _header_keys(page) == ["id"]


def test_a_picked_field_shows_escaped_and_a_hidden_column_leaves_the_html() -> None:
    page = _render(TableView({"name_kr": True, "ap": False}))

    assert _shown(page) == ["id", "#Icon", "name_kr"]
    assert 'data-sort-key="name_kr"' in page
    assert 'data-sort-key="ap"' not in page
    assert '<td class="">&lt;b&gt;</td>' in page
    assert '<td class="">5</td>' not in page


def test_the_first_column_always_shows() -> None:
    page = _render(TableView({"id": False}))

    assert _menu(page)["id"]["locked"]
    assert "id" in _shown(page)


def test_unknown_fields_show_with_the_setting_and_can_be_hidden() -> None:
    assert "unknown_04" in _shown(_render(TableView(show_unknown=True)))
    assert "unknown_04" not in _shown(_render(TableView({"unknown_04": False}, show_unknown=True)))
    assert "unknown_04" not in _menu(_render(TableView({"unknown_04": True})))


def test_rows_that_are_not_the_page_records_offer_no_fields() -> None:
    page = _render(TableView({"name_kr": True}), _RECORDS[:1])

    assert list(_menu(page)) == ["id", "ap", "#Icon"]


def test_a_field_the_handler_cannot_sort_by_gets_a_plain_header() -> None:
    with table_view(TableView({"id_dup": True})), page_records(_RECORDS, is_sortable=False):
        page = table("", _COLUMNS, _rows(_RECORDS))

    assert "id_dup" in _shown(page)
    assert 'data-sort-key="id_dup"' not in page


# ── Api ──────────────────────────────────────────────────────────────────────

class _ThingHandler(PreviewHandler):
    def sortable_fields(self) -> tuple[str, ...]:
        return ("id", "ap")

    def get_records(self, data: bytes, entry: PazEntry, companions: dict[str, bytes]) -> list[dict]:
        return [dict(record) for record in _RECORDS]

    def render_records_page(self, records: list[dict], page: int, page_size: int) -> str:
        return table("", _COLUMNS, _rows(records[page * page_size : (page + 1) * page_size]))


@pytest.fixture
def api(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Api:
    monkeypatch.setattr(bdo_config, "config_file", lambda: tmp_path / "paz_config.json")
    app = Api()
    entry = PazEntry("test.paz", _PATH, 0, 1, 1, 0, 0)
    app._build_entry_response(b"x", _PATH, entry, _ThingHandler(), {}, {})
    return app


def _page(api: Api) -> str:
    return api.get_parsed_page(_PATH, 0, "id", "asc")["html"]


def test_picks_are_saved_per_file_and_reset(api: Api) -> None:
    api.set_table_column(_PATH, "id_dup", True)
    api.set_table_column(_PATH, "ap", False)

    assert _shown(_page(api)) == ["id", "#Icon", "id_dup"]
    assert column_picks(load_config(), TABLE_COLUMNS_KEY, "things.dbss") == {"id_dup": True, "ap": False}
    assert column_picks(load_config(), TABLE_COLUMNS_KEY, "other.dbss") == {}

    api.reset_table_columns(_PATH)

    assert _shown(_page(api)) == ["id", "ap", "#Icon"]


def test_pinning_shows_a_hidden_column_and_reset_drops_the_pin(api: Api) -> None:
    api.set_table_pin(_PATH, "id_dup", True)

    assert _header_keys(_page(api)) == ["id", "id_dup", "ap"]
    assert column_picks(load_config(), TABLE_PINS_KEY, "things.dbss") == {"id_dup": True}

    api.reset_table_columns(_PATH)

    assert _header_keys(_page(api)) == ["id", "ap"]
    assert column_picks(load_config(), TABLE_PINS_KEY, "things.dbss") == {}


def test_unknown_fields_are_one_setting_for_every_table(api: Api) -> None:
    api.set_show_unknown_fields(True)

    assert api.get_settings()["show_unknown_fields"] is True
    assert "unknown_04" in _shown(_page(api))


def test_malformed_saved_picks_are_dropped(api: Api) -> None:
    cfg = {"table_columns": {"a.dbss": {"id": "yes", "ap": True}, "b.dbss": [1]}}

    assert column_picks(cfg, TABLE_COLUMNS_KEY, "a.dbss") == {"ap": True}
    assert column_picks(cfg, TABLE_COLUMNS_KEY, "b.dbss") == {}
