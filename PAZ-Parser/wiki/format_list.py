"""The list of every doc that the index table and the doc sidebar show (`formats.js`)."""
from __future__ import annotations

import json
from collections.abc import Iterable
from dataclasses import asdict, dataclass

from format_docs.doc_paths import doc_group

from .doc_source import DocSource, first_sentence
from .layout_view import layout_views
from .versions_html import layout_versions


@dataclass(frozen=True)
class FormatEntry:
    page: str
    name: str
    others: tuple[str, ...]
    desc: str
    ext: str
    oq: int
    ig: int
    converted: bool
    known: int
    unknown: int
    # The client whose files `known` and `unknown` count, from Versions; 0 when they count the doc's fields.
    client: int


def format_entry(doc: DocSource, rows: list[tuple[str, str]]) -> FormatEntry:
    files = [file for file, _ in rows]
    desc = next((text for file, text in rows if file == doc.name), rows[0][1] if rows else "")
    purpose = doc.section("Purpose")
    if not desc and purpose is not None:
        desc = first_sentence(purpose.markdown)
    known = unknown = client = 0
    if doc.is_converted:
        newest = layout_views(doc)[0]
        known, unknown = newest.known, newest.unknown
        measured = next((version for version in layout_versions(doc.version_rows, newest.number) if version.layout == newest.number), None)
        if measured is not None:
            known, unknown, client = measured.known, measured.unknown, measured.checked
    return FormatEntry(
        page=doc.page,
        name=doc.name,
        others=tuple(file for file in files if file != doc.name),
        desc=desc,
        ext=doc_group(doc.path.name),
        oq=doc.open_questions,
        ig=doc.in_game_checks,
        converted=doc.is_converted,
        known=known,
        unknown=unknown,
        client=client,
    )


def formats_script(entries: Iterable[FormatEntry]) -> str:
    data = json.dumps([asdict(entry) for entry in entries], ensure_ascii=False, separators=(",", ":"))
    return f"var FORMATS = {data};\n"
