"use strict";

// What the Knowledge view computes from the tree of get_knowledge()
// (knowledge_tree.py), without touching the page: counts, energy and which
// themes and cards the search and filters let through.

// Lowest first, with the Ecology points one card gives. Trade cards have
// grades too, but no points.
const GRADE_POINTS = { C: 1, B: 1, A: 2, "A+": 5, S: 10 };
export const GRADES = Object.keys(GRADE_POINTS);
export const ECOLOGY_THEME_ID = 10001;

// A card marked as not learned keeps its grade for later, but does not show it.
export function gradeOf({ learned, grades }, cardId) {
  return learned.has(cardId) ? (grades.get(cardId) ?? null) : null;
}

const TOP_GRADE = GRADES.at(-1);
export const NO_GRADE = "none";
// The grade filter's choices, each with the grades it lets through (null for
// none): no grade, or below one, which a card without a grade is too. Nothing
// but no grade is below the lowest. Cards that cannot have a grade are only in
// without a choice.
export const GRADE_FILTERS = {
  [NO_GRADE]: (grade) => grade === null,
  ...Object.fromEntries(
    GRADES.slice(1)
      .reverse()
      .map((limit) => [limit, (grade) => GRADES.indexOf(grade) < GRADES.indexOf(limit)]),
  ),
};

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

function ownPoints(theme, progress) {
  if (!theme.isGraded) return { points: 0, pointsTotal: 0 };
  return {
    points: theme.cards.reduce((all, card) => all + (GRADE_POINTS[gradeOf(progress, card.id)] ?? 0), 0),
    pointsTotal: theme.cards.length * GRADE_POINTS[TOP_GRADE],
  };
}

function sum(stats) {
  return stats.reduce(
    (all, one) => ({
      learned: all.learned + one.learned,
      total: all.total + one.total,
      energy: all.energy + one.energy,
      energyTotal: all.energyTotal + one.energyTotal,
      points: all.points + one.points,
      pointsTotal: all.pointsTotal + one.pointsTotal,
    }),
    { learned: 0, total: 0, energy: 0, energyTotal: 0, points: 0, pointsTotal: 0 },
  );
}

// {all, byTheme}: learned / total cards, earned / total energy and Ecology
// points, over the whole tree and at or below each theme.
export function knowledgeStats(roots, progress) {
  const { learned } = progress;
  const byTheme = new Map();
  const visit = (theme, hasPoints) => {
    const own = theme.cards.filter((card) => learned.has(card.id)).length;
    const energy = ownEnergy(theme, own);
    const stats = sum([
      {
        learned: own,
        total: theme.cards.length,
        energy: energy.earned,
        energyTotal: energy.total,
        ...(hasPoints ? ownPoints(theme, progress) : { points: 0, pointsTotal: 0 }),
      },
      ...theme.children.map((child) => visit(child, hasPoints)),
    ]);
    byTheme.set(theme.id, stats);
    return stats;
  };
  return { all: sum(roots.map((root) => visit(root, root.id === ECOLOGY_THEME_ID))), byTheme };
}

// The part of the tree that `query` (lower case; a part of a name, or a whole
// card id) and the filters show: {theme, isOpen, children, cards}. A theme
// whose own name matches keeps all its cards and stays closed; a theme opens
// for a match below it.
export function visibleTree(roots, { query, onlyMissing, onlyPositioned, gradeFilter, progress }) {
  const hasGrade = GRADE_FILTERS[gradeFilter];
  const isKept = (card, theme) =>
    (!onlyMissing || !progress.learned.has(card.id)) &&
    (!onlyPositioned || card.spots.length > 0) &&
    (!hasGrade || (theme.isGraded && hasGrade(gradeOf(progress, card.id))));
  const isMatch = (card) => card.name.toLocaleLowerCase().includes(query) || String(card.id) === query;

  const visit = (theme, isInMatch) => {
    const isNamed = query !== "" && theme.name.toLocaleLowerCase().includes(query);
    const showsAll = query === "" || isInMatch || isNamed;
    const children = theme.children.map((child) => visit(child, isInMatch || isNamed)).filter(Boolean);
    const cards = theme.cards.filter((card) => isKept(card, theme) && (showsAll || isMatch(card)));
    if (!children.length && !cards.length) return null;
    const hasMatchBelow = query !== "" && (children.some((child) => child.hasMatch) || cards.some(isMatch));
    return { theme, isOpen: hasMatchBelow, hasMatch: hasMatchBelow || isNamed, children, cards };
  };
  return roots.map((root) => visit(root, false)).filter(Boolean);
}
