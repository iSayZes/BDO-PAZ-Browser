"""Named fields of the action data, the Element Link and the element parameters.

Offsets are the doc's Action Data, Element Link and Element Parameters
(docs/file-formats/other/actionchart_paac.md). The Action Data is the same in
every layout and the Element Link differs only in its size (19 bytes in Layouts
1 to 3, 18 in Layouts 4 to 6). The parameters are 337 bytes in Layout 1, 242
in Layout 2, 245 in Layout 3, 246 in Layout 4 and 247 in Layouts 5 and 6.
Layouts 3 to 6 share their named fields.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

ACTION_DATA_SIZE = 16

# move_speed, move_speed_dup, frame_count, unknown_0c
_ACTION_DATA = struct.Struct("<fffI")
# element_index, unknown_04, weapon_type, element_group_key; the bytes after them are unknown.
_ELEMENT_LINK = struct.Struct("<IIII")
# Parameters whose 0 means "none".
_ZERO_IS_NONE = frozenset({"skill_no", "apply_sp"})


@dataclass(frozen=True)
class ParameterTable:
    """The size of a layout's Element Parameters and its named fields: (field, struct format, offset)."""

    size: int
    fields: tuple[tuple[str, str, int], ...]


PARAMETERS_1784 = ParameterTable(
    337,
    (
        ("start_frame", "f", 0x08),
        ("end_frame", "f", 0x0C),
        ("animation_speed", "f", 0x10),
        ("rotation", "f", 0x1C),
        ("skill_no", "i", 0xE8),
        ("apply_sp", "i", 0xF4),
        ("action_type", "B", 0x114),
        ("move_direction", "B", 0x115),
        ("sp_use_type", "B", 0x116),
        ("apply_speed_buff_type", "B", 0x11D),
        ("navigation_type", "B", 0x135),
        ("item_access_level", "B", 0x141),
    ),
)

PARAMETERS_2335 = ParameterTable(
    242,
    (
        ("rotation", "f", 0x08),
        ("skill_no", "H", 0x5C),
        ("apply_sp", "i", 0x62),
        ("action_type", "B", 0xA9),
        ("move_direction", "B", 0xAA),
        ("sp_use_type", "B", 0xAB),
        ("apply_speed_buff_type", "B", 0xB2),
        ("navigation_type", "B", 0xCC),
        ("item_access_level", "B", 0xD8),
    ),
)

# Layouts 3 (245 bytes), 4 (246), 5 and 6 (247) grew after every named field, at 0xEE and 0xEF.
_LATER_FIELDS: tuple[tuple[str, str, int], ...] = (
    ("rotation", "f", 0x08),
    ("skill_no", "H", 0x5C),
    ("apply_sp", "i", 0x62),
    ("action_type", "B", 0xAD),
    ("move_direction", "B", 0xAE),
    ("sp_use_type", "B", 0xAF),
    ("apply_speed_buff_type", "B", 0xB4),
    ("navigation_type", "B", 0xD0),
    ("item_access_level", "B", 0xDC),
)
PARAMETERS_2919 = ParameterTable(245, _LATER_FIELDS)
PARAMETERS_3258 = ParameterTable(246, _LATER_FIELDS)
PARAMETERS_LIVE = ParameterTable(247, _LATER_FIELDS)


def action_data_fields(first_data: bytes) -> dict:
    """The Action Data fields of an Action's `first_data`; empty for a block of another size."""
    if len(first_data) != ACTION_DATA_SIZE:
        return {}
    move_speed, _, frame_count, _ = _ACTION_DATA.unpack(first_data)
    return {"move_speed": move_speed, "frame_count": frame_count}


def element_link_fields(second_data: bytes, link_size: int) -> dict:
    """The Element Link fields of an Action's `second_data`; empty for a block of another size."""
    if len(second_data) != link_size:
        return {}
    element_index, _, weapon_type, element_group_key = _ELEMENT_LINK.unpack_from(second_data)
    return {"element_index": element_index, "weapon_type": weapon_type, "element_group_key": element_group_key}


def element_parameter_fields(parameters: bytes, table: ParameterTable) -> dict:
    """The named Element Parameters of `table`; empty for a block of another size.

    A `skill_no` or `apply_sp` of 0 (no skill, no stamina cost) is None, so
    those cells sort last.
    """
    if len(parameters) != table.size:
        return {}
    fields = {name: struct.unpack_from(f"<{kind}", parameters, offset)[0] for name, kind, offset in table.fields}
    return {name: None if name in _ZERO_IS_NONE and not value else value for name, value in fields.items()}
