"""The compiled layouts in `handlers/_layouts/` say what the format docs say."""
from __future__ import annotations

import json

from _common.layout.links import TARGETS, linked_fields
from _common.layout.store import LAYOUTS_DIR, LINKS_FILE, layouts_of
from format_docs.compile_layouts import compiled_files


def test_the_files_are_up_to_date_with_the_docs() -> None:
    files = compiled_files()
    tracked = {path.name: path.read_text(encoding="utf-8") for path in LAYOUTS_DIR.glob("*.json") if path.name != LINKS_FILE}
    stale = sorted(name for name in files.keys() | tracked.keys() if files.get(name) != tracked.get(name))

    assert not stale, f"run `python -m format_docs.compile_layouts` from PAZ-Parser: {stale[:10]}"


def test_a_layout_covers_the_clients_of_its_versions() -> None:
    layouts = layouts_of("buff.dbss")

    assert layouts is not None
    newest = layouts.order(None)[0]
    assert layouts.order(layouts.clients[-1][0])[0] == newest
    assert layouts.layouts[layouts.order(layouts.clients[0][0])[0]].number == layouts.clients[0][1]


def test_every_link_names_a_known_target_and_a_documented_table() -> None:
    links = json.loads((LAYOUTS_DIR / LINKS_FILE).read_text(encoding="utf-8"))

    assert {kind for fields in links.values() for kind in fields.values()} <= TARGETS.keys()
    assert all(layouts_of(file) is not None for file in links)
    assert all(layouts_of(target.file) is not None and linked_fields(kind) for kind, target in TARGETS.items())
