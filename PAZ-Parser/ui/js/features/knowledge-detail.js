"use strict";

import { element } from "../core/dom.js";
import { iconSvg } from "../core/icons.js";
import { t } from "../core/i18n.js";
import { themePath } from "./knowledge-model.js";

// The Knowledge view's right pane: the selected card's texts and values from
// its mentalcard.dbss record, its bdocodex page and its row in the Files view.

// Names listed under "Learned From" before the rest becomes a count.
const MAX_NAMES = 12;

function textButton(icon, label, onClick, className = "") {
  const button = element("button", `with-icon ${className}`.trim());
  button.type = "button";
  button.innerHTML = iconSvg(icon);
  button.append(element("span", "", label));
  button.addEventListener("click", onClick);
  return button;
}

function field(label, value) {
  const row = element("div", "knowledge-field");
  row.append(element("div", "knowledge-field-label", label));
  // Text, or markup pa_html() escaped, in an element.
  row.append(value instanceof Node ? value : element("div", "knowledge-field-value", value));
  return row;
}

function gameText(html) {
  const value = element("div", "knowledge-field-value knowledge-game-text");
  value.innerHTML = html;
  return value;
}

function nameList(names) {
  const more = names.length - MAX_NAMES;
  return names.slice(0, MAX_NAMES).join(", ") + (more > 0 ? ` +${more.toLocaleString()}` : "");
}

// One line per alternative, none when one of them asks nothing.
export function conditionLines(alternatives) {
  if (alternatives.some((terms) => !terms.length)) return [];
  return alternatives.map((terms) =>
    element("div", "knowledge-dialog-condition", terms.map(conditionText).join(", ")),
  );
}

function conditionText({ kind, name, count }) {
  // A term without a text shows as the client's script.
  return kind === "script" ? name : t(`knowledge.condition.${kind}`, { name, count: count.toLocaleString() });
}

function spotsLabel(spots) {
  return t("knowledge.showOnMap") + (spots.length > 1 ? ` (${spots.length.toLocaleString()})` : "");
}

// A name that opens its bdocodex page; `id` is shown on hover.
function bdocodexLink(name, id, open) {
  const link = element("button", "knowledge-link", name);
  link.type = "button";
  link.title = `${t("knowledge.openBdocodex")} (${id})`;
  link.addEventListener("click", open);
  return link;
}

export function questLink({ chainId, questId, name }) {
  return bdocodexLink(name, `${chainId}/${questId}`, () => window.pywebview.api.open_bdocodex_quest(chainId, questId));
}

function questNpcLink({ characterId, characterName, dialogIndex }) {
  return bdocodexLink(characterName, characterId, () =>
    window.pywebview.api.open_bdocodex_npc(characterId, dialogIndex),
  );
}

