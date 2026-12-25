"""`employeestaticstatus.bss`: sailor and First Mate rows, one per level.

    PABR | u32 sailor_count | sailor_count x 132-byte row
    | u32 first_mate_count | first_mate_count x 132-byte row
    | 64-byte block | string table | u32 string_table_start | u32 0

Each row is one employee key at one level, with 19 (ability type, value)
slots and the character whose name, title and icon the sailor uses. That is
Layout 3 (client 3561 on). Layout 2 (clients 2882 to 3537) has a u16
`character_id` (a 130-byte row). Layout 1 (clients 1340 to 2736) does too and
has 17 ability slots (a 120-byte row), no First Mate list and a 40-byte block. Nothing in
the file names its layout, so it is read with the first layout, in client
order, whose lists and block end where the string table starts. Layouts in
docs/file-formats/bss/employeestaticstatus_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import check_pabr, check_rows_end, read_string_table, string_at


FILE_NAME = "employeestaticstatus.bss"

_MAGIC_SIZE = 4
_COUNT_SIZE = 4

# u8 job | u16 level | u16 employee_key | ability_slots x (u8 ability type | u32 value)
_ROW_HEAD = struct.Struct("<BHH")
_ABILITY = struct.Struct("<BI")
# u32 weight | u32 cabin_cost | u32 appetite | u32 max_condition | u32 unknown_74
# | u32 icon_index | character_id | u16 employee_key | u16 padding
_WIDE_TAIL = struct.Struct("<IIIIIIIHH")
_NARROW_TAIL = struct.Struct("<IIIIIIHHH")


@dataclass(frozen=True)
class FileLayout:
    """One documented File Layout and Employee Row shape. `number` is its Layout N in the doc."""

    number: int
    ability_slots: int
    # Counted lists: sailors, then First Mates from Layout 2 on.
    list_count: int
    # The block between the last list and the string table. Its fields are not decoded.
    unknown_block_size: int
    # The fields after the ability slots, from weight on.
    row_tail: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()

    @property
    def tail_offset(self) -> int:
        return _ROW_HEAD.size + self.ability_slots * _ABILITY.size

    @property
    def row_size(self) -> int:
        return self.tail_offset + self.row_tail.size


# Newest first. By client 2882 rows had 19 ability slots, the First Mate list
# and a 64-byte block. Clients 2743 to 2872 fit no layout. Client 3561 widened
# character_id.
LAYOUTS = (
    FileLayout(3, 19, list_count=2, unknown_block_size=64, row_tail=_WIDE_TAIL, clients=(ClientRange(3561),)),
    FileLayout(2, 19, list_count=2, unknown_block_size=64, row_tail=_NARROW_TAIL, clients=(ClientRange(2882, 3537),)),
    FileLayout(1, 17, list_count=1, unknown_block_size=40, row_tail=_NARROW_TAIL, clients=(ClientRange(1340, 2736),)),
)
assert [layout.row_size for layout in LAYOUTS] == [132, 130, 120]

# Three of the 19 slots carry this type, one past the highest used type, with value 0.
_UNUSED_ABILITY_TYPE = 19

# Ability types with a name in the Manage Sailors window, in the window's order
# (PANEL_SAILORMANAGER_SPEED to _SIGHT). Values are percent x 10,000.
STAT_FIELDS: dict[int, str] = {
    6: "endurance",
    7: "wits",
    8: "awareness",
    9: "strength",
    13: "patience",
    14: "focus",
    15: "force",
    16: "vision",
}


def _abilities(data: bytes, row_at: int, layout: FileLayout) -> list[tuple[int, int]]:
    """Non-zero `(type, value)` pairs in slot order; unused and zero slots are left out."""
    pairs: list[tuple[int, int]] = []
    for slot in range(layout.ability_slots):
        kind, value = _ABILITY.unpack_from(data, row_at + _ROW_HEAD.size + slot * _ABILITY.size)
        if kind != _UNUSED_ABILITY_TYPE and value:
            pairs.append((kind, value))
    return pairs


def _pairs_text(pairs: list[tuple[int, int]]) -> str:
    return ", ".join(f"{kind}: {value}" for kind, value in pairs)


def _ability_fields(pairs: list[tuple[int, int]]) -> dict:
    """One field per named stat (0 when the row lacks it), plus the raw text of all and of the unnamed types.

    `abilities` keeps every pair for export; `other_abilities` holds the types
    without a column, such as the First Mate skills 17 and 18.
    """
    values = dict(pairs)
    return {
        **{field: values.get(kind, 0) for kind, field in STAT_FIELDS.items()},
        "abilities": _pairs_text(pairs),
        "other_abilities": _pairs_text([(kind, value) for kind, value in pairs if kind not in STAT_FIELDS]),
    }


def _parse_row(data: bytes, row_at: int, strings: list[str], layout: FileLayout) -> dict:
    job, level, employee_key = _ROW_HEAD.unpack_from(data, row_at)
    (
        weight, cabin_cost, appetite, max_condition, unknown_74,
        icon_index, character_id, tail_employee_key, _padding,
    ) = layout.row_tail.unpack_from(data, row_at + layout.tail_offset)
    if tail_employee_key != employee_key:
        raise ValueError(
            f"{FILE_NAME} row at 0x{row_at:X} repeats key "
            f"{tail_employee_key}, expected {employee_key}"
        )
    return {
        "employee_key": employee_key,
        "level": level,
        "job": job,
        "character_id": character_id,
        "icon_index": icon_index,
        "icon_path": string_at(strings, icon_index),
        **_ability_fields(_abilities(data, row_at, layout)),
        "weight": weight,
        "cabin_cost": cabin_cost,
        "appetite": appetite,
        "max_condition": max_condition,
        "unknown_74": unknown_74,
    }


def parse_employeestaticstatus_records(data: bytes) -> list[dict]:
    """Every row of every list in file order, icons resolved, read with the
    first layout (in client order) whose lists and block end where the string
    table starts.

    Raises ValueError on a bad magic, or naming where each layout broke when
    none fits: then the row size has changed and every field is suspect.
    """
    check_pabr(data, FILE_NAME)
    strings = read_string_table(data)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_lists(data, strings, layout))


def _parse_lists(data: bytes, strings: list[str], layout: FileLayout) -> list[dict]:
    """Every row under `layout`. Raises ValueError where the layout breaks."""
    records: list[dict] = []
    pos = _MAGIC_SIZE
    for _ in range(layout.list_count):
        if pos + _COUNT_SIZE > len(data):
            raise ValueError(f"{FILE_NAME} list count at 0x{pos:X} is past the end of the file")
        count = u32(data, pos)
        pos += _COUNT_SIZE
        rows_end = pos + count * layout.row_size
        if rows_end > len(data):
            raise ValueError(f"{FILE_NAME} declares {count} rows past the end of the file")
        rows = range(pos, rows_end, layout.row_size)
        records.extend(_parse_row(data, row_at, strings, layout) for row_at in rows)
        pos = rows_end

    check_rows_end(data, pos + layout.unknown_block_size, f"{FILE_NAME} rows")
    return records
