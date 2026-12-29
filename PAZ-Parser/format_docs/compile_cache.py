"""What the last compile of the layouts read and gave, so that a doc that did not change is not parsed again.

The cache holds a hash per input and output, no times: git gives a file of an
older commit a new time. It lies in this package's `__pycache__`, one per
checkout and untracked. Without it, or after a change to the code that
compiles, every doc is compiled.
"""
from __future__ import annotations

import hashlib
import json
import logging
import os
from collections.abc import Iterable, Mapping
from dataclasses import asdict, dataclass
from pathlib import Path

from _common.layout import model

_PACKAGE = Path(__file__).parent
_CODE_FOLDERS = (_PACKAGE, Path(model.__file__).parent)
CACHE_FILE = _PACKAGE / "__pycache__" / "compiled_layouts.json"


@dataclass(frozen=True)
class CompiledDoc:
    """`inputs` is the hash of what the doc's file was compiled from, `output` that of its text ("" for no file)."""

    inputs: str
    output: str
    # The doc whose layouts this one shares, and the game files its layouts read.
    linked: str | None
    files: tuple[str, ...]


def digest(*parts: str | bytes) -> str:
    """One hash over `parts`, each with its length, so that moving text between two parts changes it."""
    total = hashlib.sha1()
    for part in parts:
        data = part.encode("utf-8") if isinstance(part, str) else part
        total.update(b"%d:" % len(data))
        total.update(data)
    return total.hexdigest()


def code_digest() -> str:
    """The hash of the modules a compile runs."""
    paths = sorted(path for folder in _CODE_FOLDERS for path in folder.glob("*.py"))
    return digest(*(part for path in paths for part in (path.name, path.read_bytes())))


def read_cache(path: Path, code: str) -> dict[str, CompiledDoc]:
    """Doc file name -> its last compile; empty when there is none by the same `code`."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if data["code"] != code:
            return {}
        return {
            name: CompiledDoc(doc["inputs"], doc["output"], doc["linked"], tuple(doc["files"])) for name, doc in data["docs"].items()
        }
    except FileNotFoundError:
        return {}
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        logging.warning("cannot read the layout cache %s, compiling every doc", path, exc_info=True)
        return {}


def write_cache(path: Path, code: str, docs: Mapping[str, CompiledDoc]) -> None:
    """Replaces the cache in one step, as two checks can run at once. A failure costs the next run its time only."""
    part = path.with_suffix(f".{os.getpid()}.part")
    try:
        path.parent.mkdir(exist_ok=True)
        part.write_text(json.dumps({"code": code, "docs": {name: asdict(doc) for name, doc in docs.items()}}), encoding="utf-8")
        part.replace(path)
    except OSError:
        logging.warning("cannot write the layout cache %s", path, exc_info=True)
        part.unlink(missing_ok=True)


def inputs_digest(name: str, linked: str | None, docs: Mapping[str, str], index_rows: Iterable[tuple[str, str]]) -> str:
    """The hash of what doc `name` compiles from; `docs` holds the hash of each doc's text."""
    return digest(docs[name], linked or "", docs.get(linked or "", ""), *(part for row in index_rows for part in row))
