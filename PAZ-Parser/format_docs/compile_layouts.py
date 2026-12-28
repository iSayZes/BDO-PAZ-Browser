"""Compiles the layouts of the `.bss` and `.dbss` docs into `handlers/_layouts/`, for the app's Edit tab.

    python -m format_docs.compile_layouts      # from PAZ-Parser, with handlers/ on PYTHONPATH

`check_docs.py` runs it after every check. It parses only the docs that changed
since the last run (`compile_cache.py`), and `tests/test_compiled_layouts.py`
fails while the files are behind the docs. They are tracked, since an installed
app downloads a handler pack file by file from the commit.
"""
from __future__ import annotations

import json
import re
import sys
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if __name__ == "__main__":
    sys.path[:0] = [str(ROOT / "PAZ-Parser"), str(ROOT / "PAZ-Parser" / "handlers")]

from _common.layout.model import Field, Layout  # noqa: E402
from _common.layout.store import ENUMS_FILE, INDEX_FILE, LAYOUTS_DIR, LINKS_FILE, to_json  # noqa: E402
from _common.layout.type_grammar import NUMBER_SIZES, parse_type  # noqa: E402

from format_docs.client_files import read_client_files  # noqa: E402
from format_docs.compile_cache import CACHE_FILE, CompiledDoc, code_digest, digest, inputs_digest, read_cache, write_cache  # noqa: E402
from format_docs.doc_checks import read_layouts, shared_layout_doc, shared_layout_path  # noqa: E402
from format_docs.doc_index import IndexRows, doc_files, index_rows  # noqa: E402
from format_docs.doc_paths import TABLE_GROUPS, doc_group, format_doc_paths  # noqa: E402
from format_docs.enum_fields import compiled_enums  # noqa: E402
from format_docs.versions import read_clients  # noqa: E402

DOCS = ROOT / "docs"
CLIENTS_FILE = "clients.json"
_TEXT_REF = re.compile(r"\bstring(?:[- ]table)? ind(?:ex|ices)\b|\bind(?:ex|ices) (?:into|in|of)\b[^.;]*\bstring", re.IGNORECASE)


@dataclass(frozen=True)
class _DocLayouts:
    """A doc's compiled file and the game files its layouts read; no `text` for a doc without layouts."""

    text: str | None
    files: tuple[str, ...]


def compiled_files(docs: Path = DOCS) -> dict[str, str]:
    """File name -> text of every file that belongs in `handlers/_layouts/`, compiled from every doc."""
    rows = _index_rows(docs)
    compiled = {path.stem: _compile_doc(path, path.read_text(encoding="utf-8"), rows) for path in _table_docs(docs)}
    return _all_files(docs, compiled)


def write_compiled(folder: Path = LAYOUTS_DIR, docs: Path = DOCS, cache: Path = CACHE_FILE) -> list[str]:
    """Bring `folder` up to date with the docs; the names of the files that changed."""
    folder.mkdir(exist_ok=True)
    current = {path.name: path.read_text(encoding="utf-8") for path in folder.glob("*.json") if path.name != LINKS_FILE}
    files = _all_files(docs, _compile_changed(docs, current, cache))
    changed = [name for name, text in files.items() if current.get(name) != text]
    gone = sorted(current.keys() - files.keys())
    for name in changed:
        (folder / name).write_text(files[name], encoding="utf-8", newline="\n")
    for name in gone:
        (folder / name).unlink()
    return [*changed, *gone]


