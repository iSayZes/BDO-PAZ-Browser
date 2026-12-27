"""`mapdata_*/spawnplacementfieldgrid/<field_no>/7/`: the NPC and monster spawns by field grid square.

    x_y.bss            PABR | squares up to table_start | string table | u32 table_start | u32 0
                       square: u16 grid_x | u16 grid_z | u32 spawn_count | spawn_count x spawn
    fieldgridinfo.bss  PABR | (u16 grid_x | u16 grid_z) up to table_start | string table | trailer
    fileinfo.bss       PABR | (u16 cell_x | u16 cell_z) up to table_start | string table | trailer

The string table is empty in every file of client 3482. A cell file of clients
771 to 794 is only the squares, up to the end of the file. A spawn is a
variable-size record: a group key only when `has_spawn_group` is 1, a character
key only when `has_character` is 1 (a u32 from client 3561 on, a u16 before),
then counted waypoint and index position lists, and a spawn condition when
`has_condition` is 1. Layouts in
docs/file-formats/bss/x_y_bss.md, fieldgridinfo_bss.md and fileinfo_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import PABR_MAGIC
from _common.pabr_strings import TRAILER_SIZE, U32_SIZE, read_string_table, string_table_start
from _common.record_reader import RecordReader

# The registry key every `<x>_<y>.bss` cell reads under: `bdo_preview.GRID_CELL_KEY`,
# written out so a handler pack still imports on an exe older than that name.
CELL_FILE_KEY = "x_y.bss"
FIELDGRIDINFO_FILE = "fieldgridinfo.bss"
FILEINFO_FILE = "fileinfo.bss"
# The folder that holds the grid of each field, under `mapdata_*/`.
GRID_FOLDER = "spawnplacementfieldgrid"
# World units per field grid square side; `instancefield.dbss` multiplies
# `field_grid_sector_count` by the same number.
GRID_SQUARE_SIZE = 3700

_MAGIC_SIZE = 4
_PAIR = struct.Struct("<HH")
_SQUARE_HEAD = struct.Struct("<HHI")
_U8 = struct.Struct("<B")
_U16 = struct.Struct("<H")
_U32 = struct.Struct("<I")

# (record key, struct code) runs of the spawn record, split where a variable part follows.
_KEY_TO_GROUP_FLAG = (
    ("is_spawnable", "B"),
    ("key_index", "H"),
    ("key_sector_z", "h"),
    ("key_sector_x", "h"),
    ("key_type", "B"),
    ("key_top_byte", "B"),
    ("position_x", "f"),
    ("position_y", "f"),
    ("position_z", "f"),
    ("spawn_range", "H"),
    ("direction", "f"),
    ("spawn_type", "B"),
    ("has_spawn_group", "B"),
)
_SCENE_TO_HOUSE = (
    ("scene_sector_x", "i"),
    ("scene_sector_y", "i"),
    ("scene_sector_z", "i"),
    ("scene_type", "H"),
    ("scene_index", "H"),
    ("spawn_quantity", "B"),
    ("stable_key", "H"),
    ("stable_out_key", "H"),
    ("boot_time", "I"),
    ("boot_variable_time", "I"),
    ("spawn_delay_time", "I"),
    ("spawn_delay_variable_time", "I"),
    ("is_spawn_on_boot", "B"),
    ("is_spawn_on_real_time", "B"),
    ("is_main_channel_sync", "B"),
    ("is_command_spawn", "B"),
    ("respawn_number", "B"),
    ("spawn_squad_key", "I"),
    ("event_object_key", "I"),
    ("interaction_event_key", "I"),
    ("live_world_event_key", "I"),
    ("territory", "h"),
    ("action_index", "I"),
    ("dialog_index", "H"),
    ("dialog_update_time", "Q"),
    ("team_no", "q"),
    ("house_x", "f"),
    ("house_y", "f"),
    ("house_z", "f"),
    ("waypoint_count", "I"),
)
_WAYPOINTS_TAIL = (
    ("go_home_type", "H"),
    ("index_position_count", "I"),
)
_WAYPOINT = (("using_type", "B"), ("waypoint_key", "i"))
_INDEX_POSITION = (
    ("page_index", "H"),
    ("x", "f"),
    ("y", "f"),
    ("z", "f"),
    ("direction", "f"),
)
_CONDITION = (
    ("spawn_condition_type", "B"),
    ("spawn_start_hour", "h"),
    ("spawn_end_hour", "h"),
)


def _run(fields: tuple[tuple[str, str], ...]) -> tuple[struct.Struct, tuple[str, ...]]:
    return struct.Struct("<" + "".join(code for _, code in fields)), tuple(key for key, _ in fields)


_HEAD_RUN = _run(_KEY_TO_GROUP_FLAG)
_BODY_RUN = _run(_SCENE_TO_HOUSE)
_TAIL_RUN = _run(_WAYPOINTS_TAIL)
_WAYPOINT_RUN = _run(_WAYPOINT)
_INDEX_POSITION_RUN = _run(_INDEX_POSITION)
_CONDITION_RUN = _run(_CONDITION)


def _read(reader: RecordReader, run: tuple[struct.Struct, tuple[str, ...]]) -> dict:
    layout, keys = run
    return dict(zip(keys, reader.unpack(layout), strict=True))


def _read_list(reader: RecordReader, count: int, run: tuple[struct.Struct, tuple[str, ...]]) -> list[dict]:
    return [_read(reader, run) for _ in range(count)]


@dataclass(frozen=True)
class CellLayout:
    """One documented cell file. `number` is its Layout N in x_y_bss.md."""

    number: int
    character_key: struct.Struct
    # PABR before the squares, and a string table and trailer after them.
    has_string_table: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    CellLayout(3, _U32, True, (ClientRange(3561),)),
    CellLayout(2, _U16, True, (ClientRange(805, 3537),)),
    CellLayout(1, _U16, False, (ClientRange(771, 794),)),
)


def _read_spawn(reader: RecordReader, character_key: struct.Struct) -> dict:
    spawn = _read(reader, _HEAD_RUN)
    spawn["spawn_group_key"] = reader.unpack(_U16)[0] if spawn["has_spawn_group"] == 1 else None
    (spawn["has_character"],) = reader.unpack(_U8)
    spawn["character_key"] = reader.unpack(character_key)[0] if spawn["has_character"] == 1 else None
    spawn.update(_read(reader, _BODY_RUN))
    spawn["waypoints"] = _read_list(reader, spawn["waypoint_count"], _WAYPOINT_RUN)
    spawn.update(_read(reader, _TAIL_RUN))
    spawn["index_positions"] = _read_list(reader, spawn["index_position_count"], _INDEX_POSITION_RUN)
    (spawn["has_condition"],) = reader.unpack(_U8)
    spawn["condition"] = _read(reader, _CONDITION_RUN) if spawn["has_condition"] == 1 else None
    return spawn


def _rows_end(data: bytes, file_name: str) -> int:
    """Where the rows stop, from the trailer; the files have no row count after the magic.

    Raises ValueError on a bad magic, a trailer outside the file, or a string
    table with text in it: no field of these files reads one.
    """
    if len(data) < _MAGIC_SIZE + U32_SIZE + TRAILER_SIZE or data[:_MAGIC_SIZE] != PABR_MAGIC:
        raise ValueError(f"{file_name} has invalid magic.")
    end = string_table_start(data)
    if not _MAGIC_SIZE <= end <= len(data) - TRAILER_SIZE - U32_SIZE:
        raise ValueError(f"{file_name} string table offset 0x{end:X} is outside the file")
    if read_string_table(data):
        raise ValueError(f"{file_name} has strings in its string table; the layout has changed")
    return end


def parse_cell_spawns(data: bytes, file_name: str) -> list[dict]:
    """Every spawn of a cell file in file order, with the grid square it is listed under.

    Raises ValueError, naming where each layout broke, on a bad magic or
    trailer, a spawn that runs past the squares, or a non-empty string table.
    """
    return parse_with_layouts(LAYOUTS, file_name, lambda layout: _cell_spawns(data, file_name, layout))


def _cell_spawns(data: bytes, file_name: str, layout: CellLayout) -> list[dict]:
    pos, rows_end = (_MAGIC_SIZE, _rows_end(data, file_name)) if layout.has_string_table else (0, len(data))
    spawns: list[dict] = []
    while pos < rows_end:
        reader = RecordReader(data, pos, rows_end, f"{file_name} square at 0x{pos:X}")
        grid_x, grid_z, spawn_count = reader.unpack(_SQUARE_HEAD)
        for _ in range(spawn_count):
            spawn = _read_spawn(reader, layout.character_key)
            spawns.append({"grid_x": grid_x, "grid_z": grid_z, **spawn})
        pos = reader.pos
    return spawns


def parse_grid_pairs(data: bytes, file_name: str) -> list[tuple[int, int]]:
    """The (x, z) pairs of `fieldgridinfo.bss` or `fileinfo.bss`, in file order.

    Raises ValueError on a bad magic or trailer, pairs that do not fill the
    space before the string table, or a non-empty string table.
    """
    rows_end = _rows_end(data, file_name)
    rows_size = rows_end - _MAGIC_SIZE
    if rows_size % _PAIR.size:
        raise ValueError(f"{file_name} pairs take {rows_size} bytes, not a multiple of {_PAIR.size}")
    return [_PAIR.unpack_from(data, pos) for pos in range(_MAGIC_SIZE, rows_end, _PAIR.size)]


def grid_field_no(internal_path: str) -> int | None:
    """The `fieldinfo.bss` field number of a grid file, from its `<field_no>/<n>/` folder; None when the path has none."""
    parts = internal_path.replace("\\", "/").lower().split("/")
    if GRID_FOLDER not in parts:
        return None
    folder = parts[parts.index(GRID_FOLDER) + 1 :]
    return int(folder[0]) if len(folder) >= 2 and folder[0].isdigit() else None
