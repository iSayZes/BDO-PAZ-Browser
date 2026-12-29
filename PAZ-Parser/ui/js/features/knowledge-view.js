"use strict";

import { element } from "../core/dom.js";
import { t } from "../core/i18n.js";
import { ECOLOGY_THEME_ID, cardsBelow, indexCards, indexThemes, knowledgeStats } from "./knowledge-model.js";

// The Knowledge view (api/bdo_api_knowledge.py): the search, filters and
// totals on the left, the theme tree (knowledge-tree.js) in the middle and
// the selected card (knowledge-detail.js) on the right.
const SEARCH_DELAY_MS = 300;
const VIEW_PARTS = ["knowledge-message", "knowledge-panes"];

function percent(done, total) {
  return total ? Math.floor((done * 100) / total) : 0;
}

function ratio(done, total) {
  return `${done.toLocaleString()} / ${total.toLocaleString()}`;
}

// The learned IDs and the grades by card ID of a get_knowledge() or import_knowledge() answer.
function progressOf({ learned, grades }) {
  return {
    learned: new Set(learned),
    grades: new Map(Object.entries(grades).map(([id, grade]) => [Number(id), grade])),
  };
}

export const knowledgeViewMethods = {
  // The view's onShow (views.js).
  async _showKnowledgeView() {
    if (this._isKnowledgeDrawn) return;
    if (this._knowledge) {
      // Read already, for the map.
      this._drawKnowledge();
      return;
    }
    if (!this._isFolderLoaded) {
      this._showKnowledgePart("knowledge-message", t("knowledge.noFolder"));
      return;
    }
    const seq = this._knowledgeSeq;
    this._showKnowledgePart("knowledge-message", t("knowledge.loading"));
    try {
      await this._loadKnowledge();
    } catch (ex) {
      if (seq === this._knowledgeSeq) {
        this._showKnowledgePart("knowledge-message", t("knowledge.loadFailed", { message: String(ex) }));
      }
      return;
    }
    if (seq === this._knowledgeSeq && !this._isKnowledgeDrawn) this._drawKnowledge();
  },

  // The tree and the learned cards, read once for this view and the map
  // (map-knowledge.js). Null when a new folder or language came in between.
  _loadKnowledge() {
    this._knowledgeLoad ??= this._readKnowledge(this._knowledgeSeq);
    return this._knowledgeLoad;
  },

  async _readKnowledge(seq) {
    let data;
    try {
      data = await window.pywebview.api.get_knowledge();
    } catch (ex) {
      // The next open tries again.
      if (seq === this._knowledgeSeq) this._knowledgeLoad = null;
      throw ex;
    }
    if (seq !== this._knowledgeSeq) return null;
    const progress = progressOf(data);
    const themesById = indexThemes(data.themes);
    this._knowledge = {
      roots: data.themes,
      themesById,
      cardsById: indexCards(themesById),
      ...progress,
      stats: knowledgeStats(data.themes, progress),
    };
    if (!this._knowledge.cardsById.has(this._knowledgeCardId)) this._knowledgeCardId = null;
    return this._knowledge;
  },

  _drawKnowledge() {
    if (!this._knowledge.roots.length) {
      this._showKnowledgePart("knowledge-message", t("knowledge.noThemes"));
      return;
    }
    this._isKnowledgeDrawn = true;
    this._setupKnowledgeTree();
    this._showKnowledgePart("knowledge-panes");
    this._renderKnowledgeSidebar();
    this._renderKnowledgeTree();
    this._showKnowledgeCard(this._knowledgeCardId);
  },

  // A new folder or language: read the tree again, now if the view is open.
  // Open themes, the search and the selected card stay.
  _resetKnowledgeView() {
    this._knowledgeSeq++;
    this._knowledge = null;
    this._knowledgeLoad = null;
    this._isKnowledgeDrawn = false;
    if (this._activeView === "knowledge") this._showKnowledgeView();
    if (this._leafletMap) this._loadMapKnowledge();
  },

  _showKnowledgePart(id, message) {
    VIEW_PARTS.forEach((part) => {
      document.getElementById(part).hidden = part !== id;
    });
    if (message !== undefined) document.getElementById(id).textContent = message;
  },

  onKnowledgeSearch(value) {
    clearTimeout(this._knowledgeSearchTimer);
    this._knowledgeSearchTimer = setTimeout(() => {
      this._knowledgeQuery = value.trim().toLocaleLowerCase();
      if (this._isKnowledgeDrawn) this._renderKnowledgeTree();
    }, SEARCH_DELAY_MS);
  },

  onKnowledgeFilter() {
    if (this._isKnowledgeDrawn) this._renderKnowledgeTree();
  },

  // Totals, one progress row per root theme and the count of learned cards this client lacks.
  _renderKnowledgeSidebar() {
    const { roots, stats, learned, cardsById } = this._knowledge;
    const { all, byTheme } = stats;
    const ecology = all.pointsTotal ? roots.find((root) => root.id === ECOLOGY_THEME_ID) : null;
    const positioned = [...cardsById.values()].filter(({ card }) => card.spots.length).length;
    document.getElementById("knowledge-missing-count").textContent = ratio(all.total - all.learned, all.total);
    document.getElementById("knowledge-positioned-count").textContent = ratio(positioned, all.total);
    this._renderKnowledgeGradeFilter();
    document.getElementById("knowledge-totals").replaceChildren(
      this._knowledgeBar(t("knowledge.learnedTotal"), all.learned, all.total),
      this._knowledgeBar(t("knowledge.energyTotal"), all.energy, all.energyTotal),
      ...(ecology ? [this._knowledgeBar(t("knowledge.pointsTotal", { theme: ecology.name }), all.points, all.pointsTotal, ecology.color)] : []),
    );
    document.getElementById("knowledge-roots").replaceChildren(
      ...roots.map((root) => {
        const { learned: done, total } = byTheme.get(root.id);
        const row = this._knowledgeBar(root.name, done, total, root.color);
        const button = element("button", "knowledge-root");
        button.type = "button";
        button.append(row);
        button.addEventListener("click", () => this._scrollToKnowledgeTheme(root.id));
        return button;
      }),
    );
    const others = [...learned].filter((id) => !cardsById.has(id)).length;
    const note = document.getElementById("knowledge-others");
    note.hidden = !others;
    note.textContent = t("knowledge.notInClient", { count: others.toLocaleString() });
  },

  _knowledgeBar(label, done, total, color) {
    const row = element("div", "knowledge-bar");
    const head = element("div", "knowledge-bar-head");
    head.append(element("span", "knowledge-bar-label", label), element("span", "knowledge-bar-count", ratio(done, total)));
    const track = element("div", "knowledge-bar-track");
    const fill = element("div", "knowledge-bar-fill");
    fill.style.width = `${percent(done, total)}%`;
    if (color) fill.style.background = color;
    track.append(fill);
    row.append(head, track);
    return row;
  },

  _toggleKnowledgeCard(cardId) {
    this._setKnowledgeLearned([cardId], !this._knowledge.learned.has(cardId));
  },

  // Toggle all: learns every card at or below the theme, or unlearns them when all are learned.
  _toggleKnowledgeTheme(themeId) {
    const { themesById, stats } = this._knowledge;
    const { learned, total } = stats.byTheme.get(themeId);
    this._setKnowledgeLearned(cardsBelow(themesById.get(themeId).theme).map((card) => card.id), learned < total);
  },

  _setKnowledgeLearned(cardIds, isLearned) {
    const learned = new Set(this._knowledge.learned);
    cardIds.forEach((id) => (isLearned ? learned.add(id) : learned.delete(id)));
    this._applyKnowledgeProgress(learned, this._knowledge.grades);
    this._saveKnowledge(() => window.pywebview.api.set_knowledge_learned(cardIds, isLearned));
  },

  // One save after the other: every call runs on its own thread, and two
  // clicks on one card must arrive in order.
  _saveKnowledge(call) {
    const save = async () => {
      try {
        const result = await call();
        if (result.ok) return;
      } catch {
        // Shown below, as a failed save.
      }
      this.setStatus({ key: "errors.knowledgeNotSaved" });
    };
    this._knowledgeSaves = (this._knowledgeSaves ?? Promise.resolve()).then(save);
  },

  _applyKnowledgeProgress(learned, grades) {
    const knowledge = this._knowledge;
    knowledge.learned = learned;
    knowledge.grades = grades;
    knowledge.stats = knowledgeStats(knowledge.roots, knowledge);
    this._refreshKnowledgeGrades();
    this._refreshMapKnowledge();
    if (!this._isKnowledgeDrawn) return;
    this._renderKnowledgeSidebar();
    // These filters can drop or add a changed card; else its rows change in place.
    const isFiltered =
      document.getElementById("knowledge-only-missing").checked || document.getElementById("knowledge-grade-filter").value;
    if (isFiltered) this._renderKnowledgeTree();
    else this._refreshKnowledgeTree();
    this._refreshKnowledgeDetail();
  },

  async importKnowledge() {
    const result = await window.pywebview.api.import_knowledge();
    if (!result.ok) {
      if (result.error) this.showKnowledgeNotice(t("knowledge.importFailed", { message: result.error }), true);
      return;
    }
    if (this._knowledge) {
      const { learned, grades } = progressOf(result);
      this._applyKnowledgeProgress(learned, grades);
    }
    this.showKnowledgeNotice(
      t("knowledge.imported", { known: result.known.toLocaleString(), total: result.total.toLocaleString() }),
    );
  },

  showKnowledgeNotice(message, isError = false) {
    const notice = document.getElementById("knowledge-notice");
    notice.hidden = false;
    notice.textContent = message;
    notice.classList.toggle("knowledge-notice-error", isError);
  },
};
