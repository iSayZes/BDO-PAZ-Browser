"use strict";

import { t } from "../core/i18n.js";
import { element } from "../core/dom.js";
import { iconElement } from "../core/icons.js";
import { edit, shownValue } from "./edit-tab.js";

// The form of one row. Every change goes to the backend at once, which checks
// it and answers the whole row again, so counts and copies of a key follow.
const OPEN_DEPTH = 3;
const LONG_TEXT = 60;
let _seq = 0;
// Fields shown in full or folded by hand, by path.
let _openLists = new Map();
let _folded = new Map();
// Path -> {text, value} of the last refused or doubtful input.
let _notes = new Map();

const pathKey = (path) => path.join("/");

function smallButton(icon, label, onClick) {
  const button = element("button", "edit-small icon-button");
  button.title = label;
  button.setAttribute("aria-label", label);
  button.append(iconElement(icon));
  button.addEventListener("click", onClick);
  return button;
}

export const editFormMethods = {
  // A refused value is gone once the table is read again.
  _clearEditNotes() {
    _notes = new Map();
  },

  async _loadEditRow(id) {
    if (id !== edit.row) {
      _openLists = new Map();
      _folded = new Map();
      _notes = new Map();
    }
    edit.row = id;
    this._selectEditRow(id);
    const seq = ++_seq;
    const answer = await window.pywebview.api.get_edit_row(edit.path, edit.section, id, [..._openLists.values()]);
    if (seq === _seq) this._showEditRow(answer);
  },

  async _editRow(operation, args = {}) {
    const seq = ++_seq;
    const key = args.path ? pathKey(args.path) : "";
    const answer = await window.pywebview.api.edit_row(
      edit.path, edit.section, edit.row, operation, args, [..._openLists.values()],
    );
    if (seq !== _seq) return;
    _notes.delete(key);
    if (answer.error) {
      _notes.set(key, { text: answer.error, value: args.value });
      this._loadEditRow(edit.row);
      return;
    }
    if (answer.missing) _notes.set(key, { text: answer.missing });
    this._showEditCounts(answer);
    const isSameRow = answer.row?.id === edit.row;
    if (answer.row) {
      edit.row = answer.row.id;
      this._showEditRow(answer);
    } else {
      edit.row = null;
      document.getElementById("edit-form")?.replaceChildren(element("div", "placeholder", t("edit.pickRow")));
    }
    if (isSameRow) this._updateEditRow(answer.row);
    else await this._loadEditRows();
    if (answer.row) this._selectEditRow(answer.row.id);
  },

  _showEditRow(answer) {
    const form = document.getElementById("edit-form");
    if (!form) return;
    if (answer.error) {
      form.replaceChildren(element("div", "error", answer.error));
      return;
    }
    const scroll = form.scrollTop;
    const focused = form.contains(document.activeElement) ? document.activeElement.dataset.path : null;
    const isRemoved = answer.row.status === "removed";
    form.replaceChildren(this._editRowHeader(answer));
    const note = _notes.get("");
    if (note) form.append(element("div", "edit-field-note", note.text));
    const fields = element("div", "edit-fields");
    fields.classList.toggle("removed", isRemoved);
    for (const field of answer.fields) fields.append(this._editField(field, 0));
    form.append(fields);
    form.scrollTop = scroll;
    if (focused) form.querySelector(`[data-path="${CSS.escape(focused)}"]`)?.focus();
  },

  _editRowHeader({ row, is_unsaved: isUnsaved }) {
    const header = element("div", "edit-row-header");
    header.append(element("h2", "", row.name ? `${row.key}  ${row.name}` : row.key));
    if (row.status) header.append(element("span", `edit-badge ${row.status}`, t(`edit.status_${row.status}`)));
    const tools = element("div", "edit-row-tools");
    const canAdd = edit.state.sections.find((section) => section.name === edit.section)?.can_add;
    const add = (label, onClick) => {
      const button = element("button", "", label);
      button.addEventListener("click", onClick);
      tools.append(button);
    };
    if (edit.state.has_uses) add(t("edit.uses"), () => this.showKeyUses());
    if (row.status !== "removed" && canAdd) {
      add(t("edit.duplicateRow"), () => this._editRow("duplicate_row"));
      add(t("edit.removeRow"), () => this._editRow("remove_row"));
    }
    if (isUnsaved) add(t("edit.undoRow"), () => this._editRow("undo_row"));
    if ((row.status === "changed" || row.status === "removed") && !edit.state.is_text) add(t("edit.restoreRow"), () => this._editRow("restore_row"));
    header.append(tools);
    return header;
  },

  _editField(field, depth) {
    return field.kind === "group" || field.kind === "list" ? this._editGroup(field, depth) : this._editValue(field);
  },

  _editGroup(field, depth) {
    const key = pathKey(field.path);
    const group = element("details", "edit-group");
    group.open = _folded.has(key) ? !_folded.get(key) : depth < OPEN_DEPTH;
    group.addEventListener("toggle", () => _folded.set(key, !group.open));
    const title = element("summary");
    title.title = field.notes ?? "";
    title.append(element("span", "edit-name", field.name));
    if (field.kind === "list") title.append(element("span", "edit-count", `(${field.total.toLocaleString()})`));
    if (field.changed) title.append(this._restoreFieldButton(field));
    if (field.can_resize) title.append(smallButton("add", t("edit.addItem"), (event) => {
      event.preventDefault();
      this._editRow("add_item", { path: field.path });
    }));
    group.append(title);
    const note = _notes.get(key);
    if (note) group.append(element("div", "edit-field-note", note.text));
    field.fields.forEach((child, index) => {
      const item = this._editField(child, depth + 1);
      if (field.can_resize) {
        const remove = smallButton("delete", t("edit.removeItem"), (event) => {
          event.preventDefault();
          this._editRow("remove_item", { path: field.path, index });
        });
        (item.querySelector(":scope > summary, :scope > .edit-value-tools") ?? item).append(remove);
      }
      group.append(item);
    });
    if (field.kind === "list" && field.fields.length < field.total && !_openLists.has(key)) {
      const more = element("button", "edit-more", t("edit.showAll", { count: field.total.toLocaleString() }));
      more.addEventListener("click", () => {
        _openLists.set(key, field.path);
        this._loadEditRow(edit.row);
      });
      group.append(more);
    }
    return group;
  },

  _editValue(field) {
    const key = pathKey(field.path);
    const note = _notes.get(key);
    const row = element("div", "edit-field");
    row.classList.toggle("changed", field.changed);
    const name = element("label", "edit-name", field.name);
    name.title = [field.type, field.notes].filter(Boolean).join("\n");
    const input = element(field.kind === "text" && (field.value.length > LONG_TEXT || field.value.includes("\n")) ? "textarea" : "input", "edit-input");
    if (input.tagName === "INPUT") input.type = "text";
    else input.rows = 3;
    input.spellcheck = false;
    input.value = note?.value ?? field.value;
    input.readOnly = field.readonly;
    input.dataset.path = key;
    input.id = `edit-field-${key}`;
    name.htmlFor = input.id;
    if (field.min !== undefined) input.title = `${field.min} – ${field.max}`;
    if (field.kind !== "text") input.classList.add("mono");
    input.addEventListener("change", () => {
      const operation = field.text_ref ? "set_text" : "set";
      this._editRow(operation, { path: field.path, value: input.value });
    });
    const tools = element("div", "edit-value-tools");
    if (field.options) tools.append(this._enumSelect(field));
    if (field.link) this._addLinkTools(tools, field);
    if (field.key) tools.append(element("span", "edit-hint", t("edit.key")));
    if (field.changed && field.original !== undefined) {
      const original = element("span", "edit-original", t("edit.was", { value: shownValue(field.original) }));
      original.title = field.original;
      tools.append(original);
    }
    if (field.changed && !field.readonly) tools.append(this._restoreFieldButton(field));
    row.append(name, input, tools);
    if (note) {
      const text = element("div", "edit-field-note", note.text);
      text.setAttribute("role", "alert");
      row.append(text);
    }
    return row;
  },

  // The named values of a number, next to its input. The input stays, since a
  // client can use a value the list does not name.
  _enumSelect(field) {
    const select = element("select", "edit-enum");
    select.setAttribute("aria-label", field.name);
    select.disabled = field.readonly;
    if (!field.options.some(([value]) => value === field.value)) select.append(new Option("-", field.value));
    for (const [value, name] of field.options) select.append(new Option(`${value}  ${name}`, value));
    select.value = field.value;
    select.addEventListener("change", () => this._editRow("set", { path: field.path, value: select.value }));
    return select;
  },

  _addLinkTools(tools, field) {
    if (field.link.name) {
      const name = element("span", "edit-link-name", field.link.name);
      name.title = `${field.link.name} (${field.link.file})`;
      tools.append(name);
    }
    if (!field.readonly) {
      tools.append(smallButton("search", t("edit.pick"), async () => {
        const value = await this.pickLink(field.link);
        if (value !== null) this._editRow("set_link", { path: field.path, value });
      }));
    }
    tools.append(smallButton("external", t("edit.goTo", { file: field.link.file }), async () => {
      const found = await window.pywebview.api.find_link_row(field.link.kind, field.link.value);
      if (found.error) this.setStatus({ message: found.error });
      else this._openEditRow(found);
    }));
  },

  _restoreFieldButton(field) {
    return smallButton("history", t("edit.restoreField"), (event) => {
      event.preventDefault();
      this._editRow("restore_field", { path: field.path });
    });
  },
};
