"""`autochessexperience.dbss`, read from a file built here: the live client does not ship it."""

from __future__ import annotations

import struct

import pytest

from bdo_models import PazEntry

from .handler import AutoChessExperienceHandler, auto_chess_experience_offset_handler
from .parser import FILE_NAME, ROW, parse_autochessexperience_records


_ENTRY = PazEntry("", f"gamecommondata/binary/{FILE_NAME}", 0, 0, 0, 0, 0)
_FILE = struct.pack("<I", 2) + ROW.pack(1, 100) + ROW.pack(2, 4000)


def test_every_row_is_a_level_and_its_experience() -> None:
    assert parse_autochessexperience_records(_FILE) == [
        {"level": 1, "need_exp": 100},
        {"level": 2, "need_exp": 4000},
    ]


@pytest.mark.parametrize("data", [_FILE[:-1], _FILE + b"\x00"], ids=["truncated", "longer"])
def test_a_wrong_size_gives_the_error_record(data: bytes) -> None:
    with pytest.raises(ValueError):
        parse_autochessexperience_records(data)
    (record,) = AutoChessExperienceHandler().get_records(data, _ENTRY, {})
    assert FILE_NAME in record["_error"]


def test_the_page_groups_the_digits() -> None:
    handler = AutoChessExperienceHandler()
    html = handler.render_records_page(handler.get_records(_FILE, _ENTRY, {}), 0, 10)
    assert "4,000" in html


def test_the_index_is_keyed_by_the_level() -> None:
    data = struct.pack("<I", 1) + struct.pack("<III", 2, 4 + ROW.size, ROW.size)
    (record,) = auto_chess_experience_offset_handler().get_records(data, _ENTRY, {})
    assert record == {"level": 2, "data_offset": 4 + ROW.size, "data_size": ROW.size}
