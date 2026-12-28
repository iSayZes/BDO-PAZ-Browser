"""Tells a live client from an old one, by its `.meta` version."""

from __future__ import annotations

import json
import logging
from pathlib import Path

CLIENTS_FILE = Path("_layouts") / "clients.json"
_NEWEST_KEY = "newest_client"


def newest_client(handlers_dir: Path) -> int | None:
    """The newest live client the handler pack in `handlers_dir` knows; None when it does not say."""
    path = handlers_dir / CLIENTS_FILE
    try:
        value = json.loads(path.read_text(encoding="utf-8")).get(_NEWEST_KEY)
    except (OSError, ValueError, AttributeError):
        logging.warning("Could not read %s, every client counts as live", path, exc_info=True)
        return None
    return value if isinstance(value, int) else None


def is_live_client(version: int, newest: int | None) -> bool:
    """True for a client the live servers may accept: as new as `newest`, or `newest` is unknown."""
    return newest is None or version >= newest