export const knowledgeDetailMethods = {
  // Selects a card, or none, marks it on the map and fills the pane.
  async _showKnowledgeCard(cardId) {
    const seq = ++this._knowledgeCardSeq;
    this._knowledgeCardId = cardId;
    this._drawSelectedKnowledge();
    if (!this._isKnowledgeDrawn) return;
    this._refreshKnowledgeTree();
    const pane = document.getElementById("knowledge-detail");
    if (cardId === null) {
      pane.replaceChildren(element("div", "placeholder", t("knowledge.selectCard")));
      return;
    }
    pane.replaceChildren(this._knowledgeDetailHead(cardId), element("div", "placeholder", t("knowledge.loading")));
    this._refreshKnowledgeDetail();

    let card;
    try {
      card = await window.pywebview.api.get_knowledge_card(cardId);
    } catch (ex) {
      card = { error: String(ex) };
    }
    if (seq !== this._knowledgeCardSeq) return;
    pane.lastElementChild.replaceWith(
      card.error ? element("div", "error", t("status.error", { message: card.error })) : this._knowledgeDetailBody(card),
    );
    pane.scrollTop = 0;
  },

  _knowledgeDetailHead(cardId) {
    const { cardsById, themesById } = this._knowledge;
    const { card, theme } = cardsById.get(cardId);
    const head = element("div", "knowledge-detail-head");
    if (card.icon) {
      const icon = element("div", "knowledge-detail-icon");
      const cell = this._knowledgeIcon(card.icon);
      icon.append(cell);
      head.append(icon);
      this._loadIconCell(cell);
    }
    const learned = element("label", "knowledge-detail-learned");
    const box = element("input", "knowledge-learned");
    box.type = "checkbox";
    box.id = "knowledge-detail-learned";
    box.addEventListener("change", () => this._toggleKnowledgeCard(cardId));
    learned.append(box, element("span", "", t("knowledge.learned")));

    const path = themePath(themesById, theme.id).map(({ name }) => name).join(" › ");
    const title = element("div", "knowledge-detail-title");
    const progress = element("div", "knowledge-detail-progress");
    progress.append(learned, ...this._knowledgeGradeSelects(card));
    title.append(element("h2", "", card.name), element("div", "knowledge-detail-path", path), progress);
    head.append(title);

    const actions = element("div", "knowledge-detail-actions");
    if (card.spots.length) {
      actions.append(textButton("map-pin", t("knowledge.showOnMap"), () => this._showKnowledgeOnMap(cardId)));
    }
    actions.append(
      textButton("external", t("knowledge.openBdocodex"), () => window.pywebview.api.open_bdocodex_card(cardId)),
      textButton("folder", t("knowledge.openInFiles"), () => this._openKnowledgeInFiles(cardId)),
    );
    const box2 = element("div", "knowledge-detail-top");
    box2.append(head, actions);
    return box2;
  },

  _knowledgeDetailBody(card) {
    const body = element("div", "knowledge-detail-body");
    const add = (label, value) => value && body.append(field(t(`knowledge.${label}`), value));
    add("description", card.descriptionHtml && gameText(card.descriptionHtml));
    add("obtain", card.obtainHtml && gameText(card.obtainHtml));
    if (card.dialogs.length) add("dialogs", this._knowledgeDialogs(card.id, card.dialogs));
    if (card.quests.length) add("quests", this._knowledgeQuests(card.id, card.quests));
    add("learnedFrom", nameList(card.learnedFrom));
    add("learnedFromItems", nameList(card.learnedFromItems));
    // Cards that take no part in the amity game hold 0 in all three.
    if (card.interest) add("interest", String(card.interest));
    if (card.maxFavor) add("favor", `${card.minFavor} – ${card.maxFavor}`);
    add("combo", card.combo);
    add("position", card.position);
    add("cardId", String(card.id));
    body.append(element("div", "knowledge-source", t("knowledge.source", { file: card.source })));
    return body;
  },

  // The quests that reward the card, each a box: its name, the first quest of
  // its chain, and the NPC that takes it with a button to the NPC's spots.
  _knowledgeQuests(cardId, quests) {
    const list = element("div", "knowledge-dialogs");
    list.append(
      ...quests.map((quest) => {
        const box = element("div", "knowledge-quest");
        const facts = element("div", "knowledge-quest-facts");
        const addFact = (label, ...values) => {
          const value = element("div", "knowledge-quest-value");
          value.append(...values);
          facts.append(element("div", "knowledge-quest-label", t(`knowledge.${label}`)), value);
        };
        if (quest.start) addFact("questStart", questLink(quest.start));
        if (quest.characterName) {
          const pin = quest.spots.length ? [this._knowledgeSpotsIcon(cardId, quest.spots)] : [];
          addFact("questHandIn", questNpcLink(quest), ...pin);
        }
        box.append(questLink(quest));
        if (facts.childElementCount) box.append(facts);
        return box;
      }),
    );
    return list;
  },

  _knowledgeSpotsIcon(cardId, spots) {
    const button = element("button", "knowledge-icon-button knowledge-quest-pin");
    button.type = "button";
    button.innerHTML = iconSvg("map-pin");
    button.title = spotsLabel(spots);
    button.setAttribute("aria-label", button.title);
    button.addEventListener("click", () => this._showKnowledgeOnMap(cardId, spots));
    return button;
  },

  _knowledgeSpotsButton(cardId, spots) {
    return textButton("map-pin", spotsLabel(spots), () => this._showKnowledgeOnMap(cardId, spots));
  },

  // The NPCs whose dialog gives the card: the conditions, and a button to the NPC's spots.
  _knowledgeDialogs(cardId, dialogs) {
    const list = element("div", "knowledge-dialogs");
    list.append(
      ...dialogs.map((dialog) => {
        const row = element("div", "knowledge-dialog");
        const head = element("div", "knowledge-dialog-head");
        head.append(element("span", "knowledge-field-value", dialog.name));
        if (dialog.spots.length) head.append(this._knowledgeSpotsButton(cardId, dialog.spots));
        row.append(head, ...conditionLines(dialog.alternatives));
        return row;
      }),
    );
    return list;
  },

  _refreshKnowledgeDetail() {
    const box = document.getElementById("knowledge-detail-learned");
    if (box) box.checked = this._knowledge.learned.has(this._knowledgeCardId);
  },

  // Opens mentalcard.dbss in the Files view on the card's row.
  async _openKnowledgeInFiles(cardId) {
    const { path, name } = await window.pywebview.api.client_file_name("gamecommondata/binary/mentalcard.dbss");
    this.switchView("files");
    await this._selectFile(path, name, "parsed");
    // Another file was picked while the table loaded.
    if (this._selectedPath !== path) return;
    if (this._activeTab !== "parsed") this.switchTab("parsed", { isSaved: false });
    const row = await window.pywebview.api.get_knowledge_card_row(cardId);
    if (row !== null && this._selectedPath === path) await this._showParsedRecord(row);
  },
};
