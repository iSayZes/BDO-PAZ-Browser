"""Tells a client the live servers may accept from an old or a private server one, before a write.

It goes by the install first, since every region counts its `.meta` versions
by itself: Asia was at 1378 when NA/EU was at 3569. A login server on the own
machine or network, in `service.ini`, is a private server. Else one of these
makes a client live:

- the game exe was built less than `EXE_GRACE` ago, or its date cannot be read
- the `.meta` version is as new as the newest client the handler pack knows

An official login server in `service.ini` is no sign by itself, since an
outdated client has it too. A wrong "live" costs one question and a wrong
"not live" can cost an account, so either of the two is enough.
"""

from __future__ import annotations

import ipaddress
import json
import logging
import struct
from datetime import UTC, datetime, timedelta
from pathlib import Path

from paz.service_ini import login_server, read_service_ini

CLIENTS_FILE = Path("_layouts") / "clients.json"
_NEWEST_KEY = "newest_client"

# The live exe is rebuilt with most weekly patches. The three months leave room
# for a client that was not updated for a while.
EXE_GRACE = timedelta(days=90)
# Next to the PAZ folder. Older clients have the 32-bit one too.
_GAME_EXES = (Path("bin64") / "BlackDesert64.exe", Path("bin") / "BlackDesert32.exe")
_LOCAL_HOST = "localhost"
# Where the DOS header holds the offset of the PE header, whose bytes 8 to 11 are the build time.
_PE_OFFSET_AT = 0x3C
_PE_SIGNATURE = b"PE\0\0"


def newest_client(handlers_dir: Path) -> int | None:
    """The newest live client the handler pack in `handlers_dir` knows; None when it does not say."""
    path = handlers_dir / CLIENTS_FILE
    try:
        value = json.loads(path.read_text(encoding="utf-8")).get(_NEWEST_KEY)
    except (OSError, ValueError, AttributeError):
        logging.warning("Could not read %s, every client counts as live", path, exc_info=True)
        return None
    return value if isinstance(value, int) else None


def is_live_client(paz: Path, version: int, newest: int | None) -> bool:
    """True when the live servers may accept the client in `paz`, whose `.meta` version is `version`."""
    if _is_local(login_server(read_service_ini(paz))):
        return False
    return _has_recent_exe(paz) or newest is None or version >= newest


def _is_local(host: str | None) -> bool:
    """True for a login server on the own machine or network."""
    if host == _LOCAL_HOST:
        return True
    try:
        return ipaddress.ip_address(host or "").is_private
    except ValueError:
        return False


def _has_recent_exe(paz: Path) -> bool:
    """True when a game exe of the client was built within `EXE_GRACE`, or does not say when."""
    oldest_live = datetime.now(UTC) - EXE_GRACE
    exes = [path for name in _GAME_EXES if (path := paz.parent / name).is_file()]
    return any((built := exe_build_time(path)) is None or built >= oldest_live for path in exes)


def exe_build_time(exe: Path) -> datetime | None:
    """When `exe` was built, from its PE header, or None when it cannot be read.

    The file's own date changes when a client is copied, this one does not.
    """
    try:
        with exe.open("rb") as file:
            file.seek(_PE_OFFSET_AT)
            (pe_offset,) = struct.unpack("<I", file.read(4))
            file.seek(pe_offset)
            signature, seconds = struct.unpack("<4s4xI", file.read(12))
    except (OSError, struct.error):
        logging.warning("Could not read the build date of %s", exe, exc_info=True)
        return None
    return datetime.fromtimestamp(seconds, UTC) if signature == _PE_SIGNATURE else None
