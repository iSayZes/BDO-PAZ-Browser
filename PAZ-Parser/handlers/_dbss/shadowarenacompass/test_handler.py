"""`shadowarenacompass.dbss` from built files: only client 1261 has rows and the live client has no file."""

from __future__ import annotations

import struct

import pytest

from bdo_models import PazEntry
from .handler import ShadowArenaCompassHandler, shadow_arena_compass_offset_handler
from .parser import FILE_NAME, OFFSET_FILE, parse_shadowarenacompass_records


_ICON = "ShadowArena/Basic/SA_Character_00.dds"
_ROW = struct.pack("<HQ", 27987, len(_ICON)) + _ICON.encode("ascii")
_FILE = struct.pack("<I", 1) + _ROW


def _entry(name: str) -> PazEntry:
    return PazEntry("", f"gamecommondata/binary/{name}", 0, 0, 0, 0, 0)


def test_a_row_holds_a_character_and_its_icon() -> None:
    assert parse_shadowarenacompass_records(_FILE) == [{"character_key": 27987, "icon_path": _ICON}]


def test_a_file_without_rows_reads_empty() -> None:
    assert parse_shadowarenacompass_records(bytes(4)) == []


def test_a_truncated_file_raises() -> None:
    with pytest.raises(ValueError):
        parse_shadowarenacompass_records(_FILE[:-1])


def test_the_table_shows_the_icon_path() -> None:
    handler = ShadowArenaCompassHandler()
    handler.lang = "en"
    records = handler.get_records(_FILE, _entry(FILE_NAME), {})
    assert f"ui_texture/{_ICON.lower()}" in handler.render_records_page(records, 0, 1)


def test_the_offset_file_points_at_the_row_start() -> None:
    handler = shadow_arena_compass_offset_handler()
    handler.lang = "en"
    (record,) = handler.get_records(struct.pack("<IHII", 1, 27987, 4, len(_ROW)), _entry(OFFSET_FILE), {})
    assert record == {"character_key": 27987, "data_offset": 4, "data_size": len(_ROW)}
