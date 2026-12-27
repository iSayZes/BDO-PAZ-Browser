"""Named fields of the action data, the Element Link and the element parameters.

Offsets are the doc's Action Data, Element Link and Element Parameters
(docs/file-formats/other/actionchart_paac.md). The Action Data is the same in
every layout and the Element Link differs only in its size (19 bytes up to
Layout 24, 18 in Layouts 25 to 27). `element_parameters.py` has the size and the
named fields of the parameters per layout.
"""

from __future__ import annotations

import struct
from collections.abc import Sequence

from .element_parameters import ParameterTable

ACTION_DATA_SIZE = 16

# move_speed, move_speed_dup, frame_count, unknown_0c
_ACTION_DATA = struct.Struct("<fffI")
# element_index, unknown_04, weapon_type, element_group_key; the bytes after them are unknown.
_ELEMENT_LINK = struct.Struct("<IIII")
# Parameters whose 0 means "none".
_ZERO_IS_NONE = frozenset({"skill_no", "apply_sp"})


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


def element_parameter_fields(parameters: bytes, tables: Sequence[ParameterTable]) -> dict:
    """The named Element Parameters of the table that fits the block; empty when none of `tables` does.

    A `skill_no` or `apply_sp` of 0 (no skill, no stamina cost) is None, so
    those cells sort last.
    """
    table = next((table for table in tables if table.fits(parameters)), None)
    if table is None:
        return {}
    fields = {name: struct.unpack_from(f"<{kind}", parameters, offset)[0] for name, kind, offset in table.fields}
    return {name: None if name in _ZERO_IS_NONE and not value else value for name, value in fields.items()}
