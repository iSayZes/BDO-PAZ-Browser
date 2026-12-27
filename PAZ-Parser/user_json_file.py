"""A small JSON file in the Data Folder that holds what the user made (`app_dirs.USER_FILES`).

The map pins (`map_pins_file.py`) and the learned knowledge
(`knowledge_progress.py`) are kept in one each. A file that is not JSON, or
that its owner rejects, is renamed to `<name>.bad` instead of being
overwritten by the next save. A file that can't be opened stays as it is, and
nothing is saved over it in that run.
"""

from __future__ import annotations

import json
import logging
import os
from collections.abc import Callable
from pathlib import Path

from file_retry import retry_while_in_use


class UserJsonFile:
    """The file at `path()`, looked up on every call so a moved Data Folder takes effect."""

    def __init__(self, path: Callable[[], Path]) -> None:
        self._path = path
        # The file that could not be opened: a write would lose what it holds.
        self._unread_path: Path | None = None

    @property
    def path(self) -> Path:
        return self._path()

    def read(self) -> object | None:
        """The parsed file, or None when it is missing or can't be read."""
        path = self.path
        try:
            return json.loads(retry_while_in_use(lambda: path.read_text(encoding="utf-8")))
        except FileNotFoundError:
            return None
        except OSError:
            logging.warning("Cannot open %s, nothing is saved to it in this run", path, exc_info=True)
            self._unread_path = path
            return None
        except ValueError:
            logging.warning("Cannot read %s", path, exc_info=True)
            self.set_aside()
            return None

    def write(self, data: object) -> bool:
        """Replace the file with `data`; False, with a warning logged, when it can't be saved."""
        path = self.path
        if path == self._unread_path:
            logging.warning("Not saved: %s could not be read", path)
            return False
        temp = path.with_name(f"{path.name}.tmp")
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            temp.write_text(json.dumps(data, indent=2), encoding="utf-8")
            retry_while_in_use(lambda: os.replace(temp, path))
        except OSError:
            logging.warning("Cannot save %s", path, exc_info=True)
            return False
        return True

    def set_aside(self) -> None:
        """Rename the unusable file to `<name>.bad`, so the next save does not overwrite it."""
        path = self.path
        try:
            os.replace(path, path.with_name(f"{path.name}.bad"))
        except OSError:
            logging.warning("Cannot rename %s", path, exc_info=True)
