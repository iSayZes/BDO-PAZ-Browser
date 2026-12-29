"use strict";

import { element } from "../core/dom.js";
import { iconSvg } from "../core/icons.js";
import { t } from "../core/i18n.js";
import { themePath, visibleTree } from "./knowledge-model.js";

// The Knowledge view's theme tree. A theme's rows are built when it opens,
// since a client has over 12,000 cards. One listener on the tree serves every
// row: `data-action` on a button says what it does, `data-theme` and
// `data-card` on the row which theme or card it is.

function iconButton(action, icon, title) {
  const button = element("button", "knowledge-icon-button");
  button.type = "button";
  button.dataset.action = action;
  button.title = title;
  button.setAttribute("aria-label", title);
  button.innerHTML = iconSvg(icon);
  return button;
}

export const knowledgeTreeMethods = {
  _setupKnowledgeTree() {
    if (this._knowledgeIconObserver) return;
    const tree = document.getElementById("knowledge-tree");
    this._knowledgeIconObserver = new IntersectionObserver(
      (entries) =>
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          this._knowledgeIconObserver.unobserve(entry.target);
          this._loadIconCell(entry.target);
        }),
      { root: tree, rootMargin: "128px" },
    );
    tree.addEventListener("click", (event) => this._onKnowledgeTreeClick(event));
  },

  _onKnowledgeTreeClick(event) {
    const row = event.target.closest(".knowledge-row");
    if (!row) return;
    const action = event.target.closest("[data-action]")?.dataset.action;
    if (row.dataset.theme) {
      const themeId = Number(row.dataset.theme);
      if (action === "toggle-all") this._toggleKnowledgeTheme(themeId);
      else this._toggleKnowledgeThemeOpen(themeId);
      return;
    }
    const cardId = Number(row.dataset.card);
    if (action === "learn") this._toggleKnowledgeCard(cardId);
    else if (action === "map") this._showKnowledgeOnMap(cardId);
    else if (action === "bdocodex") window.pywebview.api.open_bdocodex_card(cardId);
    else this._showKnowledgeCard(cardId);
  },

  // Builds the tree again and keeps the scroll position.
  _renderKnowledgeTree() {
    const tree = document.getElementById("knowledge-tree");
    const top = tree.scrollTop;
    this._knowledgeIconObserver.disconnect();
    this._knowledgeShown = new Map();
    const nodes = visibleTree(this._knowledge.roots, {
      query: this._knowledgeQuery,
      onlyMissing: document.getElementById("knowledge-only-missing").checked,
      onlyPositioned: document.getElementById("knowledge-only-positioned").checked,
      gradeFilter: document.getElementById("knowledge-grade-filter").value,
      progress: this._knowledge,
    });
    if (nodes.length) tree.replaceChildren(...nodes.map((node) => this._knowledgeThemeNode(node, 0)));
    else tree.replaceChildren(element("div", "placeholder knowledge-empty", t("knowledge.noMatches")));
    this._refreshKnowledgeTree();
    tree.scrollTop = top;
  },

  // `node` as visibleTree() returns it. A search opens the themes with a match below them.
  _knowledgeThemeNode(node, depth) {
    const { theme } = node;
    const box = element("div", "knowledge-theme");
    const row = element("div", "knowledge-row knowledge-theme-row");
    row.dataset.theme = theme.id;
    row.style.setProperty("--depth", depth);
    if (theme.color) row.style.setProperty("--theme-color", theme.color);

    const toggle = element("button", "knowledge-toggle");
    toggle.type = "button";
    toggle.innerHTML = iconSvg("chevron-right");
    toggle.append(element("span", "knowledge-name", theme.name));
    const toggleAll = element("button", "knowledge-toggle-all", t("knowledge.toggleAll"));
    toggleAll.type = "button";
    toggleAll.dataset.action = "toggle-all";
    row.append(
      toggle,
      element("span", "knowledge-badge knowledge-points"),
      element("span", "knowledge-badge knowledge-energy"),
      element("span", "knowledge-badge knowledge-count"),
      toggleAll,
    );

    const body = element("div", "knowledge-theme-body");
    box.append(row, body);
    this._knowledgeShown.set(theme.id, { node, depth, row, body });
    this._setKnowledgeThemeOpen(theme.id, this._knowledgeOpen.has(theme.id) || node.isOpen);
    return box;
  },

  _toggleKnowledgeThemeOpen(themeId) {
    const isOpen = this._knowledgeShown.get(themeId).body.hidden;
    if (isOpen) this._knowledgeOpen.add(themeId);
    else this._knowledgeOpen.delete(themeId);
    this._setKnowledgeThemeOpen(themeId, isOpen);
    if (isOpen) this._refreshKnowledgeTree();
  },

  _setKnowledgeThemeOpen(themeId, isOpen) {
    const { node, depth, row, body } = this._knowledgeShown.get(themeId);
    if (isOpen && !body.hasChildNodes()) {
      body.append(
        ...node.children.map((child) => this._knowledgeThemeNode(child, depth + 1)),
        ...node.cards.map((card) => this._knowledgeCardRow(card, depth + 1)),
      );
    }
    body.hidden = !isOpen;
    row.querySelector(".knowledge-toggle").setAttribute("aria-expanded", String(isOpen));
  },

  _knowledgeCardRow(card, depth) {
    const row = element("div", "knowledge-row knowledge-card-row");
    row.dataset.card = card.id;
    row.style.setProperty("--depth", depth);

    const holder = element("span", "knowledge-card-icon");
    if (card.icon) holder.append(this._knowledgeIcon(card.icon, this._knowledgeIconObserver));
    const name = element("button", "knowledge-card-name", card.name);
    name.type = "button";
    const learned = element("input", "knowledge-learned");
    learned.type = "checkbox";
    learned.dataset.action = "learn";
    learned.setAttribute("aria-label", t("knowledge.learnedLabel", { name: card.name }));
    const map = card.spots.length ? [iconButton("map", "map-pin", t("knowledge.showOnMap"))] : [];
    row.append(
      holder,
      name,
      ...map,
      iconButton("bdocodex", "external", t("knowledge.openBdocodex")),
      ...this._knowledgeGradeSelects(card),
      learned,
    );
    return row;
  },

  // An icon cell as the parsed tables use (table.js _loadIconCell), loaded once `observer` sees it.
  _knowledgeIcon(path, observer) {
    this._iconUrlCache ??= new Map();
    const cell = element("span", "icon-cell icon-label-cell");
    cell.dataset.iconPath = path;
    cell.append(element("span", "icon-cell-thumb icon-cell-placeholder"));
    observer?.observe(cell);
    return cell;
  },

  // Counts, points, energy, check marks and the selection of the rows on the page.
  _refreshKnowledgeTree() {
    const { learned, stats } = this._knowledge;
    document.querySelectorAll("#knowledge-tree .knowledge-theme-row").forEach((row) => {
      const theme = stats.byTheme.get(Number(row.dataset.theme));
      const isComplete = theme.learned === theme.total;
      row.classList.toggle("complete", isComplete);
      row.querySelector(".knowledge-count").textContent = `${theme.learned.toLocaleString()} / ${theme.total.toLocaleString()}`;
      const points = row.querySelector(".knowledge-points");
      points.hidden = !theme.pointsTotal;
      points.textContent = t("knowledge.points", {
        earned: theme.points.toLocaleString(),
        total: theme.pointsTotal.toLocaleString(),
      });
      points.classList.toggle("complete", theme.points === theme.pointsTotal);
      const energy = row.querySelector(".knowledge-energy");
      energy.hidden = !theme.energyTotal;
      energy.textContent = t("knowledge.energy", { earned: theme.energy, total: theme.energyTotal });
      energy.classList.toggle("complete", theme.energy === theme.energyTotal);
    });
    document.querySelectorAll("#knowledge-tree .knowledge-card-row").forEach((row) => {
      const cardId = Number(row.dataset.card);
      row.classList.toggle("learned", learned.has(cardId));
      row.classList.toggle("selected", cardId === this._knowledgeCardId);
      row.querySelector(".knowledge-learned").checked = learned.has(cardId);
    });
  },

  // Opens the theme and those above it, as far as the search and filters show them.
  _openKnowledgePath(themeId) {
    themePath(this._knowledge.themesById, themeId).forEach(({ id }) => {
      if (!this._knowledgeShown.has(id)) return;
      this._knowledgeOpen.add(id);
      this._setKnowledgeThemeOpen(id, true);
    });
    this._refreshKnowledgeTree();
  },

  // From the map: opens the Knowledge view on the card. The search and the
  // filters are cleared when they hide it.
  async _revealKnowledgeCard(cardId) {
    this.switchView("knowledge");
    await this._showKnowledgeView();
    if (!this._isKnowledgeDrawn) return;
    this._showKnowledgeCard(cardId);
    const { theme } = this._knowledge.cardsById.get(cardId);
    const findRow = () => document.querySelector(`#knowledge-tree [data-card="${cardId}"]`);
    this._openKnowledgePath(theme.id);
    if (!findRow()) {
      this._clearKnowledgeFilters();
      this._openKnowledgePath(theme.id);
    }
    findRow()?.scrollIntoView({ block: "center" });
  },

  _clearKnowledgeFilters() {
    clearTimeout(this._knowledgeSearchTimer);
    this._knowledgeQuery = "";
    document.getElementById("knowledge-search").value = "";
    document.getElementById("knowledge-only-missing").checked = false;
    document.getElementById("knowledge-only-positioned").checked = false;
    document.getElementById("knowledge-grade-filter").value = "";
    this._renderKnowledgeTree();
  },

  // A filter can hide the theme; then nothing scrolls.
  _scrollToKnowledgeTheme(themeId) {
    this._openKnowledgePath(themeId);
    this._knowledgeShown.get(themeId)?.row.scrollIntoView({ block: "start" });
  },
};
