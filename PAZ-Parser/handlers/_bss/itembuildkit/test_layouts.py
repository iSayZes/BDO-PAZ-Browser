"""All four documented Entry layouts read back from a small built file."""

from __future__ import annotations

import struct

import pytest

from bdo_preview import set_handler_client
from .parser import parse_itembuildkit_entries

_U32 = struct.Struct("<I")
_STRINGS = ("checksiegetower(0);", "New_Icon/03_ETC/06_Housing/00056071.dds", "설치물")
# [Guild] Node/Conquest War Annex Assembly Tool places a Wooden Fence.
_ANNEX_TOOL = 59791
_WOODEN_FENCE = 2046
# item_key, character_key, use_condition, contents_event_type,
# contents_event_param1, icon_image_file: the head every layout shares.
_HEAD = (_ANNEX_TOOL, _WOODEN_FENCE, 0, 1, 15000, 1)
# Each layout's Entry as itembuildkit_bss.md writes it, and the values after the head.
_ENTRIES = {
    4: ("<IIIIIIIIIB", (2, 30000000, 0, 1)),
    3: ("<IHIIIIIIIB", (2, 30000000, 0, 1)),
    2: ("<IHIIIII", (2,)),
    1: ("<IHIIII", ()),
}


def _file(layout: int) -> bytes:
    entry_format, tail = _ENTRIES[layout]
    return _pabr(struct.pack(entry_format, *_HEAD, *tail))


def _pabr(entry: bytes) -> bytes:
    """One kit holding `entry`, and the string table it points into."""
    body = _U32.pack(1) + _U32.pack(1) + entry
    table = _U32.pack(len(_STRINGS)) + b"".join(
        struct.pack("<BI", 1, len(text) * 2) + text.encode("utf-16-le") for text in _STRINGS
    )
    return b"PABR" + body + table + _U32.pack(4 + len(body)) + _U32.pack(0)


@pytest.mark.parametrize("layout", sorted(_ENTRIES))
def test_each_layout_reads_the_same_head(layout: int) -> None:
    (record,) = parse_itembuildkit_entries(_file(layout))

    assert (record["item_key"], record["character_key"], record["contents_event_param1"]) == (
        _ANNEX_TOOL, _WOODEN_FENCE, 15000,
    )
    assert record["use_condition_text"] == "checksiegetower(0);"
    assert record["icon_image_file_text"].endswith("00056071.dds")


def test_a_layout_1_entry_has_no_description() -> None:
    (record,) = parse_itembuildkit_entries(_file(1))

    assert (record["description"], record["description_kr"]) == (None, "")
    assert (record["unknown_1a"], record["unknown_1e"], record["unknown_22"]) == (None, None, None)


def test_a_layout_2_entry_reads_its_description() -> None:
    (record,) = parse_itembuildkit_entries(_file(2))

    assert record["description_kr"] == "설치물"
    assert record["unknown_1a"] is None


def test_the_layout_covering_the_client_is_tried_first() -> None:
    set_handler_client(1784)

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 2: .*; Layout 4: .*; Layout 3: .*; Layout 1: "):
        parse_itembuildkit_entries(_pabr(bytes(30)))
