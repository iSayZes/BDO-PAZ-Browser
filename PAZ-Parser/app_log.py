"""The app's log file: `app.log` in the default Data Folder, for bug reports.

The window has no console in the Windows build, so warnings, uncaught
exceptions and page errors go to a file. The CLI keeps writing to stderr. The
file is meant to be attached to a public issue, so the user's home folder,
which holds their Windows user name, is written as `%USERPROFILE%`.
"""

from __future__ import annotations

import logging
import platform
import re
import sys
import threading
from logging.handlers import RotatingFileHandler
from pathlib import Path
from types import TracebackType

from app_dirs import log_file
from app_version import build_info, source_commit
from ui_text import ui_text

# At this size `app.log` becomes `app.log.1`, replacing the one before it.
_MAX_BYTES = 1_000_000
_BACKUPS = 1
_FORMAT = "%(asctime)s %(levelname)s [%(threadName)s] %(message)s"
_HOME_ALIAS = "%USERPROFILE%"

# The handler of the running log; None in the CLI and the tests.
_handler: RotatingFileHandler | None = None


class _PrivateFormatter(logging.Formatter):
    """Formats a record, traceback included, without the user's home folder."""

    def __init__(self, home: Path) -> None:
        super().__init__(_FORMAT)
        self._home = _home_pattern(home)

    def format(self, record: logging.LogRecord) -> str:
        return self._home.sub(lambda _: _HOME_ALIAS, super().format(record))


def _home_pattern(home: Path) -> re.Pattern[str]:
    # Any separator, doubled too, as in the repr of a path.
    parts = [re.escape(part) for part in re.split(r"[\\/]+", str(home)) if part]
    return re.compile(r"[\\/]+".join(parts) + r"(?![^\\/\s\"':;,)])", re.IGNORECASE)


def without_home_folder(text: str) -> str:
    """`text` as the log writes it, for another file that gets attached to a public issue."""
    return _home_pattern(Path.home()).sub(lambda _: _HOME_ALIAS, text)


def _is_worth_logging(record: logging.LogRecord) -> bool:
    """The app's own records from INFO, a library's (a named logger) from WARNING."""
    return record.name == "root" or record.levelno >= logging.WARNING


def start_file_log() -> None:
    """Write the log to `app.log` from here on. Not fatal: without the file the app runs as before."""
    global _handler
    if _handler is not None:
        return
    root = logging.getLogger()
    if sys.stderr is not None:
        logging.basicConfig(format="%(levelname)s: %(message)s")
    for console in root.handlers:
        console.setLevel(logging.WARNING)
    path = log_file()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        handler = RotatingFileHandler(path, maxBytes=_MAX_BYTES, backupCount=_BACKUPS, encoding="utf-8")
    except OSError:
        logging.warning("Could not open the log file %s", path, exc_info=True)
        return
    handler.setFormatter(_PrivateFormatter(Path.home()))
    handler.addFilter(_is_worth_logging)
    root.addHandler(handler)
    root.setLevel(logging.INFO)
    _handler = handler
    sys.excepthook = _log_uncaught
    threading.excepthook = _log_uncaught_in_thread
    logging.info("Started %s, Python %s, %s", app_version_text(), platform.python_version(), platform.platform())


def stop_file_log() -> None:
    """Close the log file and put the exception hooks back."""
    global _handler
    if _handler is None:
        return
    logging.getLogger().removeHandler(_handler)
    _handler.close()
    _handler = None
    sys.excepthook = sys.__excepthook__
    threading.excepthook = threading.__excepthook__


def logged_error(what: str, ex: BaseException, message: str | None = None) -> str:
    """Log `ex` with its traceback under `what`; the text to show for it.

    That is `message`, or the exception's own text, followed by the path of
    the log file while there is one.
    """
    logging.warning("%s", what, exc_info=ex)
    shown = message or str(ex) or type(ex).__name__
    if _handler is None:
        return shown
    return ui_text("errors.withLog", message=shown, path=_handler.baseFilename)


def app_version_text() -> str:
    """The exe's version and commit, or the commit of the source."""
    info = build_info()
    return f"v{info.version} ({info.commit})" if info is not None else f"source {source_commit() or 'without git'}"


def _log_uncaught(kind: type[BaseException], ex: BaseException, trace: TracebackType | None) -> None:
    if not issubclass(kind, KeyboardInterrupt):
        logging.critical("Uncaught exception", exc_info=(kind, ex, trace))


def _log_uncaught_in_thread(args: threading.ExceptHookArgs) -> None:
    if args.exc_value is not None:
        logging.error("Uncaught exception in a thread", exc_info=args.exc_value)
