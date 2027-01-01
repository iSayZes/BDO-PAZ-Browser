"use strict";

import { t } from "../core/i18n.js";
import { element } from "../core/dom.js";
import { openDialog, textBody } from "../core/dialog.js";
import { edit, shownValue } from "./edit-tab.js";

// The dialogs around editing: the warnings, the review, Apply, the Modified
// Files list, the picker of a linked field and "Where is it used".
const PICK_DELAY_MS = 250;

export const editDialogMethods = {
  // The warning about the live servers: accepted once, kept in the settings.
  async _confirmEditWarning() {
    if (await window.pywebview.api.is_edit_accepted()) return true;
    const isAccepted = await openDialog({
      title: t("edit.warningTitle"),
      body: textBody(t("edit.warningBan"), t("edit.warningBackup")),
      actions: [{ label: t("settings.cancel"), value: false }, { label: t("edit.warningAccept"), value: true, isPrimary: true }],
    }).closed;
    if (isAccepted) await window.pywebview.api.accept_edit_warning();
    return isAccepted === true;
  },

  // Runs a call that writes the client: `call(allowLive)`. A live client asks
  // first, once per PAZ folder. Returns the answer, or null when it was cancelled or failed.
  async _writeClient(call) {
    this.setStatus({ key: "status.writing" });
    let answer = await call(false);
    if (answer.needs_live !== undefined) {
      const isSure = await openDialog({
        title: t("edit.liveTitle"),
        body: textBody(t("edit.liveText", { version: answer.needs_live }), t("edit.warningBan")),
        actions: [{ label: t("settings.cancel"), value: false }, { label: t("edit.liveWrite"), value: true, isDanger: true }],
      }).closed;
      if (!isSure) {
        this.setStatus({ key: "status.writeCancelled" });
        return null;
      }
      this.setStatus({ key: "status.writing" });
      answer = await call(true);
    }
    if (answer.error) {
      this.setStatus({ key: "status.error", args: { message: answer.error } });
      openDialog({
        title: t("edit.writeFailed"), body: textBody(answer.error),
        actions: [{ label: t("settings.close"), value: null, isPrimary: true }],
      });
      return null;
    }
    this.setStatus({
      key: "status.written",
      args: {
        changed: answer.changed, deleted: answer.deleted, restored: answer.restored, archives: answer.archives, seconds: answer.seconds,
      },
    });
    return answer;
  },

  async applyEdits() {
    await this._writeClient((allowLive) => window.pywebview.api.apply_edits(allowLive));
  },

  async discardEdits() {
    const isSure = await openDialog({
      title: t("edit.discard"), body: textBody(t("edit.discardText")),
      actions: [{ label: t("settings.cancel"), value: false }, { label: t("edit.discard"), value: true, isDanger: true }],
    }).closed;
    if (!isSure) return;
    await window.pywebview.api.discard_edits();
    this._reopenEditTab();
  },

  async reviewEdits() {
    const { files, error } = await window.pywebview.api.get_edit_changes();
    if (error) {
      this.setStatus({ message: error });
      return;
    }
    const body = element("div", "edit-review");
    let dialog = null;
    for (const file of files) {
      body.append(element("h2", "", file.name));
      for (const row of file.rows) body.append(this._reviewRow(file, row, () => dialog.close(null)));
      if (file.count > file.rows.length) {
        body.append(element("p", "edit-hint", t("edit.moreChanges", { count: (file.count - file.rows.length).toLocaleString() })));
      }
    }
    dialog = openDialog({
      title: t("edit.review"), body, className: "wide",
      actions: [{ label: t("settings.close"), value: null }, { label: t("edit.apply"), value: "apply", isPrimary: true }],
    });
    if ((await dialog.closed) === "apply") this.applyEdits();
  },

  _reviewRow(file, row, close) {
    const block = element("section", "edit-review-row");
    const title = element("button", "edit-link", row.name ? `${row.key}  ${row.name}` : row.key);
    title.addEventListener("click", () => {
      close();
      this._openEditRow({ path: file.path, section: row.section, row: row.id });
    });
    const head = element("div", "edit-review-head");
    head.append(title, element("span", `edit-badge ${row.status}`, t(`edit.status_${row.status}`)));
    block.append(head);
    if (row.fields.length > 0) {
      const table = element("table", "edit-review-table");
      for (const { field, old, new: value } of row.fields) {
        const line = table.insertRow();
        line.append(element("td", "", field), element("td", "edit-old", shownValue(old ?? "-")), element("td", "edit-new", shownValue(value ?? "-")));
      }
      block.append(table);
    }
    return block;
  },

  // Every file changed in the loaded client, with the restores and backups.
  async openModifiedFiles() {
    const { files, backups } = await window.pywebview.api.get_modified_files();
    const body = element("div", "modified-files");
    let dialog = null;
    const button = (label, className, onClick) => {
      const node = element("button", className, label);
      node.addEventListener("click", () => {
        dialog.close(null);
        onClick();
      });
      return node;
    };
    const api = window.pywebview.api;
    if (files.length === 0) body.append(element("p", "", t("edit.noModified")));
    for (const { path, status } of files) {
      const line = element("div", "modified-line");
      line.append(
        element("span", "modified-path", path),
        element("span", `edit-badge ${status === "deleted" ? "removed" : "changed"}`, t(status === "deleted" ? "edit.status_removed" : "edit.status_changed")),
        button(t("edit.restoreFile"), "", () => this._writeClient((live) => api.restore_files([path], live))),
      );
      body.append(line);
    }
    if (files.length > 0) {
      const keep = element("label", "edit-check");
      const box = element("input");
      box.type = "checkbox";
      box.checked = true;
      keep.append(box, element("span", "", t("edit.keepBackup")));
      const all = element("div", "modified-all");
      all.append(keep, button(t("edit.restoreAll"), "btn-danger", () => this._writeClient((live) => api.restore_all_files(box.checked, live))));
      body.append(all);
    }
    if (backups.length > 0) body.append(element("h2", "", t("edit.backups")));
    for (const { name, files: count } of backups) {
      const line = element("div", "modified-line");
      line.append(
        element("span", "modified-path", name),
        element("span", "edit-hint", t(count === 1 ? "bottomBar.fileOne" : "bottomBar.fileMany", { count })),
        button(t("edit.applyBackup"), "", () => this._writeClient((live) => api.apply_backup(name, live))),
      );
      body.append(line);
    }
    dialog = openDialog({ title: t("edit.modifiedFiles"), body, className: "wide" });
  },

  // Pick a row of the table a field links to. Returns its key as text, or null.
  async pickLink({ kind, file }) {
    const body = element("div", "edit-picker");
    const box = element("label", "input-box");
    const input = element("input");
    input.type = "text";
    input.placeholder = t("edit.search");
    box.append(input);
    const list = element("div", "edit-picker-rows");
    body.append(box, list);
    const dialog = openDialog({ title: t("edit.pickFrom", { file }), body, className: "wide" });
    let seq = 0;
    const load = async () => {
      const mine = ++seq;
      const page = await window.pywebview.api.get_link_rows(kind, input.value);
      if (mine !== seq) return;
      list.replaceChildren();
      if (page.error || page.total === 0) {
        list.append(element("div", "placeholder", page.error ?? t("edit.noMatches")));
        return;
      }
      for (const row of page.rows) {
        const button = element("button", "edit-row");
        button.append(element("span", "edit-row-key", row.key), element("span", "edit-row-name", row.name));
        button.addEventListener("click", () => dialog.close(row.value));
        list.append(button);
      }
    };
    let timer = null;
    input.addEventListener("input", () => {
      clearTimeout(timer);
      timer = setTimeout(load, PICK_DELAY_MS);
    });
    load();
    return dialog.closed;
  },

  async showKeyUses() {
    this.setStatus({ key: "status.findingUses" });
    const answer = await window.pywebview.api.find_key_uses(edit.path, edit.section, edit.row);
    this.setStatus(answer.error ? { message: answer.error } : { message: "" });
    if (answer.error) return;
    const body = element("div", "edit-uses");
    let dialog = null;
    if (answer.uses.length === 0) body.append(element("p", "", t("edit.noUses")));
    if (answer.is_cut) body.append(element("p", "edit-hint", t("edit.usesCut")));
    for (const use of answer.uses) {
      const line = element("button", "edit-row");
      line.append(element("span", "edit-row-key", use.file), element("span", "edit-row-name", `#${use.row}  ${use.field}`));
      line.addEventListener("click", () => {
        dialog.close(null);
        this._openEditRow(use);
      });
      body.append(line);
    }
    dialog = openDialog({ title: t("edit.usesOf", { value: answer.value }), body, className: "wide" });
  },

  // Pushed by the backend after every write. `isTreeChanged`: files were added
  // or deleted, so the tree is read again.
  onFilesWritten(isTreeChanged) {
    if (isTreeChanged) this._loadTreeRoot();
    else this._refreshTreeMarkers();
    if (!this._selectedPath) return;
    this._isPreviewStale = true;
    if (this._activeTab === "edit") this._reopenEditTab();
    else if (this._hexHtml !== null) this._reloadPreview(this._activeTab);
  },

  // The dots of changed files in the open folders of the tree.
  async _refreshTreeMarkers() {
    const { files } = await window.pywebview.api.get_modified_files();
    const edited = new Set(files.map((file) => file.id));
    document.querySelectorAll(".tree-node.tree-file").forEach((node) => node.classList.toggle("edited", edited.has(node.dataset.id)));
  },
};
