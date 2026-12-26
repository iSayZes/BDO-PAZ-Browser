"""`employeestaticstatus.bss`: sailor and First Mate rows, one per level.

    PABR | u32 sailor_count | sailor_count x 132-byte row
    | u32 first_mate_count | first_mate_count x 132-byte row
    | 40-byte sailor options | six more u32 | string table
    | u32 string_table_start | u32 0

Each row is one employee key at one level, with 19 (ability type, value)
slots and the character whose name, title and icon the sailor uses. That is
Layout 8 (client 3561 on). Layouts 7 to 4 (clients 2743 to 3537) have a u16
`character_id` and six, five, four and none of the u32 after the options.
Layout 3 (clients 1340 to 2736) has 17 ability slots and no First Mate list,
Layout 2 (clients 1246 to 1338) 15 slots, and Layout 1 (client 1239) no
`action_index` either. Nothing in the file names its layout, so it is read
with the first layout, in client order, whose lists and options end where the
string table starts. Layouts in
docs/file-formats/bss/employeestaticstatus_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from typing import Any

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import check_pabr, check_rows_end, read_string_table, string_at


FILE_NAME = "employeestaticstatus.bss"

_MAGIC_SIZE = 4
_COUNT_SIZE = 4
_U32_SIZE = 4

# u8 category | u16 level | u16 employee_key | ability_slots x (u8 ability type | u32 value)
_ROW_HEAD = struct.Struct("<BHH")
_ABILITY = struct.Struct("<BI")
# The fields after the ability slots.
_TAIL_FIELDS = (
    "weight", "cabin_cost", "appetite", "loyalism", "loyal_reduce_tick", "icon_index", "character_id", "action_index",
)
_WIDE_TAIL = struct.Struct("<8I")
_NARROW_TAIL = struct.Struct("<6IHI")
_TAIL_WITHOUT_ACTION = struct.Struct("<6IH")

# Stored once, after the last list: the Employee_Option sheet.
_OPTIONS = struct.Struct("<qqIqqI")
_OPTION_FIELDS = (
    "loyal_reduce_cycle",
    "escape_cycle",
    "escape_rate",
    "maxest_for_family_employee",
    "employee_add_slot_max",
    "voyage_level_loyalty",
)
# The u32 newer clients added after the options, named by their offset after the last list.
_NEWER_OPTION_FIELDS = tuple(f"unknown_first_mate_rows_{offset:02x}" for offset in range(0x28, 0x40, 4))


@dataclass(frozen=True)
class FileLayout:
    """One documented File Layout and Employee Row shape. `number` is its Layout N in the doc."""

    number: int
    ability_slots: int
    # Counted lists: sailors, then First Mates from Layout 4 on.
    list_count: int
    # How many of `_NEWER_OPTION_FIELDS` follow the options.
    newer_option_count: int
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

    @property
    def options_size(self) -> int:
        return _OPTIONS.size + self.newer_option_count * _U32_SIZE


# Newest first. Client 1246 added action_index, client 1340 two ability slots,
# client 2743 two more and the First Mate list, clients 2825, 2872 and 2882 u32
# after the options, and client 3561 widened character_id.
LAYOUTS = (
    FileLayout(8, 19, list_count=2, newer_option_count=6, row_tail=_WIDE_TAIL, clients=(ClientRange(3561),)),
    FileLayout(7, 19, list_count=2, newer_option_count=6, row_tail=_NARROW_TAIL, clients=(ClientRange(2882, 3537),)),
    FileLayout(6, 19, list_count=2, newer_option_count=5, row_tail=_NARROW_TAIL, clients=(ClientRange(2872, 2872),)),
    FileLayout(5, 19, list_count=2, newer_option_count=4, row_tail=_NARROW_TAIL, clients=(ClientRange(2825, 2863),)),
    FileLayout(4, 19, list_count=2, newer_option_count=0, row_tail=_NARROW_TAIL, clients=(ClientRange(2743, 2819),)),
    FileLayout(3, 17, list_count=1, newer_option_count=0, row_tail=_NARROW_TAIL, clients=(ClientRange(1340, 2736),)),
    FileLayout(2, 15, list_count=1, newer_option_count=0, row_tail=_NARROW_TAIL, clients=(ClientRange(1246, 1338),)),
    FileLayout(1, 15, list_count=1, newer_option_count=0, row_tail=_TAIL_WITHOUT_ACTION, clients=(ClientRange(1239, 1239),)),
)
assert [layout.row_size for layout in LAYOUTS] == [132, 130, 130, 130, 130, 120, 110, 106]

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
    """Non-zero `(type, value)` pairs in slot order. An unused slot holds the value 0."""
    pairs: list[tuple[int, int]] = []
    for slot in range(layout.ability_slots):
        kind, value = _ABILITY.unpack_from(data, row_at + _ROW_HEAD.size + slot * _ABILITY.size)
        if value:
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
    category, level, employee_key = _ROW_HEAD.unpack_from(data, row_at)
    # Layout 1 has no action_index: the shorter tail leaves it None.
    values = layout.row_tail.unpack_from(data, row_at + layout.tail_offset)
    tail: dict[str, Any] = {**dict.fromkeys(_TAIL_FIELDS), **dict(zip(_TAIL_FIELDS, values))}
    return {
        "employee_key": employee_key,
        "level": level,
        "category": category,
        **tail,
        "icon_path": string_at(strings, tail["icon_index"]),
        **_ability_fields(_abilities(data, row_at, layout)),
    }


def _options(data: bytes, pos: int, layout: FileLayout) -> dict:
    """The values stored once after the lists. The ones `layout` lacks are None."""
    newer = struct.unpack_from(f"<{layout.newer_option_count}I", data, pos + _OPTIONS.size)
    return {
        **dict(zip(_OPTION_FIELDS, _OPTIONS.unpack_from(data, pos), strict=True)),
        **dict.fromkeys(_NEWER_OPTION_FIELDS),
        **dict(zip(_NEWER_OPTION_FIELDS, newer)),
    }


def parse_employeestaticstatus_records(data: bytes) -> list[dict]:
    """Every row of every list in file order, icons resolved, read with the
    first layout (in client order) whose lists and options end where the string
    table starts. Every row also holds the options, which the file stores once.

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

    check_rows_end(data, pos + layout.options_size, f"{FILE_NAME} rows")
    options = _options(data, pos, layout)
    return [{**record, **options} for record in records]
