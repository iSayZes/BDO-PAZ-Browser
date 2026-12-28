"use strict";

import { t } from "../core/i18n.js";
import { element } from "../core/dom.js";
import { iconElement } from "../core/icons.js";

// The Edit tab of a table: its toolbar and the state edit-rows.js and
// edit-form.js share. The backend holds the drafts (api/bdo_api_edit.py), so
// leaving the tab or the file keeps the changes.
export const edit = {
  path: null,
  section: null,
  // {sections, can_resize, show_unknown, edit_unknown, changes, files} of get_edit_state().
  state: null,
  row: null,
  // Bumped per opened table, so late answers are dropped.
  seq: 0,
  // {path, section, row} a link jumps to, used by the next open.
  target: null,
};

const FILTER_DELAY_MS = 250;
let _filterTimer = null;

// A value in a sentence or a list, where an empty text would show as nothing.
export function shownValue(value) {
  return value === "" ? '""' : value;
}

function checkbox(label, isOn, onChange, hint) {
  const row = element("label", "edit-check");
  const input = element("input");
  input.type = "checkbox";
  input.checked = isOn;
  input.addEventListener("change", () => onChange(input.checked));
  row.append(input, element("span", "", label));
  if (hint) row.title = hint;
  return row;
}

function toolButton(icon, label, onClick, className = "") {
  const button = element("button", `with-icon ${className}`.trim());
  button.append(iconElement(icon), element("span", "", label));
  button.addEventListener("click", onClick);
  return button;
}

export const editTabMethods = {
  // The tab button shows for a table whose layout is known (`can_edit`).
  _setEditTab(canEdit) {
    document.querySelector('#preview-tabs [data-tab="edit"]').hidden = !canEdit;
  },

  async _openEditTab(content) {
    const seq = ++edit.seq;
    const path = this._selectedPath;
    content.replaceChildren(element("div", "placeholder edit-message", t("preview.loading")));
    if (!(await this._confirmEditWarning())) {
      if (seq === edit.seq && this._activeTab === "edit") this.switchTab("hex", { isSaved: false });
      return;
    }
    const state = await window.pywebview.api.get_edit_state(path);
    if (seq !== edit.seq || this._activeTab !== "edit") return;
    if (state.error || state.sections.length === 0) {
      content.replaceChildren(element("div", "placeholder edit-message", state.error ?? t("edit.noRows")));
      return;
    }
    const target = edit.target?.path === path ? edit.target : null;
    edit.target = null;
    Object.assign(edit, { path, state, section: target?.section ?? state.sections[0].name, row: target?.row ?? null });
    this._clearEditNotes();
    this._buildEditTab(content);
    this._showEditCounts(state);
    this._loadEditRows();
    if (edit.row) this._loadEditRow(edit.row);
  },

  _buildEditTab(content) {
    const tab = element("div", "edit-tab");
    const bar = element("div", "edit-bar");
    const search = element("label", "input-box edit-search");
    const input = element("input");
    input.id = "edit-search";
    input.type = "text";
    input.autocomplete = "off";
    input.spellcheck = false;
    input.placeholder = t("edit.search");
    input.setAttribute("aria-label", t("edit.search"));
    input.addEventListener("input", () => {
      clearTimeout(_filterTimer);
      _filterTimer = setTimeout(() => this._loadEditRows(), FILTER_DELAY_MS);
    });
    search.append(iconElement("search"), input);
    bar.append(search);
    if (edit.state.sections.length > 1) bar.append(this._editSectionSelect());
    const changedOnly = checkbox(t("edit.changedOnly"), false, () => this._loadEditRows());
    changedOnly.querySelector("input").id = "edit-changed-only";
    bar.append(changedOnly);
    // Texts have no unknown fields.
    if (!edit.state.is_text) bar.append(
      checkbox(t("columns.showUnknown"), edit.state.show_unknown || edit.state.edit_unknown, async (isOn) => {
        await window.pywebview.api.set_show_unknown_fields(isOn);
        // The parsed table shows them too.
        this._isPreviewStale = true;
        if (!isOn) await window.pywebview.api.set_edit_unknown_fields(false);
        this._reopenEditTab();
      }, t("columns.showUnknownHint")),
      checkbox(t("edit.editUnknown"), edit.state.edit_unknown, async (isOn) => {
        await window.pywebview.api.set_edit_unknown_fields(isOn);
        this._reopenEditTab();
      }, t("edit.editUnknownHint")),
    );

    const actions = element("div", "edit-actions");
    const counts = element("span", "edit-counts");
    counts.id = "edit-counts";
    actions.append(
      counts,
      toolButton("history", t("edit.discard"), () => this.discardEdits()),
      toolButton("text", t("edit.review"), () => this.reviewEdits()),
      toolButton("check", t("edit.apply"), () => this.applyEdits(), "btn-primary"),
    );
    actions.querySelectorAll("button").forEach((button) => button.classList.add("edit-change-action"));
    bar.append(actions);

    const panes = element("div", "edit-panes");
    const rows = element("div", "edit-rows");
    rows.id = "edit-rows";
    rows.addEventListener("scroll", () => this._loadMoreEditRows(rows));
    const form = element("div", "edit-form");
    form.id = "edit-form";
    form.append(element("div", "placeholder", t("edit.pickRow")));
    panes.append(rows, form);
    tab.append(bar);
    if (!edit.state.can_resize) tab.append(element("div", "edit-note", t("edit.fixedSizeNote")));
    tab.append(panes);
    content.replaceChildren(tab);
  },

  _editSectionSelect() {
    const select = element("select", "edit-select");
    select.setAttribute("aria-label", t("edit.list"));
    for (const { name, label, count } of edit.state.sections) {
      const option = element("option", "", `${label ?? name} (${count.toLocaleString()})`);
      option.value = name;
      option.selected = name === edit.section;
      select.append(option);
    }
    select.addEventListener("change", () => {
      Object.assign(edit, { section: select.value, row: null });
      document.getElementById("edit-form").replaceChildren(element("div", "placeholder", t("edit.pickRow")));
      this._loadEditRows();
    });
    return select;
  },

  // Reads the table again after a setting or a write changed what the tab shows.
  _reopenEditTab() {
    if (this._activeTab !== "edit") return;
    edit.target = edit.row ? { path: this._selectedPath, section: edit.section, row: edit.row } : null;
    this._openEditTab(document.getElementById("preview-content"));
  },

  // `counts`: {changes, files} over every table with unsaved changes.
  _showEditCounts({ changes, files }) {
    const label = document.getElementById("edit-counts");
    if (!label) return;
    label.textContent = changes ? t("edit.counts", { changes: changes.toLocaleString(), files }) : "";
    document.querySelectorAll(".edit-change-action").forEach((button) => { button.disabled = !changes; });
  },

  // Opens the table at `path` on its Edit tab with one row selected.
  async _openEditRow({ path, section, row }) {
    edit.target = { path, section, row };
    if (this._selectedPath !== path) {
      await this._selectFile(path, path.slice(path.lastIndexOf("/") + 1), "parsed");
      if (this._selectedPath !== path) return;
    } else if (this._activeTab === "edit") {
      this._openEditTab(document.getElementById("preview-content"));
      return;
    }
    if (this._activeTab !== "edit") this.switchTab("edit", { isSaved: false });
  },
};
