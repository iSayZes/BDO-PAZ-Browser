"""Writes files into the PAZ archives of a client and puts the originals back.

`apply_changes` (`apply.py`) is the entry point. Every write starts from the
untouched archives kept in `<paz>/_paz_mod/original/` plus the edited files in
`_paz_mod/files/`, so repeated edits never build on each other.
"""

from __future__ import annotations

from .apply import ApplyReport, Changes, apply_changes, read_backup, recover_client, restore_all
from .errors import WriterError
from .live_guard import is_live_client
from .mod_folder import ModFolder, edited_files

__all__ = [
    "ApplyReport", "Changes", "ModFolder", "WriterError", "apply_changes", "edited_files", "is_live_client",
    "read_backup", "recover_client", "restore_all",
]
