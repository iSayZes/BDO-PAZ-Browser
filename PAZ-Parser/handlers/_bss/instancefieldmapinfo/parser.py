"""`instancefieldmapinfo.bss`: map data per instance field key.

    PABR | u32 count | count x record | string table | u32 table_start | u32 0
    record: fixed fields | u32 hash_count | u32[hash_count]
            | u32 spawn_count | f32[3][spawn_count] | (f32, u32) when spawn_count

The key is the `instancefield.dbss` field key. Title and description are
`GAME` sheet keys, the image a `ui_texture` path with a pixel region.
Field names follow the `InstanceEnterPosition` sheet columns. Clients added
the fields one group at a time, so a layout is the set of optional groups its
record holds (`RecordPart`), always in the same order. Nothing in the file
names its layout: it is read with the first layout, in client order, whose
records end where the string table starts. Layouts in
docs/file-formats/bss/instancefieldmapinfo_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum
from typing import Any

from _bss.stringtable.parser import GAME_SHEET, parse_sheet_key_hashes
from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import (
    HEADER_SIZE,
    check_rows_end,
    checked_string_table_start,
    read_string_table,
    string_at,
)
from _common.record_reader import RecordReader
from _common.ui_texture import ui_texture_path


_FILE = "instancefieldmapinfo.bss"
# key, max_user, max_team_count, x, y, z, radius, title
_HEAD = struct.Struct("<HII4fI")
# image, image_region
_IMAGE = struct.Struct("<I4H")
# An enter_replay buffer of 51 UTF-16 units, empty in every record.
_ENTER_REPLAY_SIZE = 51 * 2
_U8 = struct.Struct("<B")
_U16 = struct.Struct("<H")
_U32 = struct.Struct("<I")
# An item key and its u64 count.
_ITEM = struct.Struct("<IQ")
_UNKNOWN_A0_SIZE = 8
_VEC3 = struct.Struct("<3f")
_SPAWN_TAIL = struct.Struct("<fI")
# restrict_territory value for "no territory".
_NO_TERRITORY = 0xFFFF


class RecordPart(Enum):
    """A group of fields only some layouts store, in record order."""

    DESCRIPTION = "description"
    SEASON_ONLY = "season_only"
    MIN_USER = "min_user"
    IMAGE = "image"
    ENTER_CAMERA = "enter_camera"
    ENTER_REPLAY = "enter_replay"
    CAMOUFLAGE_NAME = "camouflage_name"
    TERRITORY = "territory"
    # The item an entry exchange takes, before the entry item.
    EXCHANGE_ITEM = "exchange_item"
    # Eight zero bytes where EXCHANGE_ITEM was.
    UNKNOWN_A0 = "unknown_a0"
    ENTRY_ITEM = "entry_item"
    LIMIT_TIME = "limit_time"
    HASHES = "hashes"
    SPAWNS = "spawns"


# Every field of an optional part: None in the records of a layout without it.
_ABSENT_FIELDS: dict[str, Any] = dict.fromkeys((
    "description_key", "is_season_only", "min_user", "image_path", "image_region", "enter_camera",
    "is_show_name_when_camouflage", "restrict_territory_key", "exchange_item_key", "exchange_item_count",
    "entry_item_key", "entry_item_count", "limit_time", "unknown_str_ref", "unknown_hashes", "spawns",
    "unknown_spawn_f32", "unknown_spawn_u32",
))

PartRead = Callable[[RecordReader, list[str]], dict[str, Any]]


def _one(reader: RecordReader, fmt: struct.Struct) -> int:
    (value,) = reader.unpack(fmt)
    return value


def _read_image(reader: RecordReader, strings: list[str]) -> dict[str, Any]:
    image_ref, *region = reader.unpack(_IMAGE)
    return {"image_path": ui_texture_path(string_at(strings, image_ref)), "image_region": region}


def _read_enter_replay(reader: RecordReader, strings: list[str]) -> dict[str, Any]:
    """Skip the replay name: it is empty, and the bytes behind it are leftover memory."""
    reader.skip(_ENTER_REPLAY_SIZE)
    return {}


def _read_territory(reader: RecordReader, strings: list[str]) -> dict[str, Any]:
    territory = _one(reader, _U16)
    return {"restrict_territory_key": None if territory == _NO_TERRITORY else territory}


def _read_unknown_a0(reader: RecordReader, strings: list[str]) -> dict[str, Any]:
    reader.skip(_UNKNOWN_A0_SIZE)
    return {}


def _item_read(role: str) -> PartRead:
    def read(reader: RecordReader, strings: list[str]) -> dict[str, Any]:
        item_key, item_count = reader.unpack(_ITEM)
        return {f"{role}_key": item_key, f"{role}_count": item_count}

    return read


def _read_limit_time(reader: RecordReader, strings: list[str]) -> dict[str, Any]:
    return {"limit_time": _one(reader, _U32), "unknown_str_ref": string_at(strings, _one(reader, _U32))}


def _read_hashes(reader: RecordReader, strings: list[str]) -> dict[str, Any]:
    return {"unknown_hashes": [_one(reader, _U32) for _ in range(_one(reader, _U32))]}


def _read_spawns(reader: RecordReader, strings: list[str]) -> dict[str, Any]:
    spawns = [list(reader.unpack(_VEC3)) for _ in range(_one(reader, _U32))]
    spawn_f32, spawn_u32 = reader.unpack(_SPAWN_TAIL) if spawns else (None, None)
    return {"spawns": spawns, "unknown_spawn_f32": spawn_f32, "unknown_spawn_u32": spawn_u32}


_PART_READS: dict[RecordPart, PartRead] = {
    RecordPart.DESCRIPTION: lambda reader, strings: {"description_key": string_at(strings, _one(reader, _U32))},
    RecordPart.SEASON_ONLY: lambda reader, strings: {"is_season_only": bool(_one(reader, _U8))},
    RecordPart.MIN_USER: lambda reader, strings: {"min_user": _one(reader, _U32)},
    RecordPart.IMAGE: _read_image,
    RecordPart.ENTER_CAMERA: lambda reader, strings: {"enter_camera": string_at(strings, _one(reader, _U32))},
    RecordPart.ENTER_REPLAY: _read_enter_replay,
    RecordPart.CAMOUFLAGE_NAME: lambda reader, strings: {"is_show_name_when_camouflage": bool(_one(reader, _U8))},
    RecordPart.TERRITORY: _read_territory,
    RecordPart.EXCHANGE_ITEM: _item_read("exchange_item"),
    RecordPart.UNKNOWN_A0: _read_unknown_a0,
    RecordPart.ENTRY_ITEM: _item_read("entry_item"),
    RecordPart.LIMIT_TIME: _read_limit_time,
    RecordPart.HASHES: _read_hashes,
    RecordPart.SPAWNS: _read_spawns,
}


@dataclass(frozen=True)
class RecordLayout:
    """One documented Record shape. `number` is its Layout N in the doc."""

    number: int
    parts: frozenset[RecordPart]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()

    def read(self, reader: RecordReader, strings: list[str]) -> dict[str, Any]:
        key, max_user, max_team_count, x, y, z, radius, title_ref = reader.unpack(_HEAD)
        record: dict[str, Any] = {
            "key": key,
            "title_key": string_at(strings, title_ref),
            "x": x,
            "y": y,
            "z": z,
            "radius": radius,
            "max_user": max_user,
            "max_team_count": max_team_count,
            **_ABSENT_FIELDS,
        }
        for part, read_part in _PART_READS.items():
            if part in self.parts:
                record |= read_part(reader, strings)
        return record


_LAYOUT_8 = frozenset({
    RecordPart.SEASON_ONLY, RecordPart.MIN_USER, RecordPart.IMAGE, RecordPart.ENTER_CAMERA,
    RecordPart.ENTER_REPLAY, RecordPart.CAMOUFLAGE_NAME, RecordPart.TERRITORY,
})
_LAYOUT_7 = _LAYOUT_8 - {RecordPart.TERRITORY}
_LAYOUT_6 = _LAYOUT_7 - {RecordPart.CAMOUFLAGE_NAME}
_LAYOUT_5 = _LAYOUT_6 - {RecordPart.ENTER_REPLAY}
_LAYOUT_4 = _LAYOUT_5 - {RecordPart.ENTER_CAMERA}
_LAYOUT_3 = _LAYOUT_4 - {RecordPart.IMAGE}
_LAYOUT_2 = _LAYOUT_3 - {RecordPart.MIN_USER}
_LAYOUT_10 = _LAYOUT_8 | {
    RecordPart.DESCRIPTION, RecordPart.UNKNOWN_A0, RecordPart.ENTRY_ITEM, RecordPart.HASHES,
}
_LAYOUT_11 = _LAYOUT_10 | {RecordPart.LIMIT_TIME}

# Newest first.
LAYOUTS = (
    RecordLayout(12, _LAYOUT_11 | {RecordPart.SPAWNS}, (ClientRange(2503),)),
    RecordLayout(11, _LAYOUT_11, (ClientRange(2025, 2498),)),
    RecordLayout(10, _LAYOUT_10, (ClientRange(2011, 2011),)),
    RecordLayout(9, _LAYOUT_8 | {RecordPart.EXCHANGE_ITEM, RecordPart.ENTRY_ITEM}, (ClientRange(1685, 2005),)),
    RecordLayout(8, _LAYOUT_8, (ClientRange(1659, 1680),)),
    RecordLayout(7, _LAYOUT_7, (ClientRange(1622, 1649),)),
    RecordLayout(6, _LAYOUT_6, (ClientRange(1608, 1614),)),
    RecordLayout(5, _LAYOUT_5, (ClientRange(1565, 1602),)),
    RecordLayout(4, _LAYOUT_4, (ClientRange(1481, 1559),)),
    RecordLayout(3, _LAYOUT_3, (ClientRange(1439, 1474),)),
    RecordLayout(2, _LAYOUT_2, (ClientRange(1416, 1433),)),
    RecordLayout(1, frozenset(), (ClientRange(1409, 1409),)),
)


def _parse(data: bytes, table_start: int, strings: list[str], layout: RecordLayout) -> list[dict]:
    reader = RecordReader(data, HEADER_SIZE, table_start, _FILE)
    records = [layout.read(reader, strings) for _ in range(u32(data, 4))]
    check_rows_end(data, reader.pos, f"{_FILE} records")
    return records


def parse_instancefieldmapinfo_records(data: bytes) -> list[dict]:
    """Every record in file order, with its strings resolved, read with the
    first layout (in client order) whose records end where the string table
    starts.

    Raises ValueError on a bad magic, or, naming where each layout broke,
    when no layout fits.
    """
    table_start = checked_string_table_start(data, _FILE)
    strings = read_string_table(data)
    return parse_with_layouts(LAYOUTS, _FILE, lambda layout: _parse(data, table_start, strings, layout))


def build_instance_field_title_index(data: bytes, stringtable: bytes) -> dict[int, int]:
    """INSTANCE_FIELD_TITLE: field key -> `GAME` sheet hash of its title key.

    Fields without a title key, or whose key `stringtable.bss` lacks, are left out.
    """
    hashes = parse_sheet_key_hashes(stringtable, [GAME_SHEET])[GAME_SHEET]
    index: dict[int, int] = {}
    for record in parse_instancefieldmapinfo_records(data):
        key_hash = hashes.get(record["title_key"])
        if key_hash is not None:
            index[record["key"]] = key_hash
    return index
