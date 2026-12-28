"""Compiles the layouts of the `.bss` and `.dbss` docs into `handlers/_layouts/`, for the app's Edit tab.

    python -m format_docs.compile_layouts      # from PAZ-Parser, with handlers/ on PYTHONPATH

`check_docs.py` runs it after every check, and `tests/test_compiled_layouts.py`
fails while the files are behind the docs. They are tracked, since an installed
app downloads a handler pack file by file from the commit.
"""
from __future__ import annotations

import json
import re
import sys
from collections.abc import Mapping, Sequence
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if __name__ == "__main__":
    sys.path[:0] = [str(ROOT / "PAZ-Parser"), str(ROOT / "PAZ-Parser" / "handlers")]

from _common.layout.model import Field, Layout  # noqa: E402
from _common.layout.store import ENUMS_FILE, INDEX_FILE, LAYOUTS_DIR, LINKS_FILE, to_json  # noqa: E402
from _common.layout.type_grammar import NUMBER_SIZES, parse_type  # noqa: E402

from format_docs.client_files import read_client_files  # noqa: E402
from format_docs.doc_checks import read_layouts, shared_layout_path  # noqa: E402
from format_docs.doc_index import doc_files, index_rows  # noqa: E402
from format_docs.doc_paths import TABLE_GROUPS, doc_group, format_doc_paths  # noqa: E402
from format_docs.enum_fields import compiled_enums  # noqa: E402
from format_docs.versions import read_clients  # noqa: E402

DOCS = ROOT / "docs"
CLIENTS_FILE = "clients.json"
_TEXT_REF = re.compile(r"\bstring(?:[- ]table)? ind(?:ex|ices)\b|\bind(?:ex|ices) (?:into|in|of)\b[^.;]*\bstring", re.IGNORECASE)


def compiled_files(docs: Path = DOCS) -> dict[str, str]:
    """File name -> text of every file that belongs in `handlers/_layouts/`."""
    rows = index_rows((docs / "documented-formats.md").read_text(encoding="utf-8"))
    index: dict[str, str] = {}
    files: dict[str, str] = {}
    for path in format_doc_paths(docs / "file-formats"):
        if doc_group(path.name) not in TABLE_GROUPS:
            continue
        text = path.read_text(encoding="utf-8")
        layouts, _ = read_layouts(text, path.parent)
        if not layouts:
            continue
        names = doc_files(path.name, layouts, rows)
        if shared_layout_path(text, path.parent) is not None:
            names = tuple(file for file, _ in rows.get(path.name, []))
        index.update({name.lower(): path.stem for name in names})
        files[f"{path.stem}.json"] = to_json(tuple(map(_with_text_refs, layouts)), _client_layouts(text))
    files[INDEX_FILE] = _one_line_per_key(dict(sorted(index.items())))
    files[ENUMS_FILE] = _one_line_per_file(compiled_enums(docs))
    clients = read_client_files(docs / "client-files.json").clients
    files[CLIENTS_FILE] = json.dumps({"newest_client": max(clients)}) + "\n" if clients else "{}\n"
    return files


def write_compiled(folder: Path = LAYOUTS_DIR, docs: Path = DOCS) -> list[str]:
    """Bring `folder` up to date with the docs; the names of the files that changed."""
    files = compiled_files(docs)
    folder.mkdir(exist_ok=True)
    current = {path.name: path.read_text(encoding="utf-8") for path in folder.glob("*.json") if path.name != LINKS_FILE}
    changed = [name for name, text in files.items() if current.get(name) != text]
    gone = sorted(current.keys() - files.keys())
    for name in changed:
        (folder / name).write_text(files[name], encoding="utf-8", newline="\n")
    for name in gone:
        (folder / name).unlink()
    return [*changed, *gone]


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
