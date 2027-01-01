"""The Edit tab: rows and forms of a table, the changes to it, and Apply."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from _common.layout.links import TARGETS, target_of
from _common.layout.values import ValueProblem
from paz.writer import ApplyReport, Changes
from table_edit.draft import RowId, TableDraft
from table_edit.row_form import FormOptions, row_diff, row_form
from table_edit.row_link import row_link
from table_edit.row_list import find_key, row_label, row_page
from table_edit.session import EditSession
from table_edit.text_draft import key_of
from table_edit.usage import find_usage
from ui_text import ui_text

from .bdo_api_helpers import _norm
from .bdo_api_edit_text import TEXT_GROUP, TextEditMixin
from .bdo_api_writer import problem_text
from .bdo_config import (
    EDIT_UNKNOWN_FIELDS_KEY,
    SHOW_UNKNOWN_FIELDS_KEY,
    edit_unknown_fields_setting,
    load_config,
    save_config,
    show_unknown_fields_setting,
)

_ROWS_PER_PAGE = 200
_MAX_USES = 200
# Changed rows listed per file in the review.
_MAX_REVIEW_ROWS = 300
_TABLE_FOLDER = "gamecommondata/binary"

# Changes one row: (draft, section, row, args) -> the row to show next, None for "gone".
_Operation = Callable[[TableDraft, str, RowId, dict], RowId | None]


def _path(args: dict) -> tuple[str, ...]:
    return tuple(str(part) for part in args.get("path", ()))


def _keep(change: Callable[[TableDraft, str, RowId, dict], object]) -> _Operation:
    def run(draft: TableDraft, section: str, row: RowId, args: dict) -> RowId | None:
        change(draft, section, row, args)
        return row

    return run


def _undo_row(draft: TableDraft, section: str, row: RowId, _args: dict) -> RowId | None:
    draft.undo_row(section, row)
    return None if row.startswith("+") else row


def _remove_row(draft: TableDraft, section: str, row: RowId, _args: dict) -> RowId | None:
    draft.remove_row(section, row)
    return None if row.startswith("+") else row


def _set_link(draft: TableDraft, section: str, row: RowId, args: dict) -> None:
    link = row_link(draft, section, row, _path(args))
    if link is None:
        raise ValueProblem("notEditable", field=".".join(_path(args)))
    draft.set_values(section, row, link.values_for(int(args["value"])))


_OPERATIONS: dict[str, _Operation] = {
    "set": _keep(lambda draft, section, row, args: draft.set_value(section, row, _path(args), str(args["value"]))),
    "set_link": _keep(_set_link),
    "set_text": _keep(lambda draft, section, row, args: draft.set_text(section, row, _path(args), str(args["value"]))),
    "add_item": _keep(lambda draft, section, row, args: draft.add_item(section, row, _path(args))),
    "remove_item": _keep(lambda draft, section, row, args: draft.remove_item(section, row, _path(args), int(args["index"]))),
    "restore_field": _keep(lambda draft, section, row, args: draft.restore_field(section, row, _path(args))),
    "restore_row": lambda draft, section, row, args: draft.restore_row(section, row),
    "duplicate_row": lambda draft, section, row, args: draft.duplicate_row(section, row),
    "remove_row": _remove_row,
    "undo_row": _undo_row,
}


class EditMixin(TextEditMixin):
    def _can_edit(self, path: str) -> bool:
        if self._loc_name(path) is not None:
            return True
        return EditSession.can_edit(self._shown_path(_norm(path)))

    def _draft(self, path: str) -> TableDraft:
        return self._session().draft(self._shown_path(_norm(path)))

    def _answer(self, answer: Callable[[], dict]) -> dict:
        """Run a call of the page under the lock; a refused value becomes {"error"}."""
        self._mark_activity()
        self._wait_for_folder_text()
        with self._edit_lock:
            try:
                return answer()
            except ValueProblem as ex:
                return {"error": problem_text(ex)}

    # ── Rows ─────────────────────────────────────────────────────────────────

    def get_edit_state(self, path: str) -> dict:
        """What the Edit tab shows around the rows: the table's lists, the settings and the change counts."""

        def answer() -> dict:
            if self._loc_name(path) is not None:
                return {**self._text_state(), **self._change_counts()}
            draft = self._draft(path)
            table = draft.table
            cfg = load_config()
            return {
                "sections": [
                    {"name": section.name, "count": len(section.spans), "can_add": table.can_resize and section.can_add_rows}
                    for section in table.row_sections
                ],
                "can_resize": table.can_resize,
                "has_uses": target_of(table.name) is not None,
                "show_unknown": show_unknown_fields_setting(cfg),
                "edit_unknown": edit_unknown_fields_setting(cfg),
                **self._change_counts(),
            }

        return self._answer(answer)

    def get_edit_rows(self, path: str, section: str, query: str = "", changed_only: bool = False, offset: int = 0) -> dict:
        def answer() -> dict:
            if self._loc_name(path) is not None:
                return self._text_page(section, str(query), changed_only is True, max(0, int(offset)))
            page = row_page(self._draft(path), section, str(query), changed_only is True, max(0, int(offset)), _ROWS_PER_PAGE)
            return {"rows": page.rows, "total": page.total}

        return self._answer(answer)

    def get_edit_row(self, path: str, section: str, row: RowId, open_lists: list[list[str]] | None = None) -> dict:
        if self._loc_name(path) is not None:
            return self._answer(lambda: self._text_row(row))
        return self._answer(lambda: self._row_answer(self._draft(path), section, row, open_lists))

    def edit_row(
        self, path: str, section: str, row: RowId, operation: str, args: dict | None = None, open_lists: list[list[str]] | None = None
    ) -> dict:
        """Change one row of the draft; answers the row to show, None when it is gone, or why it was refused."""

        def answer() -> dict:
            if self._loc_name(path) is not None:
                return {**self._edit_text_row(row, operation, args or {}), **self._change_counts()}
            draft = self._draft(path)
            field = _path(args or {})
            if field[:1] == (TEXT_GROUP,):
                self._change_text(key_of(field[1]), operation, args or {})
                return {**self._row_answer(draft, section, row, open_lists), **self._change_counts()}
            if operation == "undo_row":
                self._undo_row_texts(draft, section, row)
            shown = _OPERATIONS[operation](draft, section, row, args or {})
            counts = self._change_counts()
            if shown is None:
                return {"row": None, **counts}
            answer = self._row_answer(draft, section, shown, open_lists)
            if operation in ("set", "set_link"):
                answer["missing"] = self._missing_link(draft, section, shown, field)
            return {**answer, **counts}

        return self._answer(answer)

    def _row_answer(self, draft: TableDraft, section: str, row: RowId, open_lists: list[list[str]] | None) -> dict:
        cfg = load_config()
        can_edit_unknown = edit_unknown_fields_setting(cfg)
        options = FormOptions(
            show_unknown=can_edit_unknown or show_unknown_fields_setting(cfg),
            can_edit_unknown=can_edit_unknown,
            open_lists=frozenset(tuple(path) for path in open_lists or ()),
        )
        return {
            "row": row_label(draft, section, row),
            "fields": self._row_text_fields(draft, section, row) + row_form(draft, section, row, options),
            "is_unsaved": any(row == changed for changed, _old, _new in draft.unsaved(section))
            or self._has_unsaved_text(draft, section, row),
        }

    def set_edit_unknown_fields(self, is_on: bool) -> None:
        """The unlock of the `unknown_*` fields, which also shows them."""
        save_config({EDIT_UNKNOWN_FIELDS_KEY: is_on is True, **({SHOW_UNKNOWN_FIELDS_KEY: True} if is_on is True else {})})

    # ── Changes ──────────────────────────────────────────────────────────────

    def _change_counts(self) -> dict:
        session = self._session()
        unsaved = [*session.unsaved().values(), *session.unsaved_texts().values()]
        return {"changes": sum(draft.change_count for draft in unsaved), "files": len(unsaved)}

    def get_edit_changes(self) -> dict:
        """Every unsaved change as old and new value, for the review."""

        def answer() -> dict:
            session = self._session()
            files = [self._file_changes(path, draft) for path, draft in session.unsaved().items()]
            return {"files": files + [self._text_changes(name, draft) for name, draft in session.unsaved_texts().items()]}

        return self._answer(answer)

    def _file_changes(self, path: str, draft: TableDraft) -> dict:
        rows: list[dict] = []
        for section in draft.table.row_sections:
            for row, old, new in draft.unsaved(section.name):
                if len(rows) == _MAX_REVIEW_ROWS:
                    break
                status = "added" if old is None else "removed" if new is None else "changed"
                fields = row_diff(draft, section.name, old, new) if old is not None and new is not None else []
                rows.append({**row_label(draft, section.name, row), "section": section.name, "status": status, "fields": fields})
        return {"path": path, "name": Path(path).name, "count": draft.change_count, "rows": rows}

    def discard_edits(self, path: str | None = None) -> dict:
        def answer() -> dict:
            self._session().discard(self._shown_path(_norm(path)) if path else None)
            return self._change_counts()

        return self._answer(answer)

    def apply_edits(self, allow_live: bool = False) -> dict:
        """Write every unsaved change into the client."""

        def apply(paz: Path) -> ApplyReport:
            session = self._session()
            texts = {name: draft.to_write() for name, draft in session.unsaved_texts().items()}
            return self._apply(paz, Changes(write=session.files_to_write(), texts=texts), allow_live)

        return self._write(apply)

    # ── Links ────────────────────────────────────────────────────────────────

    def _table_path(self, file: str) -> str | None:
        """The path the tree shows the table named `file` under, or None when the client lacks it."""
        entry = self.get_entry(f"{_TABLE_FOLDER}/{file}")
        return None if entry is None else self._shown_path(_norm(entry.internal_path))

    def _link_draft(self, kind: str) -> tuple[str, TableDraft]:
        file = TARGETS[kind].file
        path = self._table_path(file)
        if path is None:
            raise ValueProblem("noTable", name=file)
        return path, self._session().draft(path)

    def get_link_rows(self, kind: str, query: str = "") -> dict:
        """Rows of a link's table for the picker."""

        def answer() -> dict:
            _path, draft = self._link_draft(kind)
            section = draft.table.row_sections[0].name
            page = row_page(draft, section, str(query), False, 0, _ROWS_PER_PAGE)
            rows = [{**row, "value": str(key[0])} for row in page.rows if (key := draft.row_key(section, row["id"])) is not None]
            return {"rows": rows, "total": page.total}

        return self._answer(answer)

    def find_link_row(self, kind: str, value: str) -> dict:
        """Where the row a link points to is: {"path", "section", "row"}, or {"error"}."""

        def answer() -> dict:
            path, draft = self._link_draft(kind)
            found = find_key(draft, int(value))
            if found is None:
                return {"error": ui_text("editor.noLinkRow", value=value, file=TARGETS[kind].file)}
            return {"path": self._stored_path(path), "section": found[0], "row": found[1]}

        return self._answer(answer)

    def find_key_uses(self, path: str, section: str, row: RowId) -> dict:
        """The rows of other tables that hold this row's key."""

        def answer() -> dict:
            draft = self._draft(path)
            target = target_of(draft.table.name)
            key = draft.row_key(section, row)
            if target is None or key is None:
                raise ValueProblem("noUses")
            uses, is_cut = find_usage(target.kind, key[0], self._table_path, self._session().open_table, _MAX_USES)
            return {
                "value": str(key[0]),
                "is_cut": is_cut,
                "uses": [
                    {"path": self._stored_path(use.path), "file": Path(use.path).name, "section": use.section, "row": str(use.row), "field": use.field}
                    for use in uses
                ],
            }

        return self._answer(answer)

    def _missing_link(self, draft: TableDraft, section: str, row: RowId, path: tuple[str, ...]) -> str | None:
        """A warning when the new value names no row of the table the field links to.

        The LOC can hold a name for an ID that has no row, so only the table counts.
        """
        link = row_link(draft, section, row, path)
        if link is None or link.value <= 0:
            return None
        file = link.target.file
        target = self._table_path(file)
        if target is None:
            return None
        table = self._session().draft(target)
        if table.key(table.table.row_sections[0].name) is None or find_key(table, link.value) is not None:
            return None
        shown = "/".join(value for _path, value in link.values_for(link.value))
        return ui_text("editor.noLinkRow", value=shown, file=file)
