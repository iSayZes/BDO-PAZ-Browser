"use strict";

import { element } from "../core/dom.js";
import { iconSvg } from "../core/icons.js";
import { t } from "../core/i18n.js";
import { conditionLines, questLink } from "./knowledge-detail.js";
import { cardsBelow, themePath } from "./knowledge-model.js";
import { countBy } from "./map-filters.js";

// The knowledge cards on the Map view (knowledge_tree.py): a red dot where a
// card is still missing, a green one where it is learned. The Filters panel's
// Knowledge card has a row for the missing cards of each top theme and one for
// all learned cards. All start off. The card selected
// here or in the Knowledge view has a marker of its own at each of its spots,
// whatever the filters. A click on a dot lists its cards in a popup, where one
// of several is picked. A card has a dot at every spot it can be had at, and
// cards at the same spot share one dot, red while a shown one is missing.

const FILTER_ID = "knowledge";
const MISSING_KEY = "missing";
const LEARNED_KEY = "learned";
// The filter key of a top theme's missing cards; learned ones have LEARNED_KEY.
const themeKey = (themeId) => `theme:${themeId}`;
const COLORS = { [MISSING_KEY]: "#e5484d", [LEARNED_KEY]: "#46c266" };
const DOT_STYLE = { radius: 5, weight: 1.5, color: "#121316", fillOpacity: 1, bubblingMouseEvents: false };
const SELECTED_SIZE = 22;
// The dots are one canvas, which takes the mouse from everything under it, so
// it lies under the node icons (z-index 590, map-nodes.js) and over their links.
const DOT_PANE = "map-knowledge";
const DOT_PANE_Z_INDEX = 585;
// "Show on map" zooms in to at least this level for one spot, and to at most
// this one to fit several.
const FOCUS_ZOOM = 7;
const FOCUS_PADDING_PX = [60, 60];
const POPUP_WIDTH_PX = 340;

function latLngOf([x, z]) {
  return L.latLng(z, x);
}

// An NPC's spawn can be some cm off the spot the card has for it (knowledge_sources.py).
function nearestSpot(spots, [x, z]) {
  const distance = (spot) => Math.hypot(spot[0] - x, spot[1] - z);
  return spots.reduce((best, spot) => (distance(spot) < distance(best) ? spot : best));
}

function swatch(color) {
  const icon = element("span", "map-filter-icon map-filter-symbol");
  const dot = element("span", "map-knowledge-swatch");
  dot.style.background = color;
  icon.append(dot);
  return icon;
}

