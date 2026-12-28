"use strict";

// Pinned columns of a parsed table. `table()` (handlers/_common/html.py) puts
// them first and gives column N's cells `left: var(--pin-N, auto)`; this sets
// the variables from the measured widths. Without its variable a cell scrolls.

// Pinned columns past this share of the preview's width scroll with the
// rest, so there is always room to read the other columns.
const MAX_PINNED_SHARE = 0.5;

function layoutPins(table, content) {
  const padding = parseFloat(getComputedStyle(content).paddingLeft) || 0;
  const maxWidth = content.clientWidth * MAX_PINNED_SHARE;
  const widths = [...table.querySelectorAll("thead th.pinned")].map((th) => th.offsetWidth);
  let used = 0;
  let isFull = false;
  widths.forEach((width, index) => {
    isFull = isFull || used + width > maxWidth;
    // Sticky offsets count from inside the padding; the cells go over it.
    if (isFull) table.style.removeProperty(`--pin-${index}`);
    else table.style.setProperty(`--pin-${index}`, `${used - padding}px`);
    used += width;
  });
}

export const tablePinMethods = {
  // Widths change with the window, the dividers and the page's icons.
  _setupTablePins() {
    const content = document.getElementById("preview-content");
    this._pinObserver = new ResizeObserver(() => {
      content.querySelectorAll(".data-table").forEach((table) => layoutPins(table, content));
    });
  },

  // Called for each parsed page; the observer reports once right away.
  _initTablePins(container) {
    this._pinObserver.disconnect();
    if (!container.querySelector("th.pinned")) return;
    this._pinObserver.observe(container);
    container.querySelectorAll(".data-table").forEach((table) => this._pinObserver.observe(table));
  },
};
