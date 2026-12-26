"""`shadowarenaskin.bss` from built files: the live client no longer ships it."""

from __future__ import annotations

import struct

import pytest

from bdo_models import PazEntry
from bdo_preview import set_handler_client
from .handler import ShadowArenaSkinBssHandler
from .parser import FILE_NAME, LAYOUTS, SkinLayout, parse_shadowarenaskin_records


_WARRIOR = 52
_MESHES = struct.pack("<I", 1) + struct.pack("<HI3B", 46766, 3, 14, 15, 16)


def _file(layout: SkinLayout) -> bytes:
    """One row whose string index N points at the string `text N`."""
    row = struct.pack("<HH", 1, 1)
    if layout.texts:
        row += struct.pack(f"<I{len(layout.texts)}I", 0, *range(len(layout.texts)))
    row += struct.pack("<B", _WARRIOR) + (b"\x02" if layout.has_skin_type else b"") + _MESHES
    row += bytes(4) if layout.has_last_u32 else b""
    head = b"PABR" + struct.pack("<I", 1) + row
    strings = [f"text {index}".encode("ascii") for index in range(len(layout.texts))]
    table = struct.pack("<I", len(strings)) + b"".join(struct.pack("<BI", 0, len(text)) + text for text in strings)
    return head + table + struct.pack("<II", len(head), 0)


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout-{layout.number}")
def test_each_layout_reads_its_own_file(layout: SkinLayout) -> None:
    set_handler_client(layout.clients[0].first)
    (record,) = parse_shadowarenaskin_records(_file(layout))

    assert (record["skin_index"], record["class_type"]) == (1, _WARRIOR)
    assert record["meshes"] == [{"mesh_key": 46766, "equip_slots": [14, 15, 16]}]
    assert [record[name] for name in layout.texts] == [f"text {index}" for index in range(len(layout.texts))]
    assert ("skin_type" in record) is layout.has_skin_type


def test_the_emptied_file_has_no_rows() -> None:
    assert parse_shadowarenaskin_records(b"PABR" + bytes(8) + struct.pack("<II", 8, 0)) == []


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout-{layout.number}")
def test_the_table_shows_each_layout(layout: SkinLayout) -> None:
    set_handler_client(layout.clients[0].first)
    handler = ShadowArenaSkinBssHandler()
    handler.lang = "en"
    entry = PazEntry("", f"gamecommondata/binary/{FILE_NAME}", 0, 0, 0, 0, 0)
    records = handler.get_records(_file(layout), entry, {})
    assert "46766: 14, 15, 16" in handler.render_records_page(records, 0, 1)


def test_a_truncated_file_shows_an_error() -> None:
    entry = PazEntry("", f"gamecommondata/binary/{FILE_NAME}", 0, 0, 0, 0, 0)
    handler = ShadowArenaSkinBssHandler()
    (record,) = handler.get_records(_file(LAYOUTS[0])[:-1], entry, {})
    assert FILE_NAME in record["_error"]
