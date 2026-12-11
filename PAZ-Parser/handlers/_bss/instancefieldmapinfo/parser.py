"""`instancefieldmapinfo.bss`: map data per instance field key.

    PABR | u32 count | count x record | string table | u32 table_start | u32 0
    record: 196 fixed bytes | u32 hash_count | u32[hash_count]
            | u32 spawn_count | f32[3][spawn_count] | (f32, u32) when spawn_count

The key is the `instancefield.dbss` field key. Title and description are
`GAME` sheet keys, the image a `ui_texture` path with a pixel region.
Field names follow the `InstanceEnterPosition` sheet columns (MaxUser,
MaxTeamCount, isSeasonOnly, MinUser, isShowNameWnehCamoflage,
restrictTerritory). That is Layout 2 (client 2503 on). A Layout 1 record
(clients 1685 to 2005) is 180 fixed bytes: no description, a 12-byte
unknown_a0 and nothing after unknown_b0. Nothing in the file names its
layout, so it is read with the first layout, in client order, whose records
end where the string table starts. Layouts in
docs/file-formats/bss/instancefieldmapinfo_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass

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
_HEAD = struct.Struct("<HII4fIIBII4H")
# +0x33 unknown_33, the same in every record
_FILLER_SIZE = 0x9D - 0x33
# +0x9D u8, +0x9E u16, +0xA0 zero
_MIDDLE = struct.Struct("<BH8x")
# +0xA8 entry item, +0xAC, +0xB0 zero, +0xB4, +0xB8 zero
_TAIL = struct.Struct("<II4xI4x")
# Where `description` sits in `_HEAD`.
_DESCRIPTION_AT = 8
# Layout 1: no description, a 12-byte unknown_a0 and nothing after unknown_b0.
_HEAD_1 = struct.Struct("<HII4fIBII4H")
_MIDDLE_1 = struct.Struct("<BH12x")
_TAIL_1 = struct.Struct("<II4x")
_COUNT = struct.Struct("<I")
_VEC3 = struct.Struct("<3f")
_SPAWN_TAIL = struct.Struct("<fI")
# restrict_territory value for "no territory".
_NO_TERRITORY = 0xFFFF


RecordRead = Callable[[RecordReader, list[str]], dict]


def _record(head: tuple, strings: list[str], middle: tuple, entry_item_id: int, unknown_ac: int) -> dict:
    """The fields both layouts store, from Layout 2 `head` order without the description."""
    key, max_user, max_team_count, x, y, z, radius, title_ref, is_season_only, min_user, image_ref, *region = head
    is_show_name_when_camouflage, restrict_territory = middle
    return {
        "key": key,
        "title_key": string_at(strings, title_ref),
        "x": x,
        "y": y,
        "z": z,
        "radius": radius,
        "image_path": ui_texture_path(string_at(strings, image_ref)),
        "image_region": region,
        "entry_item_id": entry_item_id,
        "max_user": max_user,
        "min_user": min_user,
        "max_team_count": max_team_count,
        "is_season_only": bool(is_season_only),
        "is_show_name_when_camouflage": bool(is_show_name_when_camouflage),
        "restrict_territory_key": None if restrict_territory == _NO_TERRITORY else restrict_territory,
        "unknown_ac": unknown_ac,
    }


def _read_record_2(reader: RecordReader, strings: list[str]) -> dict:
    head = reader.unpack(_HEAD)
    reader.skip(_FILLER_SIZE)
    middle = reader.unpack(_MIDDLE)
    entry_item_id, unknown_ac, unknown_b4 = reader.unpack(_TAIL)
    (hash_count,) = reader.unpack(_COUNT)
    hashes = [reader.unpack(_COUNT)[0] for _ in range(hash_count)]
    (spawn_count,) = reader.unpack(_COUNT)
    spawns = [list(reader.unpack(_VEC3)) for _ in range(spawn_count)]
    spawn_f32, spawn_u32 = reader.unpack(_SPAWN_TAIL) if spawn_count else (None, None)
    return {
        **_record(head[:_DESCRIPTION_AT] + head[_DESCRIPTION_AT + 1 :], strings, middle, entry_item_id, unknown_ac),
        "description_key": string_at(strings, head[_DESCRIPTION_AT]),
        "spawns": spawns,
        "unknown_b4": unknown_b4,
        "unknown_hashes": hashes,
        "unknown_spawn_f32": spawn_f32,
        "unknown_spawn_u32": spawn_u32,
    }


def _read_record_1(reader: RecordReader, strings: list[str]) -> dict:
    head = reader.unpack(_HEAD_1)
    reader.skip(_FILLER_SIZE)
    middle = reader.unpack(_MIDDLE_1)
    entry_item_id, unknown_ac = reader.unpack(_TAIL_1)
    # Fields and lists Layout 1 does not store.
    return {
        **_record(head, strings, middle, entry_item_id, unknown_ac),
        "description_key": None,
        "spawns": None,
        "unknown_b4": None,
        "unknown_hashes": None,
        "unknown_spawn_f32": None,
        "unknown_spawn_u32": None,
    }


@dataclass(frozen=True)
class RecordLayout:
    """One documented Record shape. `number` is its Layout N in the doc."""

    number: int
    read: RecordRead
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Layout 2 added the description and the lists.
LAYOUTS = (
    RecordLayout(2, _read_record_2, (ClientRange(2503),)),
    RecordLayout(1, _read_record_1, (ClientRange(1685, 2005),)),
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
