from __future__ import annotations

import json
import logging
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from .bdo_api_helpers import _DISK_VIRTUAL_PREFIX, _norm, file_row_fields
from .bdo_api_state import ApiState
from paz.bdo_payload_reader import read_entry_payload
from table_sort import positions_in_order
from ui_text import ui_text


def _build_needles(query: str, mode: str) -> list[bytes] | None:
    """Parse a search query into a list of byte sequences to search for.

    Returns None when the query is invalid for the given mode.
    For "string" mode, returns both UTF-8 and UTF-16-LE variants.
    For "hex" mode, returns a single bytes object.
    """
    if not query:
        return None
    if mode == "hex":
        hex_clean = query.replace(" ", "")
        if not hex_clean or len(hex_clean) % 2 != 0:
            return None
        try:
            return [bytes.fromhex(hex_clean)]
        except ValueError:
            return None
    # string mode
    needles = [query.encode("utf-8")]
    try:
        utf16 = query.encode("utf-16-le")
        if utf16 != needles[0]:
            needles.append(utf16)
    except Exception:
        pass
    return needles


_SEARCH_WORKERS = 8
_RESULT_BATCH = 20
# A missing archive fails every file in it; the first ones tell why.
_MAX_LOGGED_READ_FAILURES = 20


class SearchMixin(ApiState):
    """Content search methods, single-file and cross-file, for Api."""

    def search_content(self, path: str, query: str, mode: str, tab: str) -> dict:
        """Search file content.

        mode: "hex" | "string"
        tab:  "hex" | "parsed"
        Returns {"offsets": [...]} (byte offsets) for hex tab,
                {"record_indices": [...]} for parsed tab.
        """
        self._mark_activity()
        self._wait_for_folder_text()
        norm = _norm(path)

        if tab == "parsed":
            if self._cached_path != norm:
                return {"error": ui_text("errors.parsedNotCached")}
            if self._cached_data is None or self._cached_entry is None or self._cached_handler is None:
                return {"error": ui_text("errors.parsedNotCached")}
            args = (self._cached_data, self._cached_entry, self._cached_companions)
            indices = self._cached_handler.search_records(*args, query)
            if self._cached_sort is not None:
                # The UI pages through the sorted view, so report positions in it.
                order = self._cached_handler.sorted_order(*args, self._cached_sort)
                indices = positions_in_order(order, indices)
            return {"record_indices": indices, "total": len(indices)}

        return self._search_bytes(path, norm, query, mode)

    def find_record(self, path: str, field: str, value: str) -> dict:
        """Place of the first record whose `field` reads `value` in the shown order of the open table.

        For a link into another table (`data-action="open-record"`): the UI
        opens the file, then pages to this position. Values compare as text,
        so `"27265"` finds the integer 27265. `{"position": None}` when no
        record matches.
        """
        self._mark_activity()
        self._wait_for_folder_text()
        if self._cached_path != _norm(path) or self._cached_handler is None:
            return {"error": ui_text("errors.parsedNotCached")}
        if self._cached_data is None or self._cached_entry is None:
            return {"error": ui_text("errors.parsedNotCached")}
        args = (self._cached_data, self._cached_entry, self._cached_companions)
        records = self._cached_handler.all_records(*args)
        wanted = str(value)
        index = next((i for i, record in enumerate(records) if str(record.get(field)) == wanted), None)
        if index is None:
            return {"position": None}
        if self._cached_sort is not None:
            order = self._cached_handler.sorted_order(*args, self._cached_sort)
            index = positions_in_order(order, [index])[0]
        return {"position": index}

    def _search_bytes(self, path: str, norm: str, query: str, mode: str) -> dict:
        """Byte offsets of `query` in the open file or a loaded disk file, for the hex tab."""
        if self._cached_path == norm and self._cached_data is not None:
            data = self._cached_data
        elif path.startswith(_DISK_VIRTUAL_PREFIX + "/"):
            name = path[len(_DISK_VIRTUAL_PREFIX) + 1:]
            data = self._disk_companions.get(name)
            if data is None:
                return {"error": ui_text("errors.diskFileNotLoaded", name=name)}
        else:
            return {"error": ui_text("errors.fileNotCached")}

        needles = _build_needles(query, mode)
        if needles is None:
            return {"offsets": [], "total": 0}

        seen: set[int] = set()
        offsets: list[int] = []
        for needle in needles:
            start = 0
            while (idx := data.find(needle, start)) != -1:
                if idx not in seen:
                    seen.add(idx)
                    offsets.append(idx)
                start = idx + 1
        offsets.sort()

        return {"offsets": offsets, "total": len(offsets)}

    def search_all_files(self, query: str, mode: str, extensions: list[str] | None = None) -> dict:
        """Start a background cross-file content search.

        mode:       "hex" | "string"
        extensions: list of lowercase dotted extensions to scan, e.g. [".bss", ".dbss"].
                    Defaults to [".bss", ".dbss"].
        Scans only handled files when the handled-only setting is on.
        Fires app.onGlobalSearchDone(results) when complete.
        """
        self._wait_for_folder_text()
        if not self._entries or not self._paz_root:
            return {"error": ui_text("errors.noFolderLoaded")}

        needles = _build_needles(query, mode)
        if needles is None:
            return {"error": ui_text("errors.invalidSearchPattern")}

        exts = {e.lower() for e in (extensions or [".bss", ".dbss"])}
        candidates = [e for e in self._visible_entries() if Path(e.internal_path).suffix.lower() in exts]
        if not candidates:
            return {"error": ui_text("errors.noFilesMatchExtensions")}

        self._global_search_cancel.set()
        cancel = threading.Event()
        self._global_search_cancel = cancel

        def run() -> None:
            with self._busy():
                self._run_global_search(needles, candidates, paz_root, cancel)

        paz_root = self._paz_root
        threading.Thread(target=run, daemon=True).start()
        return {"total": len(candidates)}

    def cancel_global_search(self) -> None:
        self._global_search_cancel.set()

    def _search_entry(
        self,
        entry,
        needles: list[bytes],
        paz_root: Path,
        cancel: threading.Event,
    ) -> dict | None:
        """The result row of `entry`, or None without a match. Raises when the file cannot be read."""
        if cancel.is_set():
            return None
        data = read_entry_payload(archive_path=paz_root / entry.archive_name, entry=entry)
        offsets: list[int] = []
        seen: set[int] = set()
        for needle in needles:
            pos = 0
            while (idx := data.find(needle, pos)) != -1:
                if idx not in seen:
                    seen.add(idx)
                    offsets.append(idx)
                pos = idx + 1
        if not offsets:
            return None
        offsets.sort()
        path = _norm(entry.internal_path)
        name = self._shown_path(path).rsplit("/", 1)[-1]
        return {
            "path":  path,
            "name":  name,
            "count": len(offsets),
            "first": offsets[0],
            **file_row_fields(name),
        }

    def _run_global_search(
        self,
        needles: list[bytes],
        candidates: list,
        paz_root: Path,
        cancel: threading.Event,
    ) -> None:
        total = len(candidates)
        pending: list[dict] = []
        completed = 0
        total_matched = 0
        unread = 0

        pool = ThreadPoolExecutor(max_workers=_SEARCH_WORKERS, thread_name_prefix="gsearch")
        try:
            futures = {
                pool.submit(self._search_entry, e, needles, paz_root, cancel): e
                for e in candidates
            }
            for future in as_completed(futures):
                completed += 1
                if cancel.is_set():
                    break
                try:
                    result = future.result()
                except Exception:
                    result = None
                    unread += 1
                    if unread <= _MAX_LOGGED_READ_FAILURES:
                        path = futures[future].internal_path
                        logging.warning("Content search could not read %s", path, exc_info=True)
                if result:
                    pending.append(result)
                    total_matched += 1
                flush = len(pending) >= _RESULT_BATCH or completed == total
                if completed % 50 == 0 or flush:
                    self._push_status({"key": "status.searching", "args": {
                        "done": completed, "total": total, "matches": total_matched,
                    }})
                if pending and flush:
                    self._push_js(f"app.onGlobalSearchResult({json.dumps(pending)})")
                    pending = []
        finally:
            pool.shutdown(wait=False, cancel_futures=True)

        if cancel.is_set():
            return

        args = {"matches": total_matched, "total": total}
        if unread:
            self._push_status({"key": "status.searchDoneUnread", "args": {**args, "unread": unread}})
        else:
            self._push_status({"key": "status.searchDone", "args": args})
        self._push_js(f"app.onGlobalSearchDone({json.dumps({'total': total_matched})})")
