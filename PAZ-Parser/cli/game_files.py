"""Read game files by name from a PAZ folder, for checks that need raw bytes."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from api.bdo_api import Api
from api.bdo_api_helpers import _norm
from bdo_models import PazEntry
from paz.bdo_cache import read_meta_version
from paz.bdo_paz_extract import find_single_meta_file

from .errors import CliError
from .session import open_session, resolve_paz_root

_X86_FOLDER = "/x86/"
_X64_FOLDER = "/x64/"


def base_copies(entries: list[PazEntry]) -> list[PazEntry]:
    """The entries with the fewest folders in their path.

    Old clients keep a second copy of some tables in a language folder:
    client 531 has `gamecommondata/binary/regioninfo_linkandcheckvalid2.bss`
    and `gamecommondata/binary/en/regioninfo_linkandcheckvalid2.bss`. The base
    copy is the one read; copies at the same depth stay ambiguous.
    """
    if len(entries) < 2:
        return entries
    depth = min(_norm(entry.internal_path).count("/") for entry in entries)
    return [entry for entry in entries if _norm(entry.internal_path).count("/") == depth]


def x64_copies(entries: list[PazEntry]) -> list[PazEntry]:
    """`entries` without each 32-bit copy that has a 64-bit twin.

    Clients up to 2130 ship every UI script twice, as
    `luacscript/x64/widget/tooltip/panel_tooltip_item.luac` and under
    `luacscript/x86/`. The 64-bit one is the format later clients keep.
    """
    paths = {_norm(entry.internal_path).lower() for entry in entries}
    return [entry for entry in entries if _x64_twin(entry) not in paths]


def _x64_twin(entry: PazEntry) -> str | None:
    """The path of `entry` with its `x86` folder read as `x64`, or None outside an `x86` folder."""
    path = _norm(entry.internal_path).lower()
    return path.replace(_X86_FOLDER, _X64_FOLDER) if _X86_FOLDER in path else None


@dataclass(frozen=True)
class GameFiles:
    """A loaded PAZ folder and the client number its `.meta` holds."""

    root: Path
    client: int
    api: Api
    # Lower-case file name to its entries; only an exact name reads a file.
    by_name: dict[str, list[PazEntry]] = field(default_factory=dict)

    @classmethod
    def open(cls, paz_folder: str | None) -> GameFiles:
        root = resolve_paz_root(paz_folder)
        try:
            client = read_meta_version(find_single_meta_file(root))
        except (OSError, ValueError) as ex:
            raise CliError(f"cannot read the client number of {root}: {ex}") from ex
        api = open_session(str(root), load_loc=False, load_indexes=False)
        by_name: dict[str, list[PazEntry]] = {}
        for entry in api.entries:
            by_name.setdefault(_norm(entry.internal_path).rsplit("/", 1)[-1].lower(), []).append(entry)
        return cls(root, client, api, by_name)

    def read(self, name: str) -> bytes | None:
        """The decompressed bytes of the file called `name`, or None when the folder has none.

        A `name` with a `/` is a full PAZ path, for a file whose name several
        folders share (`mapdata_real/spawnplacementfieldgrid/1/7/fileinfo.bss`).
        Without one, a copy in a language folder loses to the base copy (see
        `base_copies`) and a 32-bit script to its 64-bit twin (`x64_copies`).
        """
        wanted = _norm(name).lower()
        if "/" in wanted:
            file_name = wanted.rsplit("/", 1)[-1]
            entries = [e for e in self.by_name.get(file_name, []) if _norm(e.internal_path).lower() == wanted]
        else:
            entries = x64_copies(base_copies(self.by_name.get(wanted, [])))
        if not entries:
            return None
        if len(entries) > 1:
            raise CliError(f"{len(entries)} files are called {name}: {', '.join(entry.internal_path for entry in entries)}")
        entry = entries[0]
        try:
            return self.api.read_entry(entry.internal_path)
        except (OSError, ValueError) as ex:
            raise CliError(f"cannot read {entry.internal_path}: {ex}") from ex