export const mapKnowledgeMethods = {
  // Called once per Leaflet map.
  _addMapKnowledgeLayer(map) {
    map.createPane(DOT_PANE).style.zIndex = String(DOT_PANE_Z_INDEX);
    // spots: "x,z" -> {spot, cards, dot}; selected: the purple markers; popup:
    // the open one, over popupSpot; isLoaded: the cards are in, or could not be read.
    this._mapKnowledge = {
      layer: L.layerGroup().addTo(map),
      renderer: L.canvas({ pane: DOT_PANE, padding: 0.3 }),
      spots: new Map(),
      selected: L.layerGroup().addTo(map),
      popup: null,
      popupSpot: null,
      isLoaded: false,
    };
    // A click beside every pin deselects. Leaflet sends none after a drag, and
    // pins keep theirs to themselves (bubblingMouseEvents).
    map.on("click", () => {
      if (this._knowledgeCardId !== null) this._showKnowledgeCard(null);
    });
  },

  async _loadMapKnowledge() {
    const mapKnowledge = this._mapKnowledge;
    let knowledge = null;
    try {
      knowledge = await this._loadKnowledge();
    } catch {
      // The map works without its knowledge layer.
    }
    if (!mapKnowledge || mapKnowledge !== this._mapKnowledge) return;
    mapKnowledge.isLoaded = true;
    if (!knowledge) return;
    // Its names are those of the language before.
    mapKnowledge.popup?.remove();
    mapKnowledge.layer.clearLayers();
    mapKnowledge.spots = this._mapKnowledgeSpots(knowledge, mapKnowledge.renderer);
    this._applyMapKnowledgeFilter();
    this._drawSelectedKnowledge();
    this._focusSelectedKnowledge();
  },

  _mapKnowledgeSpots({ cardsById }, renderer) {
    const spots = new Map();
    cardsById.forEach(({ card }) => {
      card.spots.forEach((spot) => {
        const key = spot.join();
        if (spots.has(key)) spots.get(key).cards.push(card);
        else spots.set(key, { spot, cards: [card] });
      });
    });
    spots.forEach((entry) => {
      entry.dot = L.circleMarker(latLngOf(entry.spot), { ...DOT_STYLE, renderer }).on("click", () =>
        this._openMapKnowledgePopup(entry, this._shownMapKnowledge(entry.cards)),
      );
    });
    return spots;
  },

  _knowledgeStateOf(card) {
    return this._knowledge.learned.has(card.id) ? LEARNED_KEY : MISSING_KEY;
  },

  // The key of the one Filters row the card is under.
  _knowledgeFilterKeyOf(card) {
    if (this._knowledgeStateOf(card) === LEARNED_KEY) return LEARNED_KEY;
    const { cardsById, themesById } = this._knowledge;
    return themeKey(themePath(themesById, cardsById.get(card.id).theme.id)[0].id);
  },

  // The Filters panel's Knowledge rows: the missing cards of each top theme that
  // has a card on the map, in the game's order and colours, then every learned card.
  _mapKnowledgeFilterRows() {
    if (!this._knowledge || !this._mapKnowledge) return [];
    const isPlaced = (card) => card.spots.length > 0;
    const placed = [...this._knowledge.cardsById.values()].map(({ card }) => card).filter(isPlaced);
    const counts = countBy(placed.map((card) => ({ key: this._knowledgeFilterKeyOf(card) })), "key");
    const row = (key, label, color) => ({ key, label, count: counts.get(key) ?? 0, icon: swatch(color) });
    return [
      ...this._knowledge.roots
        .filter((root) => cardsBelow(root).some(isPlaced))
        .map((root) => row(themeKey(root.id), root.name, root.color)),
      row(LEARNED_KEY, t("map.knowledge.learned"), COLORS[LEARNED_KEY]),
    ];
  },

  _mapKnowledgeShownCount() {
    return this._mapKnowledgeFilterRows()
      .filter((row) => this._isMapFilterShown(FILTER_ID, row.key))
      .reduce((sum, row) => sum + row.count, 0);
  },

  // The cards whose row the Filters panel shows.
  _shownMapKnowledge(cards) {
    return cards.filter((card) => this._isMapFilterShown(FILTER_ID, this._knowledgeFilterKeyOf(card)));
  },

  // The Filters panel turned a row on or off; an open popup would still list its cards.
  _onMapKnowledgeFilter() {
    this._mapKnowledge?.popup?.remove();
    this._applyMapKnowledgeFilter();
  },

  // Adds, removes and recolours the dots after a filter or a learned card changed.
  _applyMapKnowledgeFilter() {
    if (!this._mapKnowledge || !this._knowledge) return;
    const { layer, spots } = this._mapKnowledge;
    spots.forEach(({ cards, dot }) => {
      const shown = this._shownMapKnowledge(cards).map((card) => this._knowledgeStateOf(card));
      if (!shown.length) {
        layer.removeLayer(dot);
        return;
      }
      dot.setStyle({ fillColor: COLORS[shown.includes(MISSING_KEY) ? MISSING_KEY : LEARNED_KEY] });
      if (!layer.hasLayer(dot)) layer.addLayer(dot);
    });
  },

  // After cards were marked learned or not, on either view.
  _refreshMapKnowledge() {
    if (!this._mapKnowledge) return;
    this._applyMapKnowledgeFilter();
    if (this._mapNodes) this._renderMapFilters();
  },

  // A marker at every spot of the selected card, or at the popup's spot while
  // none of its cards is picked, and the picked card's border in the popup.
  _drawSelectedKnowledge() {
    const mapKnowledge = this._mapKnowledge;
    if (!mapKnowledge || !this._knowledge) return;
    mapKnowledge.selected.clearLayers();
    const card = this._knowledge.cardsById.get(this._knowledgeCardId)?.card;
    const spots = card?.spots ?? (mapKnowledge.popupSpot ? [mapKnowledge.popupSpot] : []);
    spots.forEach((spot) => {
      L.marker(latLngOf(spot), {
        icon: L.divIcon({ className: "map-knowledge-selected", iconSize: [SELECTED_SIZE, SELECTED_SIZE] }),
        zIndexOffset: 1000,
        keyboard: false,
      })
        .on("click", () => this._onSelectedKnowledgeMarker(spot))
        .addTo(mapKnowledge.selected);
    });
    document.querySelectorAll(".map-knowledge-popup-card").forEach((row) => {
      const isPicked = Number(row.dataset.card) === this._knowledgeCardId;
      row.classList.toggle("picked", isPicked);
      row.querySelector(".map-knowledge-popup-name").setAttribute("aria-pressed", String(isPicked));
    });
  },

  // The shown cards there; the selected one when the filters leave no other.
  _onSelectedKnowledgeMarker(spot) {
    const entry = this._mapKnowledge.spots.get(spot.join());
    const shown = this._shownMapKnowledge(entry.cards);
    this._openMapKnowledgePopup(entry, shown.length ? shown : entry.cards.filter((card) => card.id === this._knowledgeCardId));
  },

  // Lists `cards` over the spot. A card selected before stays picked when it is
  // listed, and one alone is picked; of several others none is, until a click.
  _openMapKnowledgePopup({ spot }, cards) {
    if (!cards.length) return;
    const mapKnowledge = this._mapKnowledge;
    const box = element("div", "map-knowledge-popup");
    const details = cards.map(() => ({ origin: element("span", "map-knowledge-popup-origin"), rows: element("div") }));
    box.append(...cards.map((card, i) => this._mapKnowledgePopupCard(card, details[i])));
    const content = element("div");
    content.append(box, element("div", "map-pin-popup-coords", this._mapCoords(...spot)));
    const popup = L.popup({ className: "map-pin-popup map-knowledge-popup-frame", maxWidth: POPUP_WIDTH_PX, minWidth: POPUP_WIDTH_PX })
      .setLatLng(latLngOf(spot))
      .setContent(content)
      .on("remove", () => {
        if (mapKnowledge.popup !== popup) return;
        mapKnowledge.popup = null;
        mapKnowledge.popupSpot = null;
        this._drawSelectedKnowledge();
      })
      .openOn(this._leafletMap);
    mapKnowledge.popup = popup;
    mapKnowledge.popupSpot = spot;

    const isListed = cards.some((card) => card.id === this._knowledgeCardId);
    if (isListed) this._drawSelectedKnowledge();
    else this._showKnowledgeCard(cards.length === 1 ? cards[0].id : null);
    this._scrollToPickedKnowledge(box);
    this._fillMapKnowledgePopup(popup, spot, cards, details);
  },

  _scrollToPickedKnowledge(box) {
    const picked = box.querySelector(".picked");
    if (picked) box.scrollTop = picked.offsetTop - box.offsetTop;
  },

  // How to get each card here and from which NPC, once read.
  async _fillMapKnowledgePopup(popup, spot, cards, details) {
    let found;
    try {
      found = await window.pywebview.api.get_knowledge_spot(...spot, cards.map((card) => card.id));
    } catch {
      // The popup keeps the names and the boxes.
      return;
    }
    if (!popup.isOpen()) return;
    cards.forEach((card, i) => {
      const { origin, obtainHtml, givers, quests } = found[card.id];
      details[i].origin.textContent = t(`map.knowledge.origin.${origin}`);
      if (obtainHtml) {
        const obtain = element("div", "map-knowledge-popup-obtain");
        // Markup pa_html() escaped.
        obtain.innerHTML = obtainHtml;
        details[i].rows.append(obtain);
      }
      givers.forEach((giver) => {
        const npc = t("map.knowledge.npc", { name: giver.name, id: giver.characterId });
        details[i].rows.append(...conditionLines(giver.alternatives), element("div", "map-knowledge-popup-npc", npc));
      });
      quests.forEach((quest) => {
        const npc = t("map.knowledge.npc", { name: quest.characterName, id: quest.characterId });
        details[i].rows.append(questLink(quest), element("div", "map-knowledge-popup-npc", npc));
      });
    });
    popup.update();
    // The rows above it grew.
    this._scrollToPickedKnowledge(popup.getElement().querySelector(".map-knowledge-popup"));
  },

  // One card: its top theme and where its place comes from, its state and name,
  // its grade, a learned box and a button to its place in the Knowledge view, then how to
  // get it. `details` are the parts filled once read. A click elsewhere picks it.
  _mapKnowledgePopupCard(card, details) {
    const { theme } = this._knowledge.cardsById.get(card.id);
    const [root] = themePath(this._knowledge.themesById, theme.id);
    const rootName = element("span", "map-knowledge-popup-root", root.name);
    rootName.style.color = root.color;
    const top = element("div", "map-knowledge-popup-top");
    top.append(rootName, details.origin);

    const state = element("span", "map-knowledge-popup-state");
    const showState = () => {
      state.style.background = COLORS[this._knowledgeStateOf(card)];
    };
    showState();
    const box = element("input");
    box.type = "checkbox";
    box.checked = this._knowledge.learned.has(card.id);
    box.title = t("knowledge.learnedLabel", { name: card.name });
    box.setAttribute("aria-label", box.title);
    box.addEventListener("change", () => {
      this._setKnowledgeLearned([card.id], box.checked);
      showState();
    });
    const open = element("button", "map-knowledge-popup-open");
    open.type = "button";
    open.innerHTML = iconSvg("knowledge");
    open.title = t("map.knowledge.open");
    open.setAttribute("aria-label", open.title);
    open.addEventListener("click", () => this._revealKnowledgeCard(card.id));
    const name = element("button", "map-knowledge-popup-name", card.name);
    name.type = "button";
    name.append(element("span", "map-knowledge-popup-id", ` (${card.id})`));

    const head = element("div", "map-knowledge-popup-head");
    const grades = this._knowledgeGradeSelects(card);
    grades.forEach((select) =>
      select.addEventListener("change", () => {
        box.checked = this._knowledge.learned.has(card.id);
        showState();
      }),
    );
    head.append(state, name, ...grades, box, open);
    const row = element("div", "map-knowledge-popup-card");
    row.dataset.card = card.id;
    row.append(top, head, details.rows);
    row.addEventListener("click", (event) => {
      if (event.target !== box && !open.contains(event.target)) this._showKnowledgeCard(card.id);
    });
    return row;
  },

  // "Show on map" of the Knowledge view: the card's popup opens at the first of
  // `spots`, which are those of one NPC, else all of the card's. Without a built
  // map the Map view asks to build it, and the card shows once it is there.
  _showKnowledgeOnMap(cardId, spots = this._knowledge.cardsById.get(cardId).card.spots) {
    this._showKnowledgeCard(cardId);
    this._knowledgeFocusSpots = spots;
    this._mapKnowledge?.popup?.remove();
    this.switchView("map");
    this._focusSelectedKnowledge();
  },

  _focusSelectedKnowledge() {
    const spots = this._knowledgeFocusSpots;
    if (!spots || !this._mapKnowledge || this._activeView !== "map") return;
    this._knowledgeFocusSpots = null;
    const map = this._leafletMap;
    // Not animated: the popup would open while the map still moves.
    if (spots.length === 1) map.setView(latLngOf(spots[0]), Math.max(map.getZoom(), FOCUS_ZOOM), { animate: false });
    else map.fitBounds(L.latLngBounds(spots.map(latLngOf)), { maxZoom: FOCUS_ZOOM, padding: FOCUS_PADDING_PX, animate: false });

    const card = this._knowledge?.cardsById.get(this._knowledgeCardId)?.card;
    if (!card?.spots.length) return;
    const entry = this._mapKnowledge.spots.get(nearestSpot(card.spots, spots[0]).join());
    if (!entry) return;
    // The card asked for is listed whatever the filters.
    this._openMapKnowledgePopup(entry, entry.cards.filter((one) => one === card || this._shownMapKnowledge([one]).length));
  },
};
