"""Writes to the loaded client: the Modified Files list, restores, and the reload after every write."""

from __future__ import annotations

import logging
import threading
import time
from collections.abc import Callable, Collection, Iterable, Mapping
from pathlib import Path

from _common.layout.values import ValueProblem
from _common.lookup_builders import index_sources
from app_log import logged_error
from bdo_models import PazEntry
from paz.bdo_payload_cache import cached_read_entry_payload
from paz.bdo_paz_extract import find_single_meta_file, reparse_archives, trim_payload_padding
from paz.writer import ApplyReport, Changes, WriterError, apply_changes, edited_files, read_backup, recover_client, restore_all
from paz.writer.live_guard import newest_client
from paz.writer.mod_folder import ModFolder, list_backups
from paz.writer.loc_file import LocKey
from paz.writer.originals import OriginalFiles
from paz.writer.text_edits import SavedText, is_loc_file, read_text_edits
from paz.table_rename import old_table_name
from table_edit.session import ClientFiles, EditSession, related_files
from ui_text import ui_text
from updates.handler_packs import active_pack

from .bdo_api_helpers import _DISK_VIRTUAL_PREFIX, _norm
from .bdo_api_state import ApiState
from .bdo_config import (
    EDIT_ACCEPTED_KEY, accept_live_folder, edit_accepted_setting, is_live_folder_accepted, load_config, save_config,
)


