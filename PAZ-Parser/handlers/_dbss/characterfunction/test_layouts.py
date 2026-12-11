"""Both documented record layouts read back from a one-record built file."""

from __future__ import annotations

import struct

import pytest

from _common.pabr_offset import PabrOffsetRow
from .parser import parse_characterfunction_records

_CHARACTER = 40017
# Bytes of a record whose strings and lists are all empty, per layout (the doc's Function Record).
_EMPTY_RECORD_SIZES = {2: 732, 1: 724}
_SLOT_COUNT = 40
# u32 record count, then the record's u16 inline character ID.
_RECORD_START = 6


def _files(record_size: int) -> tuple[bytes, list[PabrOffsetRow]]:
    """A data file whose one record is `record_size` zero bytes, and its offset row."""
    data = struct.pack("<IH", 1, _CHARACTER) + bytes(record_size)
    return data, [PabrOffsetRow(_CHARACTER, _RECORD_START, record_size)]


@pytest.mark.parametrize("layout", sorted(_EMPTY_RECORD_SIZES))
def test_each_layout_reads_its_all_empty_record(layout: int) -> None:
    """Layout 2 ends in the `lightstone` slot, Layout 1 has `unknown_287` instead."""
    (record,) = parse_characterfunction_records(*_files(_EMPTY_RECORD_SIZES[layout]))

    slot_keys = {slot.key for slot in record.slots}
    assert record.character_id == _CHARACTER
    assert len(record.slots) == _SLOT_COUNT
    assert ("lightstone" in slot_keys) == (layout == 2)
    assert ("unknown_287" in slot_keys) == (layout == 1)


def test_a_record_of_no_documented_size_raises() -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_characterfunction_records(*_files(728))
