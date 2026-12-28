"use strict";

import { t } from "../core/i18n.js";
import { iconElement } from "../core/icons.js";

// The Columns menu of a parsed table. `table()` (handlers/_common/html.py)
// lists every column the user can pick in the table's data-columns attribute;
// a pick is saved per file and the page is rendered again.

// The columns of every table in `container`, once per key.
function pickableColumns(container) {
  const byKey = new Map();
  container.querySelectorAll(".table-wrap[data-columns]").forEach((wrap) => {
    JSON.parse(wrap.dataset.columns).forEach((column) => {
      if (!byKey.has(column.key)) byKey.set(column.key, column);
    });
  });
  return [...byKey.values()];
}

export const tableColumnMethods = {
  // The button shows whenever the preview holds a table with pickable
  // columns, whichever tab, file or page put it there.
  _setupTableColumns() {
    const content = document.getElementById("preview-content");
    new MutationObserver(() => this._syncColumnsMenu(content)).observe(content, { childList: true });
    document.getElementById("columns-filter").addEventListener("input", () => this._renderColumnsList());
    document.getElementById("columns-unknown").addEventListener("change", (event) => {
      this._changeColumns(() => window.pywebview.api.set_show_unknown_fields(event.target.checked));
    });
    document.getElementById("columns-reset").addEventListener("click", () => {
      this._changeColumns((path) => window.pywebview.api.reset_table_columns(path));
    });
  },

  _syncColumnsMenu(content) {
    this._columns = pickableColumns(content);
    const isTable = this._columns.length > 0;
    document.getElementById("columns-wrap").hidden = !isTable;
    if (!isTable) this.closeColumnsMenu();
    else if (!document.getElementById("columns-menu").hidden) this._renderColumnsList();
  },

  async toggleColumnsMenu() {
    if (!document.getElementById("columns-menu").hidden) {
      this.closeColumnsMenu();
      return;
    }
    const settings = await window.pywebview.api.get_settings();
    document.getElementById("columns-unknown").checked = settings.show_unknown_fields === true;
    document.getElementById("columns-filter").value = "";
    this._renderColumnsList();
    document.getElementById("columns-menu").hidden = false;
    document.getElementById("btn-columns").setAttribute("aria-expanded", "true");

    const wrap = document.getElementById("columns-wrap");
    const onPointer = (event) => {
      if (!wrap.contains(event.target)) this.closeColumnsMenu();
    };
    const onKey = (event) => {
      if (event.key === "Escape") this.closeColumnsMenu();
    };
    document.addEventListener("mousedown", onPointer);
    document.addEventListener("keydown", onKey);
    this._columnsMenuCloser = () => {
      document.removeEventListener("mousedown", onPointer);
      document.removeEventListener("keydown", onKey);
    };
  },

  closeColumnsMenu() {
    document.getElementById("columns-menu").hidden = true;
    document.getElementById("btn-columns").setAttribute("aria-expanded", "false");
    this._columnsMenuCloser?.();
    this._columnsMenuCloser = null;
  },

  _renderColumnsList() {
    const list = document.getElementById("columns-list");
    const query = document.getElementById("columns-filter").value.trim().toLowerCase();
    const matches = this._columns.filter((column) => column.label.toLowerCase().includes(query));
    const scrollTop = list.scrollTop;
    list.replaceChildren(
      ...this._columnRows(matches.filter((column) => !column.field), "columns.table"),
      ...this._columnRows(matches.filter((column) => column.field), "columns.more"),
    );
    list.scrollTop = scrollTop;
  },

  _columnRows(columns, headingKey) {
    if (!columns.length) return [];
    const heading = document.createElement("div");
    heading.className = "columns-heading";
    heading.textContent = t(headingKey);
    return [heading, ...columns.map((column) => this._columnRow(column))];
  },

  _columnRow(column) {
    const row = document.createElement("div");
    row.className = "columns-row";
    const label = document.createElement("label");
    const box = document.createElement("input");
    box.type = "checkbox";
    box.checked = column.shown;
    box.disabled = column.locked;
    box.addEventListener("change", () => {
      this._changeColumns((path) => window.pywebview.api.set_table_column(path, column.key, box.checked));
    });
    const name = document.createElement("span");
    name.textContent = column.label;
    label.append(box, name);
    row.append(label, this._columnPinButton(column));
    return row;
  },

  _columnPinButton(column) {
    const pin = document.createElement("button");
    pin.type = "button";
    pin.className = "columns-pin";
    pin.title = t(column.pinned ? "columns.unpin" : "columns.pin");
    pin.setAttribute("aria-label", `${pin.title}: ${column.label}`);
    pin.setAttribute("aria-pressed", String(column.pinned));
    pin.append(iconElement("pin"));
    pin.addEventListener("click", () => {
      this._changeColumns((path) => window.pywebview.api.set_table_pin(path, column.key, !column.pinned));
    });
    return pin;
  },

  // Saves a pick, then renders the same page again where it was scrolled to.
  async _changeColumns(save) {
    const content = document.getElementById("preview-content");
    const path = this._selectedPath;
    await save(path);
    if (path !== this._selectedPath) return;
    const { scrollTop, scrollLeft } = content;
    if (await this._gotoParsedPage(this._parsedPage) && this._activeTab === "parsed") {
      content.scrollTop = scrollTop;
      content.scrollLeft = scrollLeft;
    }
  },
};
