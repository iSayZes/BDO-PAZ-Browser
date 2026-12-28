"""The compiled layouts in `handlers/_layouts/` say what the format docs say."""
from __future__ import annotations

import json

from _common.layout.enums import names_of
from _common.layout.links import TARGETS, linked_fields
from _common.layout.store import LAYOUTS_DIR, LINKS_FILE, layouts_of
from format_docs.compile_layouts import compiled_files
from format_docs.enum_fields import ENUM_FIELDS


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


def test_every_enum_names_values_of_a_documented_field() -> None:
    for enum in ENUM_FIELDS:
        layouts = layouts_of(enum.file)
        assert layouts is not None, enum
        fields = {field.name for layout in layouts.layouts for structure in layout.structures for field in structure.fields}
        assert enum.field in fields, enum
        assert names_of(enum.file, enum.field, enum.first_layout), enum


def test_quest_types_are_named_by_the_enum_of_the_layout() -> None:
    assert names_of("quest.dbss", "quest_category", 8)[1] == "Story"
    assert names_of("quest.dbss", "quest_category", 9)[1] == "Main"
