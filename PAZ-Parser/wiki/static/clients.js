// The index page's client picker: a graph of the docs per client with a slider over it.
// CLIENTS comes from clients.js in the site root, written by PAZ-Parser/wiki/client_index.py.
var PazClients = (function () {
  "use strict";
  var W = PazWiki;
  var AXIS = CLIENTS.axis;
  var GRAPH_HEIGHT = 100;
  // Ticks closer than this share of the axis would overlap.
  var TICK_GAP = 0.05;
  // The codes of client_index.py; a layout number is 1 or higher.
  var STATES = { "0": "nofile", "-1": "nolayout", "-2": "unchecked" };
  var pages = Object.keys(CLIENTS.docs);
  var results = {};
  // Per page the [known, unknown] bytes on each client of the axis, null where they were not counted.
  var bytes = {};
  // Docs per client. `known` and `unknown` split the docs that read it by whether their layout has an unknown_* field.
  var counts = AXIS.map(function () { return { known: 0, unknown: 0, nolayout: 0, nofile: 0, unchecked: 0 }; });
  // The graph's areas, from the bottom up.
  var STACK = ["known", "unknown", "nolayout", "unchecked"];
  var selected = 0;
  var onChange = function () {};

  function byId(id) { return document.getElementById(id); }
  function stateOf(code) { return STATES[code] || "reads"; }

  function hasUnknownField(page, layout) {
    var size = CLIENTS.docs[page].sizes[layout];
    return !size || size[3];
  }

  function kindOf(page, code) {
    var state = stateOf(code);
    if (state !== "reads") return state;
    return hasUnknownField(page, code) ? "unknown" : "known";
  }

  function decode() {
    pages.forEach(function (page) {
      var codes = [];
      CLIENTS.docs[page].runs.forEach(function (run) {
        for (var i = 0; i < run[0]; i++) codes.push(run[1]);
      });
      results[page] = codes;
      bytes[page] = [];
      CLIENTS.docs[page].bytes.forEach(function (run) {
        for (var i = 0; i < run[0]; i++) bytes[page].push(run.length > 1 ? [run[1], run[2]] : null);
      });
      codes.forEach(function (code, index) { counts[index][kindOf(page, code)]++; });
    });
  }

  // What the selected client has for a doc; null when the doc names no client.
  function at(f) {
    var codes = results[f.page];
    if (!codes) return null;
    var code = codes[selected], state = stateOf(code);
    // The client's own bytes, else those of the newest client the layout fits.
    var own = bytes[f.page][selected];
    var size = state === "reads" ? CLIENTS.docs[f.page].sizes[code] : null;
    // Files no layout reads are unknown from the first byte to the last.
    if (state === "nolayout" && own) size = [own[0], own[1], AXIS[selected], true];
    return {
      state: state,
      layout: state === "reads" ? code : null,
      hasLayouts: Object.keys(CLIENTS.docs[f.page].sizes).length > 1,
      size: size ? {
        known: own ? own[0] : size[0],
        unknown: own ? own[1] : size[1],
        client: own ? AXIS[selected] : size[2],
        hasUnknownField: size[3]
      } : null
    };
  }

  // The nearest client of the axis; the newer one on a tie.
  function nearest(client) {
    var best = 0;
    AXIS.forEach(function (other, index) {
      if (Math.abs(other - client) < Math.abs(AXIS[best] - client)) best = index;
    });
    return best;
  }

  // A stepped area from `low` to `high` (docs per client), one step per client.
  function area(cls, low, high) {
    var top = "", bottom = "";
    AXIS.forEach(function (_, i) {
      top += (i ? "L" : "M") + (i - 0.5) + " " + high(counts[i]) + "L" + (i + 0.5) + " " + high(counts[i]);
      bottom = "L" + (i + 0.5) + " " + low(counts[i]) + "L" + (i - 0.5) + " " + low(counts[i]) + bottom;
    });
    return '<path class="' + cls + '" d="' + top + bottom + 'Z"/>';
  }

  function graph() {
    function y(n) { return (GRAPH_HEIGHT * (1 - n / pages.length)).toFixed(2); }
    var width = Math.max(AXIS.length - 1, 1);
    // The docs of a client in the first `n` areas of the stack.
    function below(count, n) { return STACK.slice(0, n).reduce(function (sum, kind) { return sum + count[kind]; }, 0); }
    function edge(n) { return function (count) { return y(below(count, n)); }; }
    return '<svg viewBox="0 0 ' + width + " " + GRAPH_HEIGHT + '" preserveAspectRatio="none" aria-hidden="true">' +
      STACK.map(function (kind, i) { return area(kind, edge(i), edge(i + 1)); }).join("") +
      "</svg>";
  }

  function ticks() {
    var last = AXIS.length - 1;
    if (!last) return tick(0, 0, "start", "live");
    var html = tick(0, 0, "start", "live") + tick(last, 1, "end", CLIENTS.years[AXIS[last]] || "");
    var previous = 0;
    Object.keys(CLIENTS.years).map(Number).sort(function (a, b) { return b - a; }).forEach(function (client) {
      var index = AXIS.indexOf(client), left = index / last;
      if (left - previous < TICK_GAP || 1 - left < TICK_GAP) return;
      previous = left;
      html += tick(index, left, "middle", CLIENTS.years[client]);
    });
    return html;
  }

  function tick(index, left, cls, sub) {
    return '<span class="cp-tick ' + cls + '" style="left:' + (left * 100).toFixed(3) + '%">' + AXIS[index] + "<small>" + sub + "</small></span>";
  }

  function countText(kind, n, text) {
    return '<span class="' + (n ? "" : "zero") + '"><i class="dot ' + kind + '"></i><b>' + W.num(n) + "</b> " + text + "</span>";
  }

  function renderSelected() {
    var count = counts[selected], client = AXIS[selected], slider = byId("cpSlider");
    slider.value = selected;
    slider.setAttribute("aria-valuetext", "Client " + client + ", " + (count.known + count.unknown) + " of " + pages.length + " docs read it, " + count.known + " fully known");
    byId("cpInput").value = client;
    byId("cpCounts").innerHTML =
      countText("known", count.known, "fully known") +
      countText("unknown", count.unknown, "with unknown fields") +
      countText("nolayout", count.nolayout, "no documented layout") +
      countText("nofile", count.nofile, "not in this client") +
      countText("unchecked", count.unchecked, "not tested (files not downloaded)");
    document.querySelectorAll("#clientPicker button[data-client]").forEach(function (btn) {
      btn.classList.toggle("active", Number(btn.dataset.client) === client);
    });
  }

  function saveToUrl() {
    var url = new URL(location.href);
    if (AXIS[selected] === CLIENTS.start) url.searchParams.delete("client");
    else url.searchParams.set("client", AXIS[selected]);
    // Some browsers refuse this on a page opened from disk; the picker works without it.
    try { history.replaceState(null, "", url); } catch (error) { console.warn("The client is not in the URL:", error); }
  }

  function select(index) {
    if (index === selected) { renderSelected(); return; }
    selected = index;
    renderSelected();
    onChange();
  }

  function shortcuts() {
    var newest = shortcut("Newest", AXIS[0]);
    return CLIENTS.start === AXIS[0] ? newest : newest + shortcut("Last full check", CLIENTS.start);
  }

  function shortcut(label, client) {
    return '<button type="button" data-client="' + client + '">' + label + ' <span class="seg-sub">' + client + "</span></button>";
  }

  function goToTyped() {
    var typed = parseInt(byId("cpInput").value, 10), note = byId("cpNote");
    if (isNaN(typed)) { note.textContent = ""; renderSelected(); return; }
    var index = nearest(typed);
    select(index);
    saveToUrl();
    note.textContent = AXIS[index] === typed ? "" : "No doc is checked against client " + typed + ", showing the nearest one.";
  }

  function bind() {
    var slider = byId("cpSlider");
    slider.addEventListener("input", function () { byId("cpNote").textContent = ""; select(Number(slider.value)); });
    // Only when the drag ends: browsers limit how often a page may change its URL.
    slider.addEventListener("change", saveToUrl);
    byId("cpInput").addEventListener("change", goToTyped);
    byId("cpShortcuts").addEventListener("click", function (ev) {
      var btn = ev.target.closest("button[data-client]");
      if (!btn) return;
      byId("cpNote").textContent = "";
      select(AXIS.indexOf(Number(btn.dataset.client)));
      saveToUrl();
    });
  }

  // Shows the picker; `changed` runs after each new client.
  function init(changed) {
    if (!AXIS.length) return;
    decode();
    var wanted = parseInt(new URLSearchParams(location.search).get("client"), 10);
    selected = nearest(isNaN(wanted) ? CLIENTS.start : wanted);
    byId("cpGraph").innerHTML = graph();
    byId("cpTicks").innerHTML = ticks();
    byId("cpShortcuts").innerHTML = shortcuts();
    byId("cpSlider").max = AXIS.length - 1;
    byId("clientPicker").hidden = false;
    renderSelected();
    bind();
    onChange = changed;
  }

  return {
    init: init,
    at: at,
    // [documented, shipped] for its .bss and its .dbss tables; null when the client's file list was not read.
    tables: function () { return AXIS.length ? CLIENTS.tables[selected] : null; },
    client: function () { return AXIS.length ? AXIS[selected] : null; },
    unchecked: function () { return AXIS.length ? counts[selected].unchecked : 0; }
  };
})();
