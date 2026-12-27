"use strict";

// What the Knowledge view computes from the tree of get_knowledge()
// (knowledge_tree.py), without touching the page: counts, energy and which
// themes and cards the search and filters let through.

// Theme id -> {theme, parent}, for every theme of the tree.
export function indexThemes(roots) {
  const byId = new Map();
  const add = (theme, parent) => {
    byId.set(theme.id, { theme, parent });
    theme.children.forEach((child) => add(child, theme));
  };
  roots.forEach((root) => add(root, null));
  return byId;
}

// Card id -> {card, theme}.
export function indexCards(themesById) {
  const byId = new Map();
  themesById.forEach(({ theme }) => theme.cards.forEach((card) => byId.set(card.id, { card, theme })));
  return byId;
}

// The theme and everything above it, root first.
export function themePath(themesById, themeId) {
  const path = [];
  for (let entry = themesById.get(themeId); entry; entry = themesById.get(entry.parent?.id)) path.unshift(entry.theme);
  return path;
}

export function cardsBelow(theme) {
  return [...theme.children.flatMap(cardsBelow), ...theme.cards];
}

// A theme's energy counts its own cards only; the tiers ascend and each holds the total so far.
function ownEnergy(theme, learnedCount) {
  const reached = theme.tiers.filter((tier) => learnedCount >= tier.need);
  return { earned: reached.at(-1)?.energy ?? 0, total: theme.tiers.at(-1)?.energy ?? 0 };
}

function sum(stats) {
  return stats.reduce(
    (all, one) => ({
      learned: all.learned + one.learned,
      total: all.total + one.total,
      energy: all.energy + one.energy,
      energyTotal: all.energyTotal + one.energyTotal,
    }),
    { learned: 0, total: 0, energy: 0, energyTotal: 0 },
  );
}

// {all, byTheme}: learned / total cards and earned / total energy, over the
// whole tree and at or below each theme.
export function knowledgeStats(roots, learned) {
  const byTheme = new Map();
  const visit = (theme) => {
    const own = theme.cards.filter((card) => learned.has(card.id)).length;
    const energy = ownEnergy(theme, own);
    const stats = sum([
      { learned: own, total: theme.cards.length, energy: energy.earned, energyTotal: energy.total },
      ...theme.children.map(visit),
    ]);
    byTheme.set(theme.id, stats);
    return stats;
  };
  return { all: sum(roots.map(visit)), byTheme };
}

// The part of the tree that `query` (lower case; a part of a name, or a whole
// card id) and the filters show: {theme, isOpen, children, cards}. A theme
// whose own name matches keeps all its cards and stays closed; a theme opens
// for a match below it.
export function visibleTree(roots, { query, onlyMissing, onlyPositioned, learned }) {
  const isKept = (card) => (!onlyMissing || !learned.has(card.id)) && (!onlyPositioned || card.spots.length > 0);
  const isMatch = (card) => card.name.toLocaleLowerCase().includes(query) || String(card.id) === query;

  const visit = (theme, isInMatch) => {
    const isNamed = query !== "" && theme.name.toLocaleLowerCase().includes(query);
    const showsAll = query === "" || isInMatch || isNamed;
    const children = theme.children.map((child) => visit(child, isInMatch || isNamed)).filter(Boolean);
    const cards = theme.cards.filter((card) => isKept(card) && (showsAll || isMatch(card)));
    if (!children.length && !cards.length) return null;
    const hasMatchBelow = query !== "" && (children.some((child) => child.hasMatch) || cards.some(isMatch));
    return { theme, isOpen: hasMatchBelow, hasMatch: hasMatchBelow || isNamed, children, cards };
  };
  return roots.map((root) => visit(root, false)).filter(Boolean);
}
