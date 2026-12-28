"""The compiled layouts in `handlers/_layouts/` say what the format docs say."""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from _common.layout.enums import names_of
from _common.layout.links import TARGETS, linked_fields
from _common.layout.store import LAYOUTS_DIR, LINKS_FILE, layouts_of
from format_docs import compile_layouts
from format_docs.compile_layouts import compiled_files, write_compiled
from format_docs.enum_fields import ENUM_FIELDS


def test_the_files_are_up_to_date_with_the_docs() -> None:
    files = compiled_files()
    tracked = {path.name: path.read_text(encoding="utf-8") for path in LAYOUTS_DIR.glob("*.json") if path.name != LINKS_FILE}
    stale = sorted(name for name in files.keys() | tracked.keys() if files.get(name) != tracked.get(name))

    assert not stale, f"run `python -m format_docs.compile_layouts` from PAZ-Parser: {stale[:10]}"


def _layout_doc(name: str, field: str) -> str:
    table = f"| Offset | Type | Field | Notes |\n| --- | --- | --- | --- |\n| `+0x00` | u32 | {field} | note |\n"
    return f"# `{name}` Format\n\n## Layout 1\n\n### File Layout\n\n{table}"


@pytest.fixture
def small_docs(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Docs of three tables, `shared.bss` with the layout of `first.bss`, and no enums."""
    folder = tmp_path / "docs" / "file-formats" / "bss"
    folder.mkdir(parents=True)
    (folder / "first_bss.md").write_text(_layout_doc("first.bss", "key"), encoding="utf-8")
    (folder / "second_bss.md").write_text(_layout_doc("second.bss", "key"), encoding="utf-8")
    (folder / "shared_bss.md").write_text("# `shared.bss` Format\n\nSame layout as [`first.bss`](first_bss.md).\n", encoding="utf-8")
    rows = "".join(f"| `{name}.bss` | Rows | [doc](file-formats/bss/{name}_bss.md) |\n" for name in ("first", "second", "shared"))
    (tmp_path / "docs" / "documented-formats.md").write_text(f"| File | Description | Docs |\n| --- | --- | --- |\n{rows}", encoding="utf-8")
    monkeypatch.setattr(compile_layouts, "compiled_enums", lambda _docs: {})
    return tmp_path / "docs"


def test_a_second_compile_reads_only_the_docs_that_changed(small_docs: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    out, cache = tmp_path / "out", tmp_path / "cache" / "layouts.json"
    parsed: list[str] = []
    compile_doc = compile_layouts._compile_doc

    def counted(path: Path, *args: object) -> object:
        parsed.append(path.stem)
        return compile_doc(path, *args)  # pyright: ignore[reportArgumentType]

    def compile_again() -> tuple[list[str], list[str]]:
        parsed.clear()
        changed = write_compiled(out, small_docs, cache)
        assert {path.name: path.read_text(encoding="utf-8") for path in out.iterdir()} == compiled_files_of(small_docs)
        return sorted(parsed), sorted(changed)

    def compiled_files_of(docs: Path) -> dict[str, str]:
        with monkeypatch.context() as patch:
            patch.setattr(compile_layouts, "_compile_doc", compile_doc)
            return compiled_files(docs)

    monkeypatch.setattr(compile_layouts, "_compile_doc", counted)
    formats = small_docs / "file-formats" / "bss"
    assert compile_again()[0] == ["first_bss", "second_bss", "shared_bss"]
    assert compile_again() == ([], [])

    # The doc another one shares its layouts with.
    (formats / "first_bss.md").write_text(_layout_doc("first.bss", "item_key"), encoding="utf-8")
    assert compile_again() == (["first_bss", "shared_bss"], ["first_bss.json", "shared_bss.json"])

    # A compiled file edited by hand, a doc taken out and an index row changed.
    (out / "second_bss.json").write_text("{}", encoding="utf-8")
    assert compile_again() == (["second_bss"], ["second_bss.json"])
    (formats / "shared_bss.md").unlink()
    assert compile_again()[0] == [] and not (out / "shared_bss.json").exists()
    index = small_docs / "documented-formats.md"
    index.write_text(index.read_text(encoding="utf-8").replace("`second.bss`", "`renamed.bss`"), encoding="utf-8")
    assert compile_again() == (["second_bss"], ["index.json"])


def test_a_broken_cache_compiles_every_doc(small_docs: Path, tmp_path: Path) -> None:
    cache = tmp_path / "layouts.json"
    cache.write_text("[]", encoding="utf-8")

    assert "first_bss.json" in write_compiled(tmp_path / "out", small_docs, cache)
    assert write_compiled(tmp_path / "out", small_docs, cache) == []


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
