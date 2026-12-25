"""Builds the format docs wiki: a static site from docs/file-formats/<group>/.

`render_site` renders an index page, one page per doc, `formats.js` with
the list both page kinds show and `clients.js` with each doc's result per
client for the index page; `build_site` writes them with the static CSS
and JS and the app's favicon. See "Format Docs Wiki" in docs/format-docs.md.
"""
from __future__ import annotations

import posixpath
import shutil
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

from format_docs import format_doc_paths
from format_docs.doc_index import index_rows
from format_docs.versions import read_clients, read_rows

from .client_index import clients_script
from .doc_page import doc_page
from .doc_source import read_doc
from .format_list import documented_counts, format_entry, formats_script, game_totals
from .index_page import index_page
from .page_shell import CLIENTS_SCRIPT, FAVICON, FORMATS_SCRIPT, INDEX_PAGE, REPO_URL, STATIC_DIR

__all__ = ["BuildResult", "RenderedSite", "build_site", "render_site"]

FORMATS_DIR = "file-formats"
DOCUMENTED_FORMATS = "documented-formats.md"
README = "README.md"
_STATIC_SOURCE = Path(__file__).parent / "static"
_FAVICON_SOURCE = Path(__file__).parent.parent / "ui" / FAVICON


@dataclass(frozen=True)
class BuildResult:
    out_dir: Path
    pages: int
    converted: int


@dataclass(frozen=True)
class RenderedSite:
    """The generated files by name: `index.html`, `formats.js`, `clients.js` and one page per doc."""

    files: dict[str, str]
    doc_pages: int
    converted: int


def render_site(docs_dir: Path) -> RenderedSite:
    """Renders the wiki for `docs_dir` (the repo's docs/ folder) without writing it."""
    docs = [read_doc(path) for path in format_doc_paths(docs_dir / FORMATS_DIR)]
    documented = docs_dir / DOCUMENTED_FORMATS
    rows = index_rows(documented.read_text(encoding="utf-8")) if documented.exists() else {}
    entries = [format_entry(doc, rows.get(doc.path.name, [])) for doc in docs]
    readme = docs_dir.parent / README
    totals = game_totals(readme.read_text(encoding="utf-8")) if readme.exists() else {}
    pages = {_repo_path(docs_dir, doc.path): doc.page for doc in docs}
    axis = _timeline_axis(doc.text for doc in docs)
    files = {
        FORMATS_SCRIPT: formats_script(entries, documented_counts(rows), totals),
        CLIENTS_SCRIPT: clients_script(docs),
        INDEX_PAGE: index_page(),
        **{doc.page: doc_page(doc, _links(pages, _repo_path(docs_dir, doc.path.parent)), axis) for doc in docs},
    }
    return RenderedSite(files, len(docs), sum(1 for doc in docs if doc.is_converted))


def build_site(docs_dir: Path, out_dir: Path) -> BuildResult:
    """Writes the wiki for `docs_dir` (the repo's docs/ folder) into `out_dir`."""
    site = render_site(docs_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copytree(_STATIC_SOURCE, out_dir / STATIC_DIR, dirs_exist_ok=True)
    shutil.copy2(_FAVICON_SOURCE, out_dir / STATIC_DIR / FAVICON)
    for name, text in site.files.items():
        (out_dir / name).write_text(text, encoding="utf-8")
    return BuildResult(out_dir, site.doc_pages, site.converted)


def _timeline_axis(texts: Iterable[str]) -> tuple[int, ...]:
    """Every client any doc's Versions names, oldest first: the one axis all timelines share."""
    clients: set[int] = set()
    for text in texts:
        clients.update(check.client for check in read_clients(text))
        clients.update(client for row in read_rows(text) for client in (row.first, row.checked))
    return tuple(sorted(clients))


def _repo_path(docs_dir: Path, path: Path) -> str:
    """`path` from the repo root, as a link resolves to it: `docs/file-formats/dbss/buff_dbss.md`."""
    return posixpath.join(docs_dir.name, path.relative_to(docs_dir).as_posix())


def _links(pages: dict[str, str], folder: str):
    """Maps a link in a format doc in `folder` (from the repo root): another doc goes to its page, other repo files to GitHub."""

    def resolve(url: str) -> str:
        if url.startswith(("http://", "https://", "#", "mailto:")):
            return url
        path, _, anchor = url.partition("#")
        suffix = f"#{anchor}" if anchor else ""
        repo_path = posixpath.normpath(posixpath.join(folder, path))
        if repo_path in pages:
            return pages[repo_path] + suffix
        return f"{REPO_URL}/blob/main/{repo_path}{suffix}"

    return resolve