def _compile_changed(docs: Path, current: Mapping[str, str], cache: Path) -> dict[str, _DocLayouts]:
    """Every doc's compiled file by doc stem: from `current` while neither it nor what it came from changed."""
    rows = _index_rows(docs)
    paths = _table_docs(docs)
    texts = {path.name: path.read_text(encoding="utf-8") for path in paths}
    hashes = {name: digest(text) for name, text in texts.items()}
    code = code_digest()
    before = read_cache(cache, code)
    compiled: dict[str, _DocLayouts] = {}
    after: dict[str, CompiledDoc] = {}
    for path in paths:
        name, own_rows = path.name, rows.get(path.name, [])
        last = before.get(name)
        text = current.get(f"{path.stem}.json")
        output = "" if text is None else digest(text)
        if last is not None and last.output == output and last.inputs == inputs_digest(name, last.linked, hashes, own_rows):
            compiled[path.stem], after[name] = _DocLayouts(text, last.files), last
            continue
        doc = compiled[path.stem] = _compile_doc(path, texts[name], rows)
        linked = shared_layout_doc(texts[name])
        inputs = inputs_digest(name, linked, hashes, own_rows)
        after[name] = CompiledDoc(inputs, "" if doc.text is None else digest(doc.text), linked, doc.files)
    if after != before:
        write_cache(cache, code, after)
    return compiled


def _all_files(docs: Path, compiled: Mapping[str, _DocLayouts]) -> dict[str, str]:
    """The files of `compiled` (by doc stem), with the index, the enums and the newest client."""
    files = {f"{stem}.json": doc.text for stem, doc in compiled.items() if doc.text is not None}
    index = {file.lower(): stem for stem, doc in compiled.items() for file in doc.files}
    files[INDEX_FILE] = _one_line_per_key(dict(sorted(index.items())))
    files[ENUMS_FILE] = _one_line_per_file(compiled_enums(docs))
    clients = read_client_files(docs / "client-files.json").clients
    files[CLIENTS_FILE] = json.dumps({"newest_client": max(clients)}) + "\n" if clients else "{}\n"
    return files


def _index_rows(docs: Path) -> IndexRows:
    return index_rows((docs / "documented-formats.md").read_text(encoding="utf-8"))


def _table_docs(docs: Path) -> list[Path]:
    return [path for path in format_doc_paths(docs / "file-formats") if doc_group(path.name) in TABLE_GROUPS]


def _compile_doc(path: Path, text: str, rows: IndexRows) -> _DocLayouts:
    layouts, _ = read_layouts(text, path.parent)
    if not layouts:
        return _DocLayouts(None, ())
    names = doc_files(path.name, layouts, rows)
    if shared_layout_path(text, path.parent) is not None:
        names = tuple(file for file, _ in rows.get(path.name, []))
    return _DocLayouts(to_json(tuple(map(_with_text_refs, layouts)), _client_layouts(text)), names)


def _client_layouts(text: str) -> tuple[tuple[int, int], ...]:
    """(first client, layout) wherever the layout of the checked clients changes, ascending."""
    runs: list[tuple[int, int]] = []
    for check in sorted(read_clients(text), key=lambda check: check.client):
        if check.layout is not None and (not runs or runs[-1][1] != check.layout):
            runs.append((check.client, check.layout))
    return tuple(runs)


def _with_text_refs(layout: Layout) -> Layout:
    structures = tuple(
        replace(structure, fields=tuple(replace(field, is_text_ref=_is_text_ref(field), extra=()) for field in structure.fields))
        for structure in layout.structures
    )
    return replace(layout, structures=structures)


def _is_text_ref(field: Field) -> bool:
    spec = parse_type(field.type_text)
    return not isinstance(spec, str) and NUMBER_SIZES.get(spec.name) == 4 and spec.name != "f32" and bool(_TEXT_REF.search(field.notes))


def _one_line_per_file(data: Mapping[str, object]) -> str:
    lines = [f"{json.dumps(file)}: {json.dumps(fields, ensure_ascii=False)}" for file, fields in sorted(data.items())]
    return "{\n" + ",\n".join(lines) + "\n}\n"


def _one_line_per_key(data: Mapping[str, str]) -> str:
    return json.dumps(data, indent=0) + "\n"


def main(argv: Sequence[str] = ()) -> int:
    changed = write_compiled()
    print(f"compile_layouts: {len(changed)} files changed in {LAYOUTS_DIR.name}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
