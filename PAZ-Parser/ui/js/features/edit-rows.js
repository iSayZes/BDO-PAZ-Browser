"use strict";

import { t } from "../core/i18n.js";
import { element } from "../core/dom.js";
import { edit } from "./edit-tab.js";

// The row list of the Edit tab: key and name, a page at a time.
const LOAD_MARGIN_PX = 400;
let _seq = 0;
let _total = 0;
let _count = 0;
let _isLoading = false;

export const editRowMethods = {
  async _loadEditRows() {
    _count = 0;
    _total = 0;
    await this._fetchEditRows(true);
  },

  _loadMoreEditRows(list) {
    if (_isLoading || _count >= _total) return;
    if (list.scrollTop + list.clientHeight < list.scrollHeight - LOAD_MARGIN_PX) return;
    this._fetchEditRows(false);
  },

  async _fetchEditRows(isFirst) {
    const seq = ++_seq;
    const list = document.getElementById("edit-rows");
    if (!list) return;
    _isLoading = true;
    const query = document.getElementById("edit-search").value;
    const changedOnly = document.getElementById("edit-changed-only").checked;
    const page = await window.pywebview.api.get_edit_rows(edit.path, edit.section, query, changedOnly, _count);
    if (seq !== _seq || !list.isConnected) return;
    _isLoading = false;
    if (isFirst) list.replaceChildren();
    if (page.error) {
      list.replaceChildren(element("div", "error", page.error));
      return;
    }
    _total = page.total;
    _count += page.rows.length;
    for (const row of page.rows) list.append(this._buildEditRow(row));
    if (_total === 0) list.append(element("div", "placeholder edit-message", t("edit.noMatches")));
  },

  _buildEditRow(row) {
    const button = element("button", "edit-row");
    button.dataset.row = row.id;
    button.classList.toggle("selected", row.id === edit.row);
    button.append(element("span", "edit-row-key", row.key), element("span", "edit-row-name", row.name));
    this._markEditRow(button, row.status);
    button.addEventListener("click", () => this._loadEditRow(row.id));
    return button;
  },

  _markEditRow(button, status) {
    button.dataset.status = status;
    button.title = status ? t(`edit.status_${status}`) : "";
  },

  // After a change: the row's key, name and marker in the list.
  _updateEditRow(row) {
    const old = document.querySelector(`.edit-row[data-row="${CSS.escape(row.id)}"]`);
    old?.replaceWith(this._buildEditRow(row));
  },

  _selectEditRow(id) {
    document.querySelectorAll(".edit-row.selected").forEach((row) => row.classList.remove("selected"));
    const button = document.querySelector(`.edit-row[data-row="${CSS.escape(id)}"]`);
    button?.classList.add("selected");
    button?.scrollIntoView({ block: "nearest" });
  },
};
