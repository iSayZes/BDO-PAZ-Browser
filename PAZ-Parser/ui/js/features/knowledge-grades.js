"use strict";

import { element } from "../core/dom.js";
import { t } from "../core/i18n.js";
import { GRADES, GRADE_FILTERS, NO_GRADE, gradeOf } from "./knowledge-model.js";

// The grade of a knowledge card, C to S, which the cards of Ecology and Trade
// get (knowledge_tree.py is_graded). A picked grade marks its card learned.
// The Knowledge view's rows, its detail pane and the map's popup each show it
// in a select, marked with `data-grade-card` so a change reaches all of them.

// Colours as in the game: 28-knowledge-view.css, by `data-grade`.
function showGrade(select, grade) {
  select.value = grade ?? "";
  select.dataset.grade = grade ?? "";
}

export const knowledgeGradeMethods = {
  // The select in a list, empty for a card without grades.
  _knowledgeGradeSelects(card) {
    if (!this._knowledge.cardsById.get(card.id).theme.isGraded) return [];
    const select = element("select", "knowledge-grade");
    select.dataset.gradeCard = card.id;
    select.title = t("knowledge.grade", { name: card.name });
    select.setAttribute("aria-label", select.title);
    select.append(new Option("-", ""), ...GRADES.map((grade) => new Option(grade, grade)));
    showGrade(select, gradeOf(this._knowledge, card.id));
    // The rows around it select or open the card on a click.
    select.addEventListener("click", (event) => event.stopPropagation());
    select.addEventListener("change", () => this._setKnowledgeGrade(card.id, select.value || null));
    return [select];
  },

  // The sidebar's grade filter: its choices with their card counts. The picked one stays.
  _renderKnowledgeGradeFilter() {
    const filter = document.getElementById("knowledge-grade-filter");
    const picked = filter.value;
    const grades = [...this._knowledge.cardsById.values()]
      .filter(({ theme }) => theme.isGraded)
      .map(({ card }) => gradeOf(this._knowledge, card.id));
    const options = Object.entries(GRADE_FILTERS).map(([key, isShown]) => {
      const label = key === NO_GRADE ? t("knowledge.gradeFilter.none") : t("knowledge.gradeFilter.below", { grade: key });
      return new Option(`${label} (${grades.filter(isShown).length.toLocaleString()})`, key);
    });
    filter.replaceChildren(new Option(t("knowledge.gradeFilter.all"), ""), ...options);
    filter.value = picked;
    filter.closest(".knowledge-filter").hidden = !grades.length;
  },

  _setKnowledgeGrade(cardId, grade) {
    const { learned, grades } = this._knowledge;
    const changed = new Map(grades);
    if (grade) changed.set(cardId, grade);
    else changed.delete(cardId);
    this._applyKnowledgeProgress(grade ? new Set(learned).add(cardId) : learned, changed);
    this._saveKnowledge(() => window.pywebview.api.set_knowledge_grade(cardId, grade));
  },

  // Every select on the page, after a change of grades or learned cards.
  _refreshKnowledgeGrades() {
    document.querySelectorAll("[data-grade-card]").forEach((select) => {
      showGrade(select, gradeOf(this._knowledge, Number(select.dataset.gradeCard)));
    });
  },
};
