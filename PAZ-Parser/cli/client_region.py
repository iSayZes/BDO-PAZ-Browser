"""The region of a client install, from the `service.ini` next to its PAZ folder."""
from __future__ import annotations

from pathlib import Path

from paz.service_ini import read_service_ini, service_type


def client_region(paz_root: Path) -> str | None:
    """`[SERVICE] TYPE` as stored (`NA`, `RU`), or None when the client has none.

    The `.meta` version does not identify a build by itself, since every
    region counts its own.
    """
    return service_type(read_service_ini(paz_root))
