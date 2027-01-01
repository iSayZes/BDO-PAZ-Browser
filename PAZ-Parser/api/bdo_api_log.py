"""The log file from the page: errors of the page's own scripts, and Settings' Show log file."""

from __future__ import annotations

import logging
import subprocess
from pathlib import Path

from app_dirs import log_file
from app_log import logged_error
from ui_text import ui_text

from .bdo_api_state import ApiState

# A script error in a loop or a scroll handler can repeat without end.
_MAX_PAGE_ERRORS = 100
_MAX_PAGE_ERROR_LENGTH = 4000


class LogMixin(ApiState):
    _page_errors = 0

    def log_page_error(self, message: str) -> None:
        """Log an uncaught script error of the page, up to `_MAX_PAGE_ERRORS` a run."""
        if self._page_errors >= _MAX_PAGE_ERRORS:
            return
        self._page_errors += 1
        logging.error("Page error: %s", str(message)[:_MAX_PAGE_ERROR_LENGTH])

    def show_log_file(self) -> dict:
        """Open Explorer with the log file selected."""
        path = log_file()
        if not path.is_file():
            return {"ok": False, "error": ui_text("errors.noLogFile", path=path)}
        return self._show_in_explorer(path)

    @staticmethod
    def _show_in_explorer(path: Path) -> dict:
        """Open Explorer with the file at `path` selected."""
        try:
            # One string: Explorer wants the quotes around the path alone.
            subprocess.Popen(f'explorer /select,"{path}"')
        except OSError as ex:
            return {"ok": False, "error": logged_error("Could not open Explorer", ex)}
        return {"ok": True}
