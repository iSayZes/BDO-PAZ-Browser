"""`employeecharactership.dbss`: ship settings per boat character.

A u32 row count, then rows back to back to the end of the file: the u32
character key, sailor limit and positions, rations, the cannon setup, the
ration and cannonball recovery prices, the restoration cost, 8 unknown
bytes, the cannon and ship skill flags, the manual cannon fire values and a
u64-prefixed UTF-16 condition script. `employeecharactershipoffset.dbss`
points at each row start, so the walk from the start needs no index.
That is Layout 3 (client 3561 on). Layout 2 (clients 1340 to 1481 and 3144 to
3537) has a u16 character key. Layout 1 (clients 1485 to 3133) does too and
ends each row with two more f32, `ship_food_tent_recovery` and `ship_cannon_tent_recovery`,
which are None under the others. Nothing in the file names its layout, so it is read with the first layout, in client order, whose rows
end at the last byte. Layouts in
docs/file-formats/dbss/employeecharactership_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import parse_bare_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "employeecharactership.dbss"
OFFSET_FILE = "employeecharactershipoffset.dbss"

_COUNT_SIZE = 4
# The 66 fixed bytes from employee_max to manual_cannon_fire_decrease_cool_time.
_SETTINGS_FORMAT = "IIIIfffffBBBfBBffffIB"
_FIXED_FIELDS = (
    "character_key",
    "employee_max",
    "employee_spawn_count",
    "food_max",
    "ocean_ship_cannon_setup",
    "ship_food_recovery",
    "ship_cannon_recovery",
    "damage_diagram_restoration_cost",
    "ocean_ship_angle",
    "ocean_ship_wind",
    "is_summon_full",
    "new_cannon_ship_ui",
    "new_cannon_count",
    "new_cannon_speed",
    "ocean_ship_skill_ui",
    "manual_cannon_fire",
    "manual_cannon_fire_min_length",
    "manual_cannon_fire_max_length",
    "manual_cannon_fire_random_dist",
    "manual_cannon_fire_random_pos",
    "manual_cannon_fire_max_angle",
    "manual_cannon_fire_decrease_cool_time",
)
_FLOAT_FIELDS = frozenset(
    name for name, code in zip(_FIXED_FIELDS[1:], _SETTINGS_FORMAT, strict=True) if code == "f"
)
_WIDE_FIXED = struct.Struct(f"<I{_SETTINGS_FORMAT}")
_NARROW_FIXED = struct.Struct(f"<H{_SETTINGS_FORMAT}")
_TAIL = struct.Struct("<ff")
_TAIL_FIELDS = ("ship_food_tent_recovery", "ship_cannon_tent_recovery")


@dataclass(frozen=True)
class RowLayout:
    """One documented Ship Row shape. `number` is its Layout N in the doc."""

    number: int
    # The fixed fields, from character_key on.
    fixed: struct.Struct
    has_tail: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 3144 dropped the two f32 after the condition, which
# clients 1340 to 1481 did not have yet either. Client 3561 widened character_key.
LAYOUTS = (
    RowLayout(3, _WIDE_FIXED, has_tail=False, clients=(ClientRange(3561),)),
    RowLayout(2, _NARROW_FIXED, has_tail=False, clients=(ClientRange(1340, 1481), ClientRange(3144, 3537))),
    RowLayout(1, _NARROW_FIXED, has_tail=True, clients=(ClientRange(1485, 3133),)),
)

# f32 values hold at most 7 significant digits; more only shows rounding noise.
_F32_DIGITS = 7


def _f32_value(value: float) -> float:
    """An f32 as the decimal it was written as: 0.6 instead of 0.6000000238418579."""
    return float(f"{value:.{_F32_DIGITS}g}")


def parse_employeecharactership_records(data: bytes) -> list[dict]:
    """Every row, in file order, read with the first layout (in client order)
    whose rows end at the last byte.

    Raises ValueError, naming where each layout broke, when none fits: a row
    runs past the file or the rows do not end where the file does.
    """
    if len(data) < _COUNT_SIZE:
        raise ValueError(f"{FILE_NAME} is too short to hold its row count")
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))


def _read_rows(data: bytes, layout: RowLayout) -> list[dict]:
    count = u32(data, 0)
    pos = _COUNT_SIZE
    records = []
    for _ in range(count):
        reader = RecordReader(data, pos, len(data), f"{FILE_NAME} row at 0x{pos:X}")
        records.append(_read_row(reader, layout))
        pos = reader.pos
    if pos != len(data):
        raise ValueError(f"{FILE_NAME} has {len(data) - pos:,} bytes after its {count:,} rows")
    return records


def _read_row(reader: RecordReader, layout: RowLayout) -> dict:
    fixed = {
        name: _f32_value(value) if name in _FLOAT_FIELDS else value
        for name, value in zip(_FIXED_FIELDS, reader.unpack(layout.fixed), strict=True)
    }
    condition = reader.text(wide=True)
    tail = [_f32_value(value) for value in reader.unpack(_TAIL)] if layout.has_tail else [None, None]
    return {
        **fixed,
        "manual_cannon_fire_decrease_cool_time_condition": condition,
        **dict(zip(_TAIL_FIELDS, tail)),
    }


def parse_employeecharactershipoffset_records(data: bytes) -> list[dict]:
    return [
        {"character_key": row.entry_id, "data_offset": row.offset, "data_size": row.size}
        for row in parse_bare_offset_rows(data)
    ]