class WriterMixin(ApiState):
    """Everything that changes files of the loaded PAZ folder goes through `_write`."""

    # ── Reading the client ───────────────────────────────────────────────────

    def client_file(self, path: str) -> bytes | None:
        """The file at `path` without padding, or None when the client lacks it."""
        entry = self.get_entry(path)
        if entry is None or self._paz_root is None:
            return None
        return trim_payload_padding(cached_read_entry_payload(self._paz_root / entry.archive_name, entry), entry)

    def _original_file(self, path: str) -> bytes | None:
        """The file as the client came with it, when a write changed it; else None."""
        path = self._stored_path(path)
        if self._paz_root is None or path not in self._edited:
            return None
        if self._originals is None:
            self._originals = OriginalFiles(self._paz_root, find_single_meta_file(self._paz_root).name)
        return self._originals.read(path)

    def _stored_path(self, path: str) -> str:
        entry = self.get_entry(path)
        return _norm(entry.internal_path) if entry is not None else path

    def _saved_texts(self, name: str) -> Mapping[LocKey, SavedText]:
        """The texts of the LOC file `name` that earlier writes changed."""
        if self._paz_root is None or name not in self._edited:
            return {}
        try:
            return read_text_edits(ModFolder(self._paz_root).text)[name].texts
        except WriterError as ex:
            raise ValueProblem("unreadableEdits", message=ex) from ex

    def _session(self) -> EditSession:
        if self._edit_session is None:
            self._start_edit_session()
        assert self._edit_session is not None
        return self._edit_session

    def _start_edit_session(self) -> None:
        """Forget the drafts and originals of the folder loaded before."""
        with self._edit_lock:
            self._edit_session = EditSession(
                ClientFiles(self._table_client, self.client_file, self._original_file, self._stored_path, self._saved_texts)
            )
            self._read_edits()

    def _read_edits(self) -> None:
        self._originals = None
        self._edited = edited_files(self._paz_root) if self._paz_root is not None else {}

    def _recover_writes(self, paz_root: Path) -> None:
        """Undo a write that was cut off, before the folder is read."""
        try:
            if recover_client(paz_root):
                logging.warning("Undid an unfinished write in %s", paz_root)
        except WriterError:
            logging.warning("Could not undo an unfinished write in %s", paz_root, exc_info=True)

    # ── The warning ──────────────────────────────────────────────────────────

    def is_edit_accepted(self) -> bool:
        """Whether the warning about edited files on the live servers was accepted."""
        return edit_accepted_setting(load_config())

    def accept_edit_warning(self) -> None:
        save_config({EDIT_ACCEPTED_KEY: True})

    # ── Modified files ───────────────────────────────────────────────────────

    def get_modified_files(self) -> dict:
        """The files changed in the loaded client, and the backups of earlier edits."""
        if self._paz_root is None:
            return {"files": [], "backups": []}
        return {
            # `id` is the file's node in the tree.
            "files": [
                {"path": path, "id": f"{_DISK_VIRTUAL_PREFIX}/{path}" if is_loc_file(path) else path, "status": status}
                for path, status in sorted(self._edited.items())
            ],
            "backups": list_backups(self._paz_root),
        }

    def restore_files(self, paths: list[str], allow_live: bool = False) -> dict:
        """Put the original of each file back, a table together with its offset companion."""
        wanted = {related for path in paths for related in related_files(_norm(path))} | {_norm(path) for path in paths}
        restore = frozenset(path for path in self._edited if path in wanted)
        return self._write(lambda paz: self._apply(paz, Changes(restore=restore), allow_live))

    def restore_all_files(self, keep_backup: bool = True, allow_live: bool = False) -> dict:
        return self._write(
            lambda paz: restore_all(
                paz, newest_client=self._newest_client(), allow_live=self._may_write_live(paz, allow_live), keep_backup=keep_backup is not False
            )
        )

    def apply_backup(self, name: str, allow_live: bool = False) -> dict:
        """Write the edits a restore set aside back into the client."""

        return self._write(lambda paz: self._apply(paz, read_backup(paz, name), allow_live))

    # ── Writing ──────────────────────────────────────────────────────────────

    def _newest_client(self) -> int | None:
        return newest_client(active_pack().folder)

    @staticmethod
    def _may_write_live(paz: Path, allow_live: bool) -> bool:
        """Whether the user said yes for this folder: now, which is saved, or before."""
        if allow_live is True:
            accept_live_folder(paz)
            return True
        return is_live_folder_accepted(load_config(), paz)

    def _apply(self, paz: Path, changes: Changes, allow_live: bool) -> ApplyReport:
        return apply_changes(paz, changes, newest_client=self._newest_client(), allow_live=self._may_write_live(paz, allow_live))

    def _write(self, write: Callable[[Path], ApplyReport]) -> dict:
        """Run `write` on the loaded folder and read what it changed.

        Answers {"ok", counts}, {"error"}, or {"needs_live": version} when the
        client is a live one and the page has to ask first, once per folder. `seconds` is the
        write alone, without the reload after it.
        """
        if self._paz_root is None:
            return {"error": ui_text("errors.noFolderLoaded")}
        self._wait_for_folder_text()
        with self._folder_load_lock, self._edit_lock:
            paz = self._paz_root
            started = time.perf_counter()
            try:
                report = write(paz)
            except WriterError as ex:
                if ex.key == "liveClient":
                    return {"needs_live": self._meta_version}
                return {"error": logged_error(f"Could not write to {paz}", ex, message=str(ex))}
            except ValueProblem as ex:
                return {"error": problem_text(ex)}
            except Exception as ex:
                return {"error": logged_error(f"Could not write to {paz}", ex)}
            written = time.perf_counter()
            if not report.is_empty:
                self._reload_written(paz, report)
                logging.info("Write took %.2f s, reload %.2f s", written - started, time.perf_counter() - written)
        return {
            "ok": True,
            "changed": len(report.written) + len(report.added),
            "deleted": len(report.deleted),
            "restored": len(report.restored),
            "archives": len(report.archives),
            "seconds": f"{written - started:.1f}",
        }

    def _reload_written(self, paz: Path, report: ApplyReport) -> None:
        """Read what a write changed; the page keeps its tree and the drafts of other files."""
        self._folder_text_ready.clear()
        loc_name = self._loc_file_name()
        has_new_text = loc_name in report.loc_files
        if len(report.loc_files) == len(report.written) + len(report.added) + len(report.deleted) + len(report.restored):
            msg, has_new_indexes, is_tree_changed = self._folder_status or {}, False, False
            self._read_edits()
        else:
            msg, has_new_indexes, is_tree_changed = self._reload_archives(paz, report)
        for name in report.loc_files:
            self._session().discard(name)
        loc_raw = self._read_loc(load_config().get("language", "en")) if has_new_text else None
        threading.Thread(target=self._finish_reload, args=(msg, loc_raw, has_new_text, has_new_indexes), daemon=True).start()
        self._push_js(f"app.onFilesWritten({_js_bool(is_tree_changed)})")

    def _reload_archives(self, paz: Path, report: ApplyReport) -> tuple[dict, bool, bool]:
        """Read the changed archives into the loaded entry list.

        The lookup indexes are built again only when the write changed one of
        their tables, or which files there are. Returns the status message,
        whether the indexes are due and whether the tree changed.
        """
        changed = {name.lower() for name in report.archives}
        touched = {_norm(path) for path in (*report.written, *report.added, *report.deleted, *report.restored)}
        entries = self._entries

        def parse(meta_path: Path) -> list[PazEntry]:
            return reparse_archives(meta_path, entries, changed)

        session = self._edit_session
        disk_companions = self._disk_companions
        is_tree_changed = len(report.added) + len(report.deleted) > 0
        has_new_indexes = is_tree_changed or not _known_paths(touched).isdisjoint(index_sources())
        msg, _ = self._load_folder_entries(paz, parse, read_loc=False, keep_indexes=not has_new_indexes)
        self._disk_companions = disk_companions
        # The load starts a new session; the drafts of files this write left alone still stand.
        self._edit_session = session
        if session is not None:
            for path in {related for path in touched for related in related_files(path)}:
                session.discard(path)
        return msg, has_new_indexes, is_tree_changed

    def _finish_reload(self, msg: dict, loc_raw: bytes | None, has_new_text: bool, has_new_indexes: bool) -> None:
        try:
            self._load_folder_text(msg, loc_raw, load_loc=has_new_text, load_indexes=has_new_indexes, cache_records=True)
        except Exception as ex:
            logged_error(f"Could not read the game text of {self._paz_root} after a write", ex)
        finally:
            self._folder_text_ready.set()

    def _edited_status(self, path: str) -> str | None:
        """`changed` for a file an edit changed, None for an untouched one."""
        return self._edited.get(path)


def problem_text(problem: ValueProblem) -> str:
    """The text of a value the editor refused."""
    if problem.key == "rowBroken":
        logging.warning("An edit does not fit the layout: %s", problem)
    return ui_text(f"editor.{problem.key}", **problem.args_by_name)


def capped(paths: Iterable[str] | Collection[str], limit: int) -> list[str]:
    """The first `limit` of `paths`, sorted."""
    return sorted(paths)[:limit]


def _js_bool(value: bool) -> str:
    return "true" if value else "false"


def _known_paths(paths: Iterable[str]) -> frozenset[str]:
    """`paths`, and for each table of a renamed client the `.dbss` path the lookup indexes name it by."""
    return frozenset(name for path in paths for name in (path, old_table_name(path)) if name is not None)
