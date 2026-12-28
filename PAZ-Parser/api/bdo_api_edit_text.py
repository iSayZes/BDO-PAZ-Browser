"""LOC texts in the Edit tab: the names on a table's rows, and the tab of the LOC file itself."""

from __future__ import annotations

from _common.layout.texts import row_texts
from _common.layout.values import ValueProblem
from _common.loc import LocKey
from table_edit.draft import RowId, TableDraft
from table_edit.text_draft import ALL_TEXTS, TextDraft, key_of, row_id, text_form, text_label, text_rows, text_sections
from ui_text import ui_text

from .bdo_api_helpers import _DISK_VIRTUAL_PREFIX
from .bdo_api_writer import WriterMixin

# First part of the path of a text field in a table's row form.
TEXT_GROUP = "@text"
_ROWS_PER_PAGE = 200
_MAX_REVIEW_ROWS = 300


class TextEditMixin(WriterMixin):
    def _loc_name(self, path: str) -> str | None:
        """The LOC file at the tree path `path`, or None for any other file."""
        name = path.removeprefix(f"{_DISK_VIRTUAL_PREFIX}/")
        return name if name != path and name in self._disk_companions else None

    def _text_draft(self) -> TextDraft | None:
        """The draft of the loaded LOC file, or None without one."""
        name = self._loc_file_name()
        return self._session().text_draft(name) if name is not None else None

    def _loaded_text_draft(self) -> TextDraft:
        draft = self._text_draft()
        if draft is None:
            raise ValueProblem("noRow")
        return draft

    # ── The LOC file's own tab ───────────────────────────────────────────────

    def _text_state(self) -> dict:
        sections = text_sections(_type_name)
        return {
            "sections": [{**section, "label": section["label"] or ui_text("edit.allTexts")} for section in sections],
            "can_resize": True, "has_uses": False, "show_unknown": False, "edit_unknown": False, "is_text": True,
        }

    def _text_page(self, section: str, query: str, changed_only: bool, offset: int) -> dict:
        rows, total = text_rows(self._loaded_text_draft(), section, query, changed_only, offset, _ROWS_PER_PAGE)
        return {"rows": rows, "total": total}

    def _text_row(self, row: RowId) -> dict:
        draft, key = self._loaded_text_draft(), key_of(row)
        return {"row": text_label(draft, key), "fields": text_form(draft, key), "is_unsaved": key in draft.changes}

    def _edit_text_row(self, row: RowId, operation: str, args: dict) -> dict:
        self._change_text(key_of(row), operation, args)
        return self._text_row(row)

    # ── Texts on a table's row ───────────────────────────────────────────────

    def _row_text_keys(self, draft: TableDraft, section: str, row: RowId) -> dict[str, LocKey]:
        """Field name -> LOC key of the texts a table's row has; empty without a loaded LOC file."""
        if self._loc_file_name() is None or section != draft.table.row_sections[0].name:
            return {}
        key = draft.row_key(section, row)
        return {text.name: text.key for text in row_texts(draft.table.name, key[0])} if key is not None else {}

    def _row_text_fields(self, draft: TableDraft, section: str, row: RowId) -> list[dict]:
        """The texts as a group of fields, to show above the row's own."""
        keys = self._row_text_keys(draft, section, row)
        texts = self._text_draft()
        if not keys or texts is None:
            return []
        is_readonly = draft.status(section, row) == "removed"
        fields = [texts.form(name, key, [TEXT_GROUP, row_id(key)], is_readonly=is_readonly) for name, key in keys.items()]
        return [{
            "path": [TEXT_GROUP], "name": ui_text("edit.texts", file=self._loc_file_name()), "type": "", "notes": ui_text("edit.textsHint"),
            "kind": "group", "fields": fields, "changed": False,
        }]

    def _has_unsaved_text(self, draft: TableDraft, section: str, row: RowId) -> bool:
        texts = self._text_draft()
        return texts is not None and any(key in texts.changes for key in self._row_text_keys(draft, section, row).values())

    def _undo_row_texts(self, draft: TableDraft, section: str, row: RowId) -> None:
        texts = self._text_draft()
        if texts is not None:
            texts.undo(self._row_text_keys(draft, section, row).values())

    def _change_text(self, key: LocKey, operation: str, args: dict) -> None:
        texts = self._loaded_text_draft()
        if operation == "set":
            texts.set(key, str(args["value"]))
        elif operation in ("restore_field", "restore_row"):
            texts.restore(key)
        elif operation == "undo_row":
            texts.undo([key])
        else:
            raise ValueError(f"no operation {operation!r} on a text")

    # ── Review ───────────────────────────────────────────────────────────────

    def _text_changes(self, name: str, draft: TextDraft) -> dict:
        rows = [
            {
                "id": row_id(key), "key": " / ".join(map(str, key)), "name": _type_name(key[0]), "section": ALL_TEXTS, "status": "changed",
                "fields": [{"field": "text", "old": change.old, "new": change.new}],
            }
            for key, change in sorted(draft.changes.items())[:_MAX_REVIEW_ROWS]
        ]
        return {"path": f"{_DISK_VIRTUAL_PREFIX}/{name}", "name": name, "count": draft.change_count, "rows": rows}


def _type_name(str_type: int) -> str:
    """What the game keeps under a LOC type, or '' for a type without a known use."""
    key = f"loc.types.{str_type}"
    name = ui_text(key)
    # ui_text() reads an unknown key as the key itself.
    return "" if name == key else name
