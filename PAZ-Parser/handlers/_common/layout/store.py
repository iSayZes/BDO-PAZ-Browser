"""The compiled layouts in `handlers/_layouts/`: what the format docs say, for an app without the docs.

`index.json` names the layout file of each game file, `<doc>.json` holds the
layouts of one doc, newest first, `enums.json` the named values of fields and
`clients.json` the newest client the docs were checked on. `format_docs/compile_layouts.py` writes them.
"""
from __future__ import annotations

import json
from collections.abc import Mapping
from dataclasses import dataclass
from functools import cache
from pathlib import Path

from .model import Field, Layout, SizeSpec, Structure, resolved_structures

LAYOUTS_DIR = Path(__file__).resolve().parents[2] / "_layouts"
INDEX_FILE = "index.json"
# Which fields hold a key of another table (`links.py`); `format_docs/find_links.py` writes it.
LINKS_FILE = "links.json"
# The names of numbers that stand for a value (`enums.py`).
ENUMS_FILE = "enums.json"


@dataclass(frozen=True)
class CompiledLayouts:
    layouts: tuple[Layout, ...]
    # (first client, layout number) wherever the layout changes, ascending; from the doc's Versions.
    clients: tuple[tuple[int, int], ...]

    def order(self, client: int | None) -> list[int]:
        """The indexes of `layouts` in the order to try them: the one `client` was checked with, then newest first."""
        indexes = list(range(len(self.layouts)))
        if client is None or not self.clients:
            return indexes
        covering = [number for first, number in self.clients if first <= client]
        number = covering[-1] if covering else self.clients[0][1]
        return sorted(indexes, key=lambda index: self.layouts[index].number != number)

    def structures(self, index: int) -> dict[str, Structure]:
        return resolved_structures(self.layouts, index)


def layouts_of(file: str, folder: Path = LAYOUTS_DIR) -> CompiledLayouts | None:
    """The compiled layouts of the game file named `file`, or None when no doc describes it."""
    stem = _index(folder).get(file.lower())
    return None if stem is None else _read(folder / f"{stem}.json")


def to_json(layouts: tuple[Layout, ...], clients: tuple[tuple[int, int], ...]) -> str:
    """The text of a compiled layout file: a line per structure, so a doc change shows as a small diff."""
    lines = [f'{{"clients": {json.dumps(clients)}, "layouts": [']
    for at, layout in enumerate(layouts):
        lines.append(f'{{"number": {layout.number}, "structures": [')
        structures = [json.dumps(_structure_data(structure), ensure_ascii=False) for structure in layout.structures]
        lines.append(",\n".join(structures))
        lines.append("]}" + ("," if at < len(layouts) - 1 else ""))
    lines.append("]}")
    return "\n".join(lines) + "\n"


def _structure_data(structure: Structure) -> dict:
    size = structure.size
    return {
        "name": structure.name,
        "size": None if size is None else [size.is_variable, size.fixed, size.external],
        "fields": [
            [field.offset.strip("`"), field.type_text, field.name, int(field.is_text_ref), field.notes] for field in structure.fields
        ],
    }


@cache
def _index(folder: Path) -> Mapping[str, str]:
    try:
        return json.loads((folder / INDEX_FILE).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}


@cache
def _read(path: Path) -> CompiledLayouts:
    data = json.loads(path.read_text(encoding="utf-8"))
    layouts = tuple(
        Layout(layout["number"], 0, tuple(_structure(structure) for structure in layout["structures"])) for layout in data["layouts"]
    )
    return CompiledLayouts(layouts, tuple((first, number) for first, number in data["clients"]))


def _structure(data: dict) -> Structure:
    fields = tuple(
        Field(0, offset, type_text, name, notes, is_text_ref=bool(is_text_ref)) for offset, type_text, name, is_text_ref, notes in data["fields"]
    )
    return Structure(data["name"], 0, None if data["size"] is None else SizeSpec(*data["size"]), fields)
