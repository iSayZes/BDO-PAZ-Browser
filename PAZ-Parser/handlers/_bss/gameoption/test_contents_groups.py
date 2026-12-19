"""The contents group finder on synthetic records: the live client holds no lists (gameoption_bss.md)."""

from __future__ import annotations

import struct

from _common.string_hash import key_hash

from .contents_groups import find_contents_groups


# String 0 is not a key, the others are decimal group keys.
_STRINGS = ("getLevel()<5", "203", "84", "49")
_PADDING = bytes(range(1, 40))


def _record(groups: list[tuple[int, int]], open_hashes: list[int]) -> tuple[bytes, int]:
    """Padding, both lists, padding; and the offset of the group count."""
    lists = struct.pack("<I", len(groups))
    lists += b"".join(struct.pack("<II", group_hash, ref) for group_hash, ref in groups)
    lists += struct.pack("<I", len(open_hashes)) + struct.pack(f"<{len(open_hashes)}I", *open_hashes)
    return _PADDING + lists + _PADDING, len(_PADDING)


def _groups(*refs: int) -> list[tuple[int, int]]:
    return [(key_hash(_STRINGS[ref]), ref) for ref in refs]


def test_the_open_hashes_resolve_to_their_group_keys() -> None:
    open_hashes = sorted(key_hash(key) for key in ("203", "49"))
    data, offset = _record(_groups(1, 2, 3), open_hashes)
    found = find_contents_groups(data, 0, len(data), _STRINGS)
    assert found is not None
    assert found.offset == offset
    assert found.group_count == 3
    assert found.size == 4 + 3 * 8 + 4 + 2 * 4
    assert [group.key_hash for group in found.open_groups] == open_hashes
    assert {group.key for group in found.open_groups} == {"203", "49"}
    hashes_start = offset + 4 + 3 * 8 + 4
    assert [group.offset for group in found.open_groups] == [hashes_start, hashes_start + 4]


def test_an_open_hash_no_group_has_keeps_no_key() -> None:
    stray = key_hash("999")
    data, _ = _record(_groups(1, 2), sorted([key_hash("84"), stray]))
    found = find_contents_groups(data, 0, len(data), _STRINGS)
    assert found is not None
    keys = {group.key_hash: group.key for group in found.open_groups}
    assert keys == {key_hash("84"): "84", stray: None}


def test_a_group_whose_hash_is_not_its_keys_is_no_list() -> None:
    data, _ = _record([*_groups(1), (key_hash("84") ^ 1, 2)], [key_hash("203")])
    assert find_contents_groups(data, 0, len(data), _STRINGS) is None


def test_unsorted_open_hashes_are_no_list() -> None:
    open_hashes = sorted(key_hash(key) for key in ("203", "84"))
    data, _ = _record(_groups(1, 2), open_hashes[::-1])
    assert find_contents_groups(data, 0, len(data), _STRINGS) is None


def test_a_record_without_decimal_strings_holds_no_list() -> None:
    data, _ = _record(_groups(1), [key_hash("203")])
    assert find_contents_groups(data, 0, len(data), ("getLevel()<5",)) is None
