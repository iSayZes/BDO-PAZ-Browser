"use strict";

import { t } from "../core/i18n.js";
import { element } from "../core/dom.js";
import { openDialog, textBody } from "../core/dialog.js";
import { iconElement } from "../core/icons.js";

// The Unpack and Repack dialog: a tree with a checkbox per row unpacks the
// checked files to a folder, and the same folder is packed back later.
export const repackMethods = {
  _unpackPaths: new Set(),

  async openRepack() {
    if (!this._isFolderLoaded || !(await this._confirmEditWarning())) return;
    this._unpackPaths = new Set();
    const body = element("div", "repack");
    const folder = element("label", "input-box");
    const input = element("input");
    input.id = "repack-folder";
    input.type = "text";
    input.spellcheck = false;
    input.value = document.getElementById("output-path").value;
    folder.append(element("span", "input-box-label", t("repack.folder")), input);
    const withFolder = (run) => {
      if (input.value.trim()) run(input.value);
      else input.focus();
    };
    const browse = element("button", "", t("settings.browse"));
    browse.addEventListener("click", async () => {
      const picked = await window.pywebview.api.pick_unpack_folder();
      if (picked) input.value = picked;
    });
    const folderRow = element("div", "repack-folder-row");
    folderRow.append(folder, browse);

    const tree = element("ul", "tree-root repack-tree");
    tree.append(this._buildTreeLoadingNode());
    const selected = element("span", "edit-hint", "");
    selected.id = "repack-selected";
    const unpack = element("button", "btn-primary", t("repack.unpack"));
    unpack.addEventListener("click", () => withFolder((path) => this._unpackSelected(path)));
    const unpackRow = element("div", "repack-actions");
    unpackRow.append(selected, unpack);

    const plan = element("div", "repack-plan");
    plan.id = "repack-plan";
    const check = element("button", "", t("repack.check"));
    check.addEventListener("click", () => withFolder((path) => this._planRepack(path, () => dialog.close(null))));
    const repackRow = element("div", "repack-actions");
    repackRow.append(check);
    body.append(
      folderRow,
      element("h2", "", t("repack.unpack")), element("p", "edit-hint", t("repack.unpackHint")), tree, unpackRow,
      element("h2", "", t("repack.repack")), element("p", "edit-hint", t("repack.repackHint")), repackRow, plan,
    );
    const dialog = openDialog({ title: t("repack.title"), body, className: "wide" });
    tree.replaceChildren(...(await window.pywebview.api.get_children("")).filter((item) => !item.disk).map((item) => this._buildUnpackNode(item, false)));
  },

  // A row of the dialog's tree. A checked folder stands for everything in it,
  // so its rows are checked and locked.
  _buildUnpackNode(item, isInherited) {
    const node = element("li", `tree-node tree-${item.type}`);
    node.dataset.icon = item.icon;
    node.classList.toggle("supported", item.supported === true);
    const label = element("div", "tree-label repack-label");
    const box = element("input");
    box.type = "checkbox";
    box.checked = isInherited || this._unpackPaths.has(item.id);
    box.disabled = isInherited;
    box.setAttribute("aria-label", item.name);
    if (item.type === "dir") label.append(iconElement("chevron-right", "icon tree-arrow"));
    label.append(iconElement(item.icon, "icon tree-icon"), element("span", "tree-name", item.name));
    if (item.type === "dir") label.append(element("span", "tree-count", item.count.toLocaleString()));
    label.append(box);
    node.append(label);

    const children = element("ul", "tree-children");
    children.hidden = true;
    if (item.type === "dir") {
      node.append(children);
      label.addEventListener("click", async (event) => {
        if (event.target === box) return;
        children.hidden = !children.hidden;
        node.classList.toggle("expanded", !children.hidden);
        if (!children.hidden && children.childElementCount === 0) await this._fillUnpackNode(children, item, box);
      });
    } else {
      label.addEventListener("click", (event) => {
        if (event.target !== box) box.click();
      });
    }
    box.addEventListener("change", async () => {
      if (box.checked) {
        for (const path of this._unpackPaths) {
          if (path.startsWith(`${item.id}/`)) this._unpackPaths.delete(path);
        }
        this._unpackPaths.add(item.id);
      } else {
        this._unpackPaths.delete(item.id);
      }
      if (children.childElementCount > 0) await this._fillUnpackNode(children, item, box);
      this._showUnpackSize();
    });
    return node;
  },

  async _fillUnpackNode(children, item, box) {
    const items = await window.pywebview.api.get_children(item.id);
    children.replaceChildren(...items.map((child) => this._buildUnpackNode(child, box.checked)));
  },

  async _showUnpackSize() {
    const info = await window.pywebview.api.get_selection_size([...this._unpackPaths]);
    const label = document.getElementById("repack-selected");
    if (!label) return;
    const files = t(info.count === 1 ? "bottomBar.fileOne" : "bottomBar.fileMany", { count: info.count.toLocaleString() });
    label.textContent = `${files}  ·  ${this._fmtBytes(info.bytes)}`;
  },

  async _unpackSelected(folder) {
    const answer = await window.pywebview.api.unpack_entries([...this._unpackPaths], folder);
    const label = document.getElementById("repack-selected");
    if (answer.error) label.textContent = answer.error;
    else label.textContent = t("status.unpacking", { done: 0, total: answer.count.toLocaleString() });
  },

  // Pushed by the backend; the counts are in the status bar.
  onUnpackDone() {
    const label = document.getElementById("repack-selected");
    if (label) label.textContent = document.getElementById("status-text").textContent;
  },

  async _planRepack(folder, close) {
    const area = document.getElementById("repack-plan");
    area.replaceChildren(element("p", "edit-hint", t("preview.loading")));
    const plan = await window.pywebview.api.plan_repack(folder);
    if (plan.error) {
      area.replaceChildren(textBody(plan.error));
      return;
    }
    area.replaceChildren();
    for (const name of ["changed", "added", "missing", "conflicts", "ignored"]) {
      const { count, paths } = plan[name];
      if (count === 0) continue;
      const group = element("details", "repack-group");
      group.append(element("summary", "", t(`repack.${name}`, { count: count.toLocaleString() })));
      for (const path of paths) group.append(element("div", "modified-path", path));
      if (count > paths.length) group.append(element("div", "edit-hint", t("edit.moreChanges", { count: (count - paths.length).toLocaleString() })));
      area.append(group);
    }
    const box = element("input");
    if (plan.missing.count > 0) {
      const row = element("label", "edit-check");
      box.type = "checkbox";
      row.append(box, element("span", "", t("repack.deleteMissing")));
      area.append(row);
    }
    const canWrite = () => plan.changed.count + plan.added.count + (box.checked ? plan.missing.count : 0) > 0;
    const write = element("button", "btn-primary", t("repack.repack"));
    write.disabled = !canWrite();
    box.addEventListener("change", () => { write.disabled = !canWrite(); });
    write.addEventListener("click", () => {
      close();
      this._writeClient((live) => window.pywebview.api.repack_folder(folder, box.checked, live));
    });
    if (!canWrite() && plan.missing.count === 0) area.append(element("p", "", t("repack.nothing")));
    else area.append(write);
  },
};
