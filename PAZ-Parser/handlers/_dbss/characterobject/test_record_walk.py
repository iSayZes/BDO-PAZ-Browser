"""The full record grammar of docs/file-formats/dbss/characterobject_dbss.md, walked on the installed client.

The handler reads only the record prefix and the icon index scans for the icon
path, so nothing in production walks a whole record. These tests keep the
documented layout honest: every record must end exactly at its
`data_size`, and the walked icon path must agree with the scan.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

import pytest

from _common.binary import u32
from _common.pabr_offset import PabrOffsetRow, parse_pabr_offset_rows
from _common.prefixed_string import read_prefixed_at
from _dbss.characterobject.parser import build_character_icon_index
from tests.fixtures import load_binary_fixture
from tests.offset_rows import index_key

# object_kind and three more u8 before model_path.
_KIND_SIZE = 4
_COLLISION_SIZE = 1
# Layouts 3 and 4 (client 3537 on). Layout 2 faces were 140 bytes (characterobject_dbss.md).
_FACE = 68
_PLACEMENT_BLOCK = 333
# item_drop_key, using_time and interior_point
_AFTER_HOUSE_ICON = 16
# Without summon_character, the one character key in it: u32 in Layout 4, u16 in Layout 3.
_USE_BLOCK = 148
_ACTION_HASH = 4
_ICON_SLOTS = 4
# siege_resources to repair_item
_RECORD_TAIL = 24

_ICON_FILE = re.compile(r"(?i)(?:new_)?icon/[ -~]+\.(?:dds|png)")


@dataclass
class _Cursor:
    data: bytes
    at: int
    end: int

    def ascii(self) -> str:
        text, self.at = read_prefixed_at(self.data, self.at, self.end, wide=False)
        return text

    def wide(self) -> str:
        text, self.at = read_prefixed_at(self.data, self.at, self.end, wide=True)
        return text

    def count(self) -> int:
        value = u32(self.data, self.at)
        self.at += 4
        return value

    def skip(self, size: int) -> None:
        self.at += size


@dataclass(frozen=True)
class _Walked:
    end: int
    icon_path: str
    desc_feature_1_kr: str


def _walk(data: bytes, row: PabrOffsetRow, key_size: int) -> _Walked:
    cursor = _Cursor(data, row.offset + key_size + _KIND_SIZE, row.offset + row.size)
    cursor.ascii()  # model_path
    cursor.ascii()  # household_mesh_path
    cursor.ascii()  # household_name
    cursor.skip(_COLLISION_SIZE)
    floor_count = cursor.count()
    layer_count = cursor.count()
    assert floor_count == layer_count
    for _ in range(layer_count):
        for _ in range(cursor.count()):  # hull_count
            cursor.skip(cursor.count() * _FACE)  # face_count faces
    cursor.skip(_PLACEMENT_BLOCK)
    cursor.ascii()  # house_icon_path
    cursor.skip(_AFTER_HOUSE_ICON)
    cursor.ascii()  # desc_area
    desc_feature_1_kr = cursor.wide()
    cursor.wide()  # desc_feature_2_kr
    cursor.skip(_USE_BLOCK + key_size)
    cursor.ascii()  # action_name
    cursor.skip(_ACTION_HASH)
    icons = [cursor.ascii() for _ in range(_ICON_SLOTS)]
    cursor.skip(_RECORD_TAIL)
    return _Walked(cursor.at, icons[0], desc_feature_1_kr)


@pytest.fixture(scope="module")
def tables() -> tuple[bytes, bytes]:
    return (
        load_binary_fixture("characterobject.dbss"),
        load_binary_fixture("characterobjectoffset.dbss"),
    )


@pytest.fixture(scope="module")
def walked(tables: tuple[bytes, bytes]) -> dict[int, tuple[PabrOffsetRow, _Walked]]:
    data, offset = tables
    key_size = index_key(offset).size
    return {row.entry_id: (row, _walk(data, row, key_size)) for row in parse_pabr_offset_rows(offset)}


def test_every_record_walks_to_its_data_size(
    walked: dict[int, tuple[PabrOffsetRow, _Walked]],
) -> None:
    short = [
        character_id
        for character_id, (row, record) in walked.items()
        if record.end != row.offset + row.size
    ]

    assert not short, f"records that do not end at data_size: {short[:5]}"


def test_a_house_record_holds_its_icon_and_text(
    walked: dict[int, tuple[PabrOffsetRow, _Walked]],
) -> None:
    # Velia 4: icon_path is the icon the house list shows.
    _, house = walked[2101]

    assert house.icon_path == "Icon/New_Icon/03_ETC/06_Housing/2101-1.dds"
    assert house.desc_feature_1_kr


def test_icon_scan_agrees_with_the_walked_icon_path(
    tables: tuple[bytes, bytes],
    walked: dict[int, tuple[PabrOffsetRow, _Walked]],
) -> None:
    """The scan keeps every well-formed walked icon, and finds none where the walk has none."""
    index = build_character_icon_index(*tables)

    for character_id, (_, record) in walked.items():
        scanned = index.get(character_id)
        if not record.icon_path:
            assert scanned is None, character_id
        elif _ICON_FILE.fullmatch(record.icon_path):
            assert scanned is not None and scanned.endswith(record.icon_path.lower()), character_id
