"""Moves a prepared write into place, so that it either happens whole or not at all.

A swap is a list of moves. The journal with that list is on the disk before
the first move and is deleted after the last one, which is what makes the
write count. A move never overwrites: the file in the way is moved aside
first, to `original/` or `trash/`. `undo_swap` reads the journal and moves
everything back, after an error or on the next start after a crash. Which
files exist tells how far each move got, so undoing twice does no harm.
"""

from __future__ import annotations

import json
import logging
import os
import shutil
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

from file_retry import retry_while_in_use

from .errors import WriterError
from .mod_folder import ModFolder
from .splice import write_flushed


@dataclass(frozen=True)
class Move:
    """Put `source` at `target`; the file there now goes to `aside`.

    Without a source, `target` is only moved aside. Without `aside`, `target`
    is a new file. Paths are relative to the PAZ folder, with forward slashes.
    """

    target: str
    source: str | None
    aside: str | None


def run_swap(mod: ModFolder, moves: Sequence[Move]) -> None:
    """Do every move, or none: an error undoes the moves made and raises WriterError."""
    journal = json.dumps([vars(move) for move in moves]).encode("utf-8")
    write_flushed(mod.journal, journal)
    try:
        for move in moves:
            if move.aside is not None:
                _move(mod.paz / move.target, mod.paz / move.aside)
            if move.source is not None:
                _move(mod.paz / move.source, mod.paz / move.target)
    except OSError as ex:
        undo_swap(mod)
        raise WriterError("filesInUse", path=ex.filename or mod.paz) from ex
    mod.journal.unlink()
    _delete_folder(mod.trash)


def undo_swap(mod: ModFolder) -> bool:
    """Undo a swap that did not finish; False when there is none. Raises OSError when a file cannot be moved back."""
    try:
        moves = [Move(**move) for move in json.loads(mod.journal.read_text(encoding="utf-8"))]
    except FileNotFoundError:
        return False
    except ValueError:
        # The crash came while the journal was written, before the first move.
        logging.warning("Dropping an unfinished journal in %s", mod.root, exc_info=True)
        moves = []
    for move in reversed(moves):
        target = mod.paz / move.target
        source = mod.paz / move.source if move.source is not None else None
        aside = mod.paz / move.aside if move.aside is not None else None
        if source is not None and not source.exists() and target.exists():
            _move(target, source)
        if aside is not None and aside.exists() and not target.exists():
            _move(aside, target)
    mod.journal.unlink()
    return True


def clear_leftovers(mod: ModFolder) -> None:
    """Delete the staging and trash folders of an earlier write."""
    _delete_folder(mod.staging)
    _delete_folder(mod.trash)


def _move(source: Path, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        raise FileExistsError(17, "the file to move to exists", str(target))
    retry_while_in_use(lambda: os.rename(source, target))


def _delete_folder(folder: Path) -> None:
    if not folder.exists():
        return
    try:
        shutil.rmtree(folder)
    except OSError:
        # Only disk space: the next write clears it before it starts.
        logging.warning("Could not delete %s", folder, exc_info=True)
