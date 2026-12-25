"""All documented record layouts read back from a one-record built file."""

from __future__ import annotations

import struct

import pytest

from _common.pabr_offset import PabrOffsetRow
from .parser import parse_characterfunction_records

_CHARACTER = 40017
# Bytes of a record whose strings and lists are all empty, per layout (the doc's Function Record).
_EMPTY_RECORD_SIZES = {3: 732, 2: 732, 1: 724}
_SLOT_COUNT = 40


def _files(record_size: int, id_code: str = "H") -> tuple[bytes, list[PabrOffsetRow]]:
    """A data file whose one record is `record_size` zero bytes, and its offset row, past the inline character ID."""
    data = struct.pack(f"<I{id_code}", 1, _CHARACTER) + bytes(record_size)
    return data, [PabrOffsetRow(_CHARACTER, len(data) - record_size, record_size)]


@pytest.mark.parametrize("layout", sorted(_EMPTY_RECORD_SIZES))
def test_each_layout_reads_its_all_empty_record(layout: int) -> None:
    """Layouts 3 and 2 end in the `lightstone` slot, Layout 1 has `unknown_287` instead."""
    files = _files(_EMPTY_RECORD_SIZES[layout], "I" if layout == 3 else "H")
    (record,) = parse_characterfunction_records(*files)

    slot_keys = {slot.key for slot in record.slots}
    assert record.character_id == _CHARACTER
    assert len(record.slots) == _SLOT_COUNT
    assert ("lightstone" in slot_keys) == (layout >= 2)
    assert ("unknown_287" in slot_keys) == (layout == 1)


def test_a_record_of_no_documented_size_raises() -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_characterfunction_records(*_files(728))
