"""Unsaved changes to the texts of a LOC file, and its rows for the Edit tab."""
from __future__ import annotations

from collections import Counter
from collections.abc import Callable, Collection, Iterable, Mapping
from dataclasses import dataclass

from _common.loc import LocKey, loc_stored, loc_texts
from _common.layout.values import ValueProblem
from paz.writer.text_edits import SavedText

# The section that lists the texts of every type.
ALL_TEXTS = "all"
_TEXT_FIELD = "text"
_ID_FIELDS = ("str_type", "str_id1", "str_id2", "str_id3", "str_id4")
_NAME_LENGTH = 80


@dataclass(frozen=True)
class TextChange:
    old: str | None
    # None takes a text away the client came without.
    new: str | None


class TextDraft:
    """The changes to one LOC file. Reads the installed LOC, so only the draft of that file can be edited."""

    def __init__(self, saved: Mapping[LocKey, SavedText]) -> None:
        # The edits already written into the client.
        self._saved = saved
        self._changes: dict[LocKey, TextChange] = {}

    @property
    def change_count(self) -> int:
        return len(self._changes)

    @property
    def changes(self) -> Mapping[LocKey, TextChange]:
        return self._changes

    def edited_keys(self) -> list[LocKey]:
        """Every key whose text is not the original, changed here or by an earlier write."""
        return sorted(key for key in {*self._changes, *self._saved} if self.is_changed(key))

    def text(self, key: LocKey) -> str | None:
        change = self._changes.get(key)
        return change.new if change is not None else loc_stored(key)

    def original(self, key: LocKey) -> str | None:
        saved = self._saved.get(key)
        return saved.original if saved is not None else loc_stored(key)

    def is_changed(self, key: LocKey) -> bool:
        return self.text(key) != self.original(key)

    def set(self, key: LocKey, text: str) -> None:
        client = loc_stored(key)
        if text == (client or ""):
            self._changes.pop(key, None)
        else:
            self._changes[key] = TextChange(client, text)

    def restore(self, key: LocKey) -> None:
        self._changes.pop(key, None)
        if key in self._saved:
            self._changes[key] = TextChange(loc_stored(key), self._saved[key].original)

    def undo(self, keys: Iterable[LocKey]) -> None:
        for key in keys:
            self._changes.pop(key, None)

    def to_write(self) -> dict[LocKey, str | None]:
        """The new texts by key, None where the original comes back."""
        return {
            key: None if key in self._saved and change.new == self._saved[key].original else change.new
            for key, change in self._changes.items()
        }

    def form(self, name: str, key: LocKey, path: list[str], *, is_readonly: bool = False) -> dict:
        """The text of `key` as a field of the page's form."""
        original = self.original(key)
        is_changed = self.is_changed(key)
        form = {
            "path": path, "name": name, "type": f"LOC {row_id(key)}", "notes": "", "kind": "text",
            "value": self.text(key) or "", "readonly": is_readonly, "changed": is_changed,
        }
        return {**form, "original": original or ""} if is_changed else form


def row_id(key: LocKey) -> str:
    return "-".join(map(str, key))


def key_of(row: str) -> LocKey:
    """The key of a row ID. Raises ValueProblem when it is none."""
    try:
        str_type, id1, id2, id3, id4 = map(int, row.split("-"))
    except ValueError as ex:
        raise ValueProblem("noRow") from ex
    return str_type, id1, id2, id3, id4


def text_sections(type_name: Callable[[int], str]) -> list[dict]:
    """All texts, then one section per type."""
    counts = Counter(key[0] for key in loc_texts())
    sections = [{"name": ALL_TEXTS, "label": "", "count": counts.total()}]
    sections += [{"name": str(kind), "label": f"{kind}  {type_name(kind)}".rstrip(), "count": counts[kind]} for kind in sorted(counts)]
    return [{**section, "can_add": False} for section in sections]


def text_rows(draft: TextDraft, section: str, query: str, changed_only: bool, offset: int, limit: int) -> tuple[list[dict], int]:
    """A page of texts whose ID is `query` or whose text holds it, and how many there are."""
    keys: Collection[LocKey] = draft.edited_keys() if changed_only else loc_texts().keys()
    if section != ALL_TEXTS:
        kind = int(section)
        keys = [key for key in keys if key[0] == kind]
    query = query.strip()
    found = _matching(draft, keys, query) if query else list(keys)
    if not query:
        found.sort()
    return [text_label(draft, key) for key in found[offset : offset + limit]], len(found)


def _matching(draft: TextDraft, keys: Iterable[LocKey], query: str) -> list[LocKey]:
    wanted_id = int(query) if query.isdecimal() else None
    folded = query.lower()
    texts, changes = loc_texts(), draft.changes
    by_id: list[LocKey] = []
    by_text: list[LocKey] = []
    for key in keys:
        if wanted_id is not None and key[1] == wanted_id:
            by_id.append(key)
        elif folded in ((draft.text(key) or "") if key in changes else texts.get(key, "")).lower():
            by_text.append(key)
    return sorted(by_id) + sorted(by_text)


def text_label(draft: TextDraft, key: LocKey) -> dict:
    return {
        "id": row_id(key),
        "key": " / ".join(map(str, key)),
        "name": " ".join((draft.text(key) or "").split())[:_NAME_LENGTH],
        "status": "changed" if draft.is_changed(key) else "",
    }


def text_form(draft: TextDraft, key: LocKey) -> list[dict]:
    """The key's parts, which cannot be changed, and the text."""
    parts = [
        {"path": [name], "name": name, "type": "", "notes": "", "kind": "number", "value": str(part), "readonly": True, "changed": False}
        for name, part in zip(_ID_FIELDS, key, strict=True)
    ]
    return [*parts, draft.form(_TEXT_FIELD, key, [_TEXT_FIELD])]
