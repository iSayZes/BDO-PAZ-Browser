"""All documented record layouts read back from a one-record built file."""

from __future__ import annotations

import struct

import pytest

from _common.pabr_offset import PabrOffsetRow
from .layout import LAYOUTS, FunctionLayout
from .parser import parse_characterfunction_records

_CHARACTER = 40017
# Bytes of a record whose strings and lists are all empty, per layout (the doc's Function Record).
_EMPTY_RECORD_SIZES = {
    17: 732, 16: 732, 15: 731, 14: 721, 13: 739, 12: 760, 11: 777, 10: 776, 9: 759,
    8: 758, 7: 741, 6: 724, 5: 707, 4: 690, 3: 673, 2: 656, 1: 635,
}


def _files(record_size: int, id_code: str = "H") -> tuple[bytes, list[PabrOffsetRow]]:
    """A data file whose one record is `record_size` zero bytes, and its offset row, past the inline character ID."""
    data = struct.pack(f"<I{id_code}", 1, _CHARACTER) + bytes(record_size)
    return data, [PabrOffsetRow(_CHARACTER, len(data) - record_size, record_size)]


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout {layout.number}")
def test_each_layout_reads_its_all_empty_record(layout: FunctionLayout) -> None:
    """The sizes differ, so the slots read tell which layout was picked."""
    files = _files(_EMPTY_RECORD_SIZES[layout.number], layout.id_code)
    (record,) = parse_characterfunction_records(*files)

    assert record.character_id == _CHARACTER
    assert [slot.key for slot in record.slots] == [slot.key for slot in layout.slots]
    assert list(record.tail) == [field.name for field in layout.tail]


def test_a_record_of_no_documented_size_raises() -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_characterfunction_records(*_files(700))
