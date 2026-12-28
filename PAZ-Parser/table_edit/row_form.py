"""A row as the form the page shows, and the differences between two versions of a row."""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from _common.layout.enums import names_of
from _common.layout.row_edit import can_resize, value_text
from _common.layout.tree import Node, is_string, leaves
from _common.layout.type_grammar import NUMBER_SIZES
from _common.layout.values import number_range

from .draft import Path, RowId, TableDraft
from .row_link import RowLink, field_name, link_at

# Items of a list the page gets before "Show all" is clicked.
LIST_LIMIT = 50
# Differences listed per row in the review.
_DIFF_LIMIT = 200


@dataclass(frozen=True)
class FormOptions:
    show_unknown: bool = False
    can_edit_unknown: bool = False
    # Lists shown in full, by path.
    open_lists: frozenset[Path] = frozenset()


def row_form(draft: TableDraft, section: str, row: RowId, options: FormOptions) -> list[dict]:
    """The fields of a row as nested dicts, in file order."""
    data = draft.row(section, row)
    fmt = draft.format(section)
    original = draft.original_row(section, row)
    old = draft.original.row_format(section).read(original) if original is not None else None
    key = draft.key(section)
    keys = {path for paths in key.parts for path in paths} if key is not None else set()
    is_readonly = draft.status(section, row) == "removed"
    form = _Form(draft, data, original, keys, options, is_readonly)
    return form.children(fmt.read(data), old, ())


def row_diff(draft: TableDraft, section: str, old: bytes, new: bytes) -> list[dict]:
    """The fields that differ between two versions of a row: path, old and new text (None where it is missing)."""
    fmt = draft.format(section)
    strings = draft.strings
    before = {path: _shown(node, old, strings) for path, node in leaves(fmt.read(old)) if not node.is_derived}
    after = {path: _shown(node, new, strings) for path, node in leaves(fmt.read(new)) if not node.is_derived}
    differing = [path for path in dict.fromkeys((*before, *after)) if before.get(path) != after.get(path)]
    return [{"field": ".".join(path), "old": before.get(path), "new": after.get(path)} for path in differing[:_DIFF_LIMIT]]


def _shown(node: Node, data: bytes, strings: Sequence[str]) -> str:
    text = value_text(node, data)
    return strings[int(text)] if node.is_text_ref and int(text) < len(strings) else text


class _Form:
    def __init__(
        self, draft: TableDraft, data: bytes, original: bytes | None, keys: set[Path], options: FormOptions, is_readonly: bool
    ) -> None:
        self._draft = draft
        self._data = data
        self._original = original
        self._keys = keys
        self._options = options
        self._is_readonly = is_readonly
        self._strings = draft.strings

    def children(self, node: Node, old: Node | None, path: Path) -> list[dict]:
        shown = node.children
        if node.is_list and path not in self._options.open_lists:
            shown = shown[:LIST_LIMIT]
        return [
            self._node(child, node, old.child(child.name) if old is not None else None, (*path, child.name))
            for child in shown
            if self._options.show_unknown or not child.is_unknown
        ]

    def _node(self, node: Node, parent: Node, old: Node | None, path: Path) -> dict:
        is_changed = self._original is not None and self._is_changed(node, old)
        form: dict = {"path": list(path), "name": node.name, "type": node.type_name, "notes": node.notes, "changed": is_changed}
        if node.is_unknown:
            form["unknown"] = True
        if node.is_list or node.is_structure:
            form["kind"] = "list" if node.is_list else "group"
            form["fields"] = self.children(node, old, path)
            if node.is_list:
                form["total"] = len(node.children)
                form["can_resize"] = not self._is_locked(node) and self._draft.table.can_resize and can_resize(parent, node)
            return form
        text = value_text(node, self._data)
        form["kind"] = _kind(node)
        form["value"] = text
        form["readonly"] = node.is_derived or self._is_locked(node)
        if path in self._keys:
            form["key"] = True
        if old is not None and is_changed and self._original is not None:
            form["original"] = _shown(old, self._original, self._draft.original.strings)
        if node.is_text_ref and int(text) < len(self._strings):
            form.update(kind="text", value=self._strings[int(text)], text_ref=True)
        elif node.type_name in NUMBER_SIZES:
            limits = number_range(node.type_name)
            if limits is not None:
                # As text: a page number holds 53 bits.
                form["min"], form["max"] = str(limits[0]), str(limits[1])
            link = link_at(self._draft.table.name, parent, node, path, self._data)
            # A pair shows its link once, on its first field.
            if link is not None and link.paths[0] == path:
                form["link"] = link_form(link)
            names = names_of(self._draft.table.name, field_name(path), self._draft.table.layout)
            if names:
                form["options"] = [[str(value), name] for value, name in names.items()]
        return form

    def _is_locked(self, node: Node) -> bool:
        return self._is_readonly or (node.is_unknown and not self._options.can_edit_unknown)

    def _is_changed(self, node: Node, old: Node | None) -> bool:
        if old is None:
            return True
        assert self._original is not None
        return self._data[node.start : node.end] != self._original[old.start : old.end]


def link_form(link: RowLink) -> dict:
    target = link.target
    return {"kind": target.kind, "file": target.file, "value": str(link.value), "name": target.name(link.value) if link.value > 0 else ""}


def _kind(node: Node) -> str:
    if is_string(node) or node.type_name in ("char", "char16"):
        return "text"
    return "number" if node.type_name in NUMBER_SIZES else "hex"
