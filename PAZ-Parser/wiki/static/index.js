// The index page: summary, filters and the sortable table of every format doc.
(function () {
  "use strict";
  var W = PazWiki;
  var state = { q: "", ext: "", onlyQ: false, onlyIg: false, sort: "name", dir: 1 };

  // Known, Documented and Fully known count the picked client; the open questions and in-game checks belong to the docs, whatever the client.
  function renderSummary() {
    // The bytes and docs of files no layout reads; `total.unknown` holds the bytes too.
    var noLayout = { bytes: 0, docs: 0 };
    var total = { known: 0, unknown: 0 }, full = 0, sized = 0, isEstimate = false, oq = 0, ig = 0, withQ = 0, withIg = 0;
    FORMATS.forEach(function (f) {
      oq += f.oq; ig += f.ig;
      if (f.oq) withQ++;
      if (f.ig) withIg++;
      var found = PazClients.at(f);
      if (!found || !found.size) return;
      sized++;
      total.known += found.size.known;
      total.unknown += found.size.unknown;
      if (found.state === "nolayout") { noLayout.bytes += found.size.unknown; noLayout.docs++; }
      if (!found.size.hasUnknownField) full++;
      if (found.size.client !== PazClients.client()) isEstimate = true;
    });
    var s = W.share(total), hasBytes = total.known + total.unknown > 0;
    document.getElementById("summary").innerHTML =
      '<div class="sum overall"><span class="sum-label">Known</span>' +
      '<span class="sum-value"' + (hasBytes ? ' style="color:' + W.doneColor(s) + '">' + (s * 100).toFixed(1) + "%" : ">-") + "</span>" +
      W.bar(total.known, total.unknown - noLayout.bytes, noLayout.bytes) +
      '<span class="sum-sub">' + (hasBytes ? coveredText(total, noLayout, isEstimate) : "No game files checked yet") + "</span></div>" +
      documentedTile() +
      '<div class="sum"><span class="sum-label">Fully known</span><span class="sum-value">' + full + '<span class="sum-of"> of ' + W.num(sized) + "</span></span>" +
      '<span class="sum-sub">docs without an <code>unknown_*</code> field' + (sized ? " on client " + PazClients.client() : "") + "</span></div>" +
      '<div class="sum"><span class="sum-label">Open questions</span><span class="sum-value">' + oq + "</span>" +
      '<span class="sum-sub">in ' + withQ + " docs</span></div>" +
      '<div class="sum"><span class="sum-label">In-game checks</span><span class="sum-value">' + ig + "</span>" +
      '<span class="sum-sub">in ' + withIg + " docs</span></div>";
  }

  // An estimate when a doc's bytes were not counted on this client: the layout's bytes on its newest client stand in.
  function coveredText(total, noLayout, isEstimate) {
    var bytes = isEstimate
      ? "About " + megabytes(total.known) + " of " + megabytes(total.known + total.unknown) + " MB"
      : W.num(total.known) + " of " + W.num(total.known + total.unknown) + " bytes";
    return '<span title="' + (isEstimate ? "Sizes come from the newest client each layout fits" : "Counted in this client's files") + '">' +
      bytes + " in the files of the docs on client " + PazClients.client() + "</span>" +
      (noLayout.docs ? ', <span class="sum-warn">' + megabytes(noLayout.bytes) + " MB in " + noLayout.docs + (noLayout.docs === 1 ? " doc" : " docs") + " without a layout</span>" : "") +
      (PazClients.unchecked() ? ', <span class="sum-warn">' + PazClients.unchecked() + " docs not tested (files not downloaded)</span>" : "");
  }

  function megabytes(bytes) { return (bytes / 1e6).toFixed(1); }

  // How many of the picked client's .bss and .dbss tables have a doc.
  function documentedTile() {
    var tables = PazClients.tables(), value = "-", sub = "No file list for this client";
    if (tables) {
      var bss = tables[0], dbss = tables[1];
      value = W.num(bss[0] + dbss[0]) + '<span class="sum-of"> of ' + W.num(bss[1] + dbss[1]) + "</span>";
      sub = "tables of client " + PazClients.client() + ": .bss " + bss[0] + "/" + bss[1];
      // Client 3569 ships no .dbss table.
      if (dbss[1]) sub += ", .dbss " + dbss[0] + "/" + dbss[1];
    }
    return '<div class="sum"><span class="sum-label">Documented</span><span class="sum-value">' + value + "</span>" +
      '<span class="sum-sub">' + sub + "</span></div>";
  }

  function matches(f) {
    if (state.ext && f.ext !== state.ext) return false;
    if (state.onlyQ && !f.oq) return false;
    if (state.onlyIg && !f.ig) return false;
    if (!state.q) return true;
    var hay = (f.name + " " + f.others.join(" ") + " " + f.desc).toLowerCase();
    return hay.indexOf(state.q) !== -1;
  }

  // The share the table shows for a doc: the picked client's, or the doc's own when it names no client.
  // Null when there is none.
  function shownShare(f) {
    var found = PazClients.at(f);
    if (found) return found.size;
    return f.converted ? f : null;
  }

  // Sorted by known, docs without a share stay below the others in both directions, the ones not in the client last.
  function knownRank(f) {
    var found = PazClients.at(f);
    if (found && found.state === "nofile") return 2;
    return shownShare(f) ? 0 : 1;
  }
  function knownKey(f) {
    var shown = shownShare(f);
    return shown ? W.share(shown) : 0;
  }

  function compare(a, b) {
    var x, y;
    if (state.sort === "known") {
      var rank = knownRank(a) - knownRank(b);
      if (rank) return rank;
      x = knownKey(a); y = knownKey(b);
    }
    else if (state.sort === "oq") { x = a.oq; y = b.oq; }
    else if (state.sort === "ig") { x = a.ig; y = b.ig; }
    else return state.dir * W.sortName(a).localeCompare(W.sortName(b));
    if (x < y) return -state.dir;
    if (x > y) return state.dir;
    return W.sortName(a).localeCompare(W.sortName(b));
  }

  var STATE_CELLS = {
    nofile: '<span class="muted" title="None of the doc\'s files is in this client">not in client</span>',
    nolayout: '<span class="known-nolayout" title="The files are in this client, no layout of the doc reads them. All their bytes count as unknown.">no layout</span>',
    unchecked: '<span class="muted" title="No result for this client: the doc check has not read its files, mostly because their archives are not downloaded">not tested</span>'
  };

  function knownCell(f, found) {
    if (!f.converted) return '<span class="muted" title="Not in the layout format yet">not converted</span>';
    if (found && STATE_CELLS[found.state]) return STATE_CELLS[found.state];
    var shown = shownShare(f);
    if (!shown) return '<span class="muted">no sizes</span>';
    var s = W.share(shown);
    var layout = found && found.hasLayouts ? '<span class="known-layout">Layout ' + found.layout + "</span>" : "<span></span>";
    return '<div class="known-cell" title="' + W.shareTip(shown) + '">' + layout + W.bar(shown.known, shown.unknown) +
      '<span class="known-pct" style="color:' + W.doneColor(s) + '">' + Math.round(s * 100) + "%</span></div>";
  }

  function row(f) {
    var files = f.others.length
      ? '<div class="fmt-files">' + f.others.map(function (o) { return "<span>" + W.esc(o) + "</span>"; }).join("") + "</div>"
      : "";
    var found = PazClients.at(f);
    return "<tr" + (found && found.state === "nofile" ? ' class="absent"' : "") + '><td><a class="fmt-name" href="' + W.esc(f.page) + '">' + W.esc(f.name) + "</a>" + files +
      '</td><td class="desc">' + W.inline(f.desc) + '</td><td class="num">' + knownCell(f, found) + "</td>" +
      '<td class="num">' + W.countChip(f.oq, "q", "?", "open question", "open questions") + "</td>" +
      '<td class="num">' + W.countChip(f.ig, "ig", "⌖", "in-game check", "in-game checks") + "</td></tr>";
  }

  function render() {
    var shown = FORMATS.filter(matches).sort(compare);
    var body = document.querySelector("#index tbody");
    var parts = [];
    W.groups(shown).forEach(function (group) {
      if (group.divider) parts.push('<tr class="group-row' + (group.label ? "" : " blank") + '"><td colspan="5">' + W.esc(group.label) + "</td></tr>");
      parts.push(group.items.map(row).join(""));
    });
    body.innerHTML = shown.length
      ? parts.join("")
      : '<tr class="empty-row"><td colspan="5">No format matches these filters. Clear the search or a filter to see more.</td></tr>';
    document.getElementById("resultCount").textContent = shown.length === FORMATS.length
      ? FORMATS.length + " docs"
      : shown.length + " of " + FORMATS.length + " docs";
    document.querySelectorAll("#index th.sortable").forEach(function (th) {
      var on = th.dataset.sort === state.sort;
      th.setAttribute("aria-sort", on ? (state.dir === 1 ? "ascending" : "descending") : "none");
    });
  }

  function sortBy(key) {
    if (state.sort === key) state.dir = -state.dir;
    else { state.sort = key; state.dir = key === "name" || key === "known" ? 1 : -1; }
    render();
  }

  function init() {
    document.getElementById("q").addEventListener("input", function (ev) {
      state.q = ev.target.value.trim().toLowerCase();
      render();
    });
    document.getElementById("extFilter").addEventListener("click", function (ev) {
      var btn = ev.target.closest("button[data-ext]");
      if (!btn) return;
      state.ext = btn.dataset.ext;
      document.querySelectorAll("#extFilter button").forEach(function (b) { b.classList.toggle("active", b === btn); });
      render();
    });
    ["onlyQ", "onlyIg"].forEach(function (key) {
      var btn = document.getElementById(key);
      btn.addEventListener("click", function () {
        state[key] = !state[key];
        btn.setAttribute("aria-pressed", state[key] ? "true" : "false");
        render();
      });
    });
    var head = document.querySelector("#index thead");
    head.addEventListener("click", function (ev) {
      var th = ev.target.closest("th.sortable");
      if (th) sortBy(th.dataset.sort);
    });
    head.addEventListener("keydown", function (ev) {
      var th = ev.target.closest("th.sortable");
      if (!th || (ev.key !== "Enter" && ev.key !== " ")) return;
      ev.preventDefault();
      sortBy(th.dataset.sort);
    });
  }

  PazClients.init(function () { renderSummary(); render(); });
  renderSummary();
  init();
  render();
})();
