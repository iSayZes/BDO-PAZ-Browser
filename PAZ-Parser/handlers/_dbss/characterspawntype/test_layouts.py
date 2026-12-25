"""All documented record layouts read back from a one-record built file."""

from __future__ import annotations

import struct

import pytest

from .parser import SPAWN_TYPE_NAMES, parse_characterspawntype_records

_CHARACTER = 59279
# Flags per record, per layout (the doc's Record tables).
_ROLE_COUNTS = {3: 47, 2: 46, 1: 42}


def _file(role_count: int, id_code: str = "H") -> bytes:
    """A one-record file whose record sets `Unknown41`, the last value every layout holds."""
    roles = bytearray(role_count)
    roles[SPAWN_TYPE_NAMES.index("Unknown41")] = 1
    return struct.pack(f"<I{id_code}", 1, _CHARACTER) + bytes(roles)


@pytest.mark.parametrize("layout", sorted(_ROLE_COUNTS))
def test_each_layout_reads_its_record(layout: int) -> None:
    (record,) = parse_characterspawntype_records(_file(_ROLE_COUNTS[layout], "I" if layout == 3 else "H"))

    assert record["character_id"] == _CHARACTER
    assert len(record["roles"]) == _ROLE_COUNTS[layout]
    assert [SPAWN_TYPE_NAMES[i] for i, flag in enumerate(record["roles"]) if flag] == ["Unknown41"]


def test_a_record_of_no_documented_size_raises() -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_characterspawntype_records(_file(44))
