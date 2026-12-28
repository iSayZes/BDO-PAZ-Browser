"""Unpack files to a folder and repack the folder into the loaded client."""

from __future__ import annotations

import threading
from pathlib import Path

import webview

from app_log import logged_error
from paz.writer import ApplyReport, WriterError
from paz.writer.unpack import UnpackCounts, note_repacked, plan_repack, unpack_files
from ui_text import ui_text

from .bdo_api_writer import WriterMixin, capped

_PROGRESS_EVERY = 25
# Paths listed per group in the repack preview.
_MAX_LISTED = 200


class RepackMixin(WriterMixin):
    def pick_unpack_folder(self) -> str | None:
        """A folder picker for the Unpack and Repack dialog."""
        if self._window is None:
            return None
        result = self._window.create_file_dialog(webview.FileDialog.FOLDER)
        return result[0] if result else None

    def unpack_entries(self, paths: list[str], folder: str) -> dict:
        """Unpack the files behind the tree paths in the background; `app.onUnpackDone` gets the counts."""
        if self._paz_root is None or self._meta_version is None:
            return {"error": ui_text("errors.noFolderLoaded")}
        target = Path(folder.strip())
        if not folder.strip() or not target.is_absolute():
            return {"error": ui_text("repack.pickFolder")}
        entries = self._selected_entries(paths)
        if not entries:
            return {"error": ui_text("errors.noEntriesToExtract")}
        paz, client = self._paz_root, self._meta_version

        def progress(done: int, total: int) -> bool:
            if done % _PROGRESS_EVERY == 0 or done == total:
                args = {"done": f"{done:,}", "total": f"{total:,}"}
                self._push_status({"key": "status.unpacking", "args": args}, (done, total))
            return True

        def run() -> None:
            with self._busy():
                try:
                    counts = unpack_files(paz, client, entries, target, progress)
                except (WriterError, OSError) as ex:
                    message = logged_error(f"Could not unpack to {target}", ex, message=str(ex))
                    self._push_status({"key": "status.error", "args": {"message": message}})
                    return
            self._push_status({"key": "status.unpackDone", "args": _counts(counts)})
            self._push_js("app.onUnpackDone()")

        threading.Thread(target=run, daemon=True).start()
        return {"ok": True, "count": len(entries)}

    def plan_repack(self, folder: str) -> dict:
        """What a repack of `folder` would change."""
        if self._meta_version is None:
            return {"error": ui_text("errors.noFolderLoaded")}
        try:
            plan = plan_repack(Path(folder.strip()), self._meta_version, self.client_file)
        except (WriterError, OSError) as ex:
            return {"error": logged_error(f"Could not read {folder}", ex, message=str(ex))}
        groups = {
            "changed": plan.changed, "added": plan.added, "missing": plan.missing,
            "conflicts": plan.conflicts, "ignored": plan.ignored,
        }
        return {name: {"count": len(paths), "paths": capped(paths, _MAX_LISTED)} for name, paths in groups.items()}

    def repack_folder(self, folder: str, delete_missing: bool = False, allow_live: bool = False) -> dict:
        """Write the changed files of an unpacked folder into the client."""
        target = Path(folder.strip())

        def repack(paz: Path) -> ApplyReport:
            assert self._meta_version is not None  # set with the folder
            plan = plan_repack(target, self._meta_version, self.client_file)
            report = self._apply(paz, plan.changes(delete_missing is True), allow_live)
            note_repacked(target, plan, delete_missing is True)
            return report

        return self._write(repack)


def _counts(counts: UnpackCounts) -> dict[str, str]:
    return {"unpacked": f"{counts.unpacked:,}", "skipped": f"{counts.skipped:,}", "failed": f"{counts.failed:,}"}
