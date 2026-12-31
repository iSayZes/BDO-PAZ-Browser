"use strict";

// Back and Forward through the files opened in the Files view, and through the
// links between rows of one table. A place is {path, name, icon, view}; `view`
// is what the preview showed when the place was left, null until then. The
// sort is not part of it: the app keeps one per file.
const MAX_PLACES = 100;
const MOUSE_BACK = 3;
const MOUSE_FORWARD = 4;

let _places = [];
let _placeIndex = -1;

export const historyMethods = {
  _setupHistory() {
    document.addEventListener("keydown", (event) => {
      if (!event.altKey || event.ctrlKey || event.shiftKey || event.metaKey) return;
      if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") return;
      event.preventDefault();
      if (event.key === "ArrowLeft") this.goBack();
      else this.goForward();
    });
    document.addEventListener("mouseup", (event) => {
      if (event.button !== MOUSE_BACK && event.button !== MOUSE_FORWARD) return;
      event.preventDefault();
      if (event.button === MOUSE_BACK) this.goBack();
      else this.goForward();
    });
  },

  goBack() {
    return this._goToPlace(_placeIndex - 1);
  },

  goForward() {
    return this._goToPlace(_placeIndex + 1);
  },

  // Another PAZ folder: its files are not those of the places.
  _clearHistory() {
    _places = [];
    _placeIndex = -1;
    this._syncHistoryButtons();
  },

  // Called by _selectFile before it drops the shown file. Opening the file of
  // the current place (a reload, or a step through the history) adds nothing.
  _visitFile(path, name, icon) {
    if (_places[_placeIndex]?.path === path) return;
    this._addPlace({ path, name, icon, view: null });
  },

  // Called before a link moves to another row of the open file.
  _visitRow() {
    const place = _places[_placeIndex];
    if (place) this._addPlace({ ...place, view: null });
  },

  // A new place drops the ones that Forward led to.
  _addPlace(place) {
    this._savePlaceView();
    _places = [..._places.slice(0, _placeIndex + 1), place].slice(-MAX_PLACES);
    _placeIndex = _places.length - 1;
    this._syncHistoryButtons();
  },

  _savePlaceView() {
    const place = _places[_placeIndex];
    // Still loading: the preview shows nothing of this place yet.
    if (!place || place.path !== this._selectedPath || this._hexHtml === null) return;
    const content = document.getElementById("preview-content");
    const rows = [...content.querySelectorAll("table tbody tr")];
    const marked = content.querySelector("tr.selected-row") ?? content.querySelector("tr.search-match");
    const view = {
      tab: this._activeTab,
      parsedPage: this._parsedPage,
      hexPage: this._hexPage,
      row: rows.indexOf(marked),
      top: content.scrollTop,
      left: content.scrollLeft,
    };
    _places = _places.with(_placeIndex, { ...place, view });
  },

  async _goToPlace(index) {
    if (!this._isFilesView() || !_places[index]) return;
    this._savePlaceView();
    _placeIndex = index;
    this._syncHistoryButtons();

    const { path, name, icon, view } = _places[index];
    if (path !== this._selectedPath || this._hexHtml === null) {
      const load = this._selectFile(path, name, icon);
      const seq = this._selectSeq;
      await load;
      if (seq !== this._selectSeq) return;
    }
    if (view && this._hexHtml !== null) await this._restoreView(index, view);
  },

  async _restoreView(index, view) {
    const seq = this._selectSeq;
    this._openSavedTab(view.tab);
    if (this._activeTab !== view.tab) return;
    if (view.tab === "parsed" && view.parsedPage !== this._parsedPage) await this._gotoParsedPage(view.parsedPage);
    else if (view.tab === "hex" && view.hexPage !== this._hexPage) await this._gotoHexPage(view.hexPage);
    // Another file, place or tab was picked while the page loaded.
    if (seq !== this._selectSeq || index !== _placeIndex || this._activeTab !== view.tab) return;

    if (view.tab === "parsed" && view.row >= 0) this._highlightParsedRow(view.row);
    const content = document.getElementById("preview-content");
    content.scrollTop = view.top;
    content.scrollLeft = view.left;
  },

  _syncHistoryButtons() {
    document.getElementById("btn-back").disabled = _placeIndex <= 0;
    document.getElementById("btn-forward").disabled = _placeIndex >= _places.length - 1;
  },
};
