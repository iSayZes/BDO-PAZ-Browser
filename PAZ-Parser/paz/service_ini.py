"""The `service.ini` next to a client's PAZ folder: its region and the servers it connects to.

    [SERVICE]
    TYPE=NA
    [NA]
    AUTHENTIC_DOMAIN=gameauth.eu.playblackdesert.com

`TYPE` names the section that applies. Copies of only the PAZ folder and most
Steam depot downloads come without the file.
"""

from __future__ import annotations

import logging
from pathlib import Path

SERVICE_FILE = "service.ini"
_SERVICE_SECTION = "service"
_TYPE_KEY = "type"
_LOGIN_SERVER_KEY = "authentic_domain"

# Section -> key -> value, sections and keys in lower case.
ServiceIni = dict[str, dict[str, str]]


def read_service_ini(paz_root: Path) -> ServiceIni:
    """The file of the client in `paz_root`, empty when it has none or it cannot be read."""
    path = paz_root.parent / SERVICE_FILE
    try:
        text = path.read_text(encoding="utf-8-sig", errors="replace")
    except FileNotFoundError:
        return {}
    except OSError:
        logging.warning("Could not read %s, the client counts as having none", path, exc_info=True)
        return {}
    return parse_service_ini(text)


def parse_service_ini(text: str) -> ServiceIni:
    """Every section of the file. Of a key that is there twice, the first value counts."""
    sections: ServiceIni = {}
    section: dict[str, str] = {}
    for line in map(str.strip, text.splitlines()):
        if line.startswith("[") and line.endswith("]"):
            section = sections.setdefault(line[1:-1].strip().lower(), {})
            continue
        key, separator, value = line.partition("=")
        if separator and not line.startswith(";"):
            section.setdefault(key.strip().lower(), value.strip())
    return sections


def service_type(ini: ServiceIni) -> str | None:
    """`[SERVICE] TYPE` as stored (`NA`, `RU`), or None when the file does not say."""
    return ini.get(_SERVICE_SECTION, {}).get(_TYPE_KEY) or None


def login_server(ini: ServiceIni) -> str | None:
    """The host the client logs in on, in lower case without a port, or None when the file does not say."""
    section = ini.get((service_type(ini) or "").lower(), {})
    return section.get(_LOGIN_SERVER_KEY, "").partition(":")[0].strip().lower() or None
