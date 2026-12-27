"""The contents group lists of `gameoption.bss`, on clients up to 3062.

    u32 contents_group_count
    | contents_group_count x (u32 key_hash, u32 contents_group_key_ref)
    | u32 open_contents_group_count
    | open_contents_group_count x u32 open_contents_group_key_hashes (ascending)

`contents_group_key_ref` indexes the string table, which holds the group's
decimal key (`"203"`). `key_hash` is that key's `key_hash()`. The open hashes
are the groups `ToClient_IsContentsGroupOpen` answers true for. From client
3072 on the lists are in `contentsgroupoptionstaticstatusmanager.bss` instead.

The lists sit in the middle of the `LocalizingOption` columns. Only the layouts
of clients 1685 to 1980 walk up to them, so on every client they are found by
their shape: a count, then that many pairs whose hash is the hash of the
decimal string they point at. Layout in docs/file-formats/bss/gameoption_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Sequence
from dataclasses import dataclass

from _common.string_hash import key_hash


_U32 = struct.Struct("<I")
_GROUP = struct.Struct("<II")


@dataclass(frozen=True)
class OpenContentsGroup:
    """One open group: the offset of its hash, the hash, and its key (None when no group has the hash)."""

    offset: int
    key_hash: int
    key: str | None


@dataclass(frozen=True)
class ContentsGroups:
    """Both lists: where they start, how many bytes they take, the group count and the open groups."""

    offset: int
    size: int
    group_count: int
    open_groups: tuple[OpenContentsGroup, ...]


def find_contents_groups(data: bytes, start: int, end: int, strings: Sequence[str]) -> ContentsGroups | None:
    """The contents group lists between `start` and `end`, or None when the record holds none."""
    hashes_by_ref = {ref: key_hash(text) for ref, text in enumerate(strings) if text.isdecimal()}
    if not hashes_by_ref:
        return None
    for first_group in range(start + _U32.size, end - _GROUP.size + 1):
        group_hash, ref = _GROUP.unpack_from(data, first_group)
        if hashes_by_ref.get(ref) != group_hash:
            continue
        found = _read_lists(data, first_group - _U32.size, end, strings, hashes_by_ref)
        if found:
            return found
    return None


def _read_lists(
    data: bytes, offset: int, end: int, strings: Sequence[str], hashes_by_ref: dict[int, int],
) -> ContentsGroups | None:
    """Both lists from the group count at `offset`, or None when the bytes there do not hold them."""
    (group_count,) = _U32.unpack_from(data, offset)
    open_offset = offset + _U32.size + group_count * _GROUP.size
    if not group_count or open_offset + _U32.size > end:
        return None
    keys_by_hash: dict[int, str] = {}
    for group in range(offset + _U32.size, open_offset, _GROUP.size):
        group_hash, ref = _GROUP.unpack_from(data, group)
        if hashes_by_ref.get(ref) != group_hash:
            return None
        key: str = strings[int(ref)]
        keys_by_hash[group_hash] = key
    (open_count,) = _U32.unpack_from(data, open_offset)
    hashes_start = open_offset + _U32.size
    lists_end = hashes_start + open_count * _U32.size
    if lists_end > end:
        return None
    open_hashes = struct.unpack_from(f"<{open_count}I", data, hashes_start)
    if any(earlier >= later for earlier, later in zip(open_hashes, open_hashes[1:])):
        return None
    open_groups = tuple(
        OpenContentsGroup(hashes_start + index * _U32.size, value, keys_by_hash.get(value))
        for index, value in enumerate(open_hashes)
    )
    return ContentsGroups(offset, lists_end - offset, group_count, open_groups)
