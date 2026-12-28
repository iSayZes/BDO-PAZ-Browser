"""The region of a client install, from the `service.ini` next to its PAZ folder."""
from __future__ import annotations

import logging
from pathlib import Path

SERVICE_FILE = "service.ini"
_SECTION = "[service]"
_KEY = "type"


def client_region(paz_root: Path) -> str | None:
    """`[SERVICE] TYPE` as stored (`NA`, `RU`), or None when the client has none.

    Copies of only the PAZ folder and most Steam depot downloads come without
    the file. The `.meta` version does not identify a build by itself, since
    every region counts its own.
    """
    path = paz_root.parent / SERVICE_FILE
    try:
        text = path.read_text(encoding="utf-8-sig", errors="replace")
    except FileNotFoundError:
        return None
    except OSError:
        logging.warning("Could not read %s, the region is left out", path, exc_info=True)
        return None
    return service_type(text)


def service_type(text: str) -> str | None:
    """The `TYPE` value of the `[SERVICE]` section of a `service.ini`."""
    is_in_section = False
    for line in map(str.strip, text.splitlines()):
        if line.startswith("["):
            is_in_section = line.lower() == _SECTION
            continue
        key, _, value = line.partition("=")
        if is_in_section and key.strip().lower() == _KEY:
            return value.strip() or None
    return None
