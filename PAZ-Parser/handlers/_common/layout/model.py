"""A file format's layouts: structures of named, typed fields, as the format docs describe them."""
from __future__ import annotations

import re
from collections.abc import Sequence
from dataclasses import dataclass, replace

# The heading of the table a file starts with; a companion file has one under its own name (`companion_key`).
FILE_LAYOUT = "File Layout"
UNKNOWN_PREFIX = "unknown_"
# The offset-file row fields that place and size a structure sized by that file.
OFFSET_FIELD = re.compile(r"^(?:[a-z0-9_]+_)?offset$")
SIZE_FIELD = re.compile(r"^(?:[a-z0-9_]+_)?size$")


@dataclass(frozen=True)
class Field:
    """One row of a layout table."""

    line: int
    offset: str
    type_text: str
    name: str
    notes: str
    # Columns between Field and Notes, such as `Source`: (header, cell) pairs.
    extra: tuple[tuple[str, str], ...] = ()
    # The number is an index into the file's string table; the compiled layouts set it (`store.py`).
    is_text_ref: bool = False


@dataclass(frozen=True)
class SizeSpec:
    """The size a structure heading states.

    `fixed` is the total for a fixed-size structure and the fixed part for a
    variable one. `external` names the offset file that gives the size, if any.
    """

    is_variable: bool
    fixed: int | None
    external: str | None = None


@dataclass(frozen=True)
class Structure:
    """A `###` heading inside a layout and its layout table.

    `size` is None for a top-level table (`File Layout` or a companion file).
    """

    name: str
    line: int
    size: SizeSpec | None
    fields: tuple[Field, ...]

    @property
    def is_top_level(self) -> bool:
        return self.size is None


@dataclass(frozen=True)
class Layout:
    """A `## Layout N` section."""

    number: int
    line: int
    structures: tuple[Structure, ...]

    def find(self, name: str) -> Structure | None:
        return next((structure for structure in self.structures if structure.name == name), None)


def companion_key(file: str) -> str:
    """The structure name of the table the companion `file` starts with: its name in backticks."""
    return f"`{file}`"


def sized_by_fields(structure: Structure) -> Structure:
    """`structure` ending where its fields do, for a client without the offset companion that holds its size."""
    size = structure.size
    if size is None or not size.external:
        return structure
    return replace(structure, size=replace(size, external=None, is_variable=True))


def resolved_structures(layouts: Sequence[Layout], index: int) -> dict[str, Structure]:
    """Every structure layout `index` uses: its own, the rest from the newer layouts above it."""
    structures: dict[str, Structure] = {}
    for layout in layouts[: index + 1]:
        structures.update((structure.name, structure) for structure in layout.structures)
    return structures
