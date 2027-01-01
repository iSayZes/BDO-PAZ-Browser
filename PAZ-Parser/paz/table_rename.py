"""The `.dbss` tables of client 3569, which ships them as `.bss`.

Client 3569 (NA/EU) renamed every `x.dbss` to `x.bss` and dropped the
`xoffset.dbss` companions. Handlers, docs and links keep the `.dbss` names:
on a renamed client a `.bss` file nothing else reads goes by its `.dbss`
name, and a lookup of `x.dbss` finds `x.bss`.

Only a renamed client follows the rule. Clients up to 1341 ship over 130
of these tables as `.bss` too, in older formats. The client number cannot tell
the two apart, since each region counts its own (Asia was at 1378 when NA/EU
was at 3569), so `has_renamed_tables` looks at the files.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import TypeVar

from .na_copy import find_or_na_copy, plain_name

OLD_EXTENSION = ".dbss"
NEW_EXTENSION = ".bss"
# The NA/EU client that renamed the tables. A renamed client of any region has
# tables at least as new, whatever its own number says.
RENAME_CLIENT = 3569
# Tables that were never a `.bss` before the rename, on any NA/EU client.
_MARKERS = (
    "gamecommondata/binary/seasonpass.bss",
    "gamecommondata/binary/growthpasscategory.bss",
    "gamecommondata/binary/guaranteeenchantss.bss",
)

T = TypeVar("T")

_is_renamed = False


def has_renamed_tables(exists: Callable[[str], bool]) -> bool:
    """True when the client whose files `exists` knows ships the former `.dbss` tables as `.bss`."""
    return any(exists(path) for path in _MARKERS)


def set_tables_renamed(is_renamed: bool) -> None:
    """Say whether the loaded client is a renamed one; set on every folder load."""
    global _is_renamed
    _is_renamed = is_renamed


def are_tables_renamed() -> bool:
    return _is_renamed


def table_client(version: int, is_renamed: bool) -> int:
    """The NA/EU client number to read the tables of a client as."""
    return max(version, RENAME_CLIENT) if is_renamed else version


def old_table_name(name: str) -> str | None:
    """`x.dbss` for the `x.bss` of a renamed client, else None. Takes a file name or a path."""
    if not _is_renamed or not name.lower().endswith(NEW_EXTENSION):
        return None
    return name[: -len(NEW_EXTENSION)] + OLD_EXTENSION


def new_table_name(name: str) -> str | None:
    """`x.bss` for an `x.dbss` a renamed client is asked for, else None. Takes a file name or a path."""
    if not _is_renamed or not name.lower().endswith(OLD_EXTENSION):
        return None
    return name[: -len(OLD_EXTENSION)] + NEW_EXTENSION


def known_name(path: str, is_known: Callable[[str], bool]) -> str:
    """The name handlers and docs know the table at `path` by: without the NA prefix, and
    `x.dbss` for a renamed `x.bss`. `is_known` tells a name something already reads, which stays.
    """
    plain = plain_name(path)
    old = old_table_name(plain)
    return old if old is not None and not is_known(plain) and is_known(old) else plain


def find_table(find: Callable[[str], T | None], path: str, is_other: Callable[[str], bool] = lambda _name: False) -> T | None:
    """`find(path)`, else the same table under the other name a client ships it by: its NA copy or its renamed file.

    `is_other` tells that a `.bss` name belongs to another table, such as
    `yachtnpcdiceinfo.bss`, which no client renamed from `yachtnpcdiceinfo.dbss`.
    """
    found = find_or_na_copy(find, path)
    if found is not None:
        return found
    renamed = new_table_name(path)
    return None if renamed is None or is_other(renamed) else find(renamed)
