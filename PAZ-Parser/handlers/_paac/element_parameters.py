"""The shapes of the Element Parameters, per client range.

Offsets are the doc's Element Parameters (docs/file-formats/other/actionchart_paac.md).
A block carries its size, so a layout lists every shape its clients have.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ParameterTable:
    """One shape of the Element Parameters: its size and its named fields as (field, struct format, offset).

    `constant` is a byte (offset, value) every block of the shape holds. It
    tells apart two shapes of one size.
    """

    size: int
    fields: tuple[tuple[str, str, int], ...]
    constant: tuple[int, int] | None = None

    def fits(self, parameters: bytes) -> bool:
        if len(parameters) != self.size:
            return False
        return self.constant is None or parameters[self.constant[0]] == self.constant[1]


def _early_table(
    size: int, start_frame: int, skill_no: int, action_type: int, speed_buff: int, navigation: int,
    constant: tuple[int, int] | None = None,
) -> ParameterTable:
    """A shape of clients 979 to 1804. Bytes were added between its field groups, never inside one."""
    return ParameterTable(
        size,
        (
            ("start_frame", "f", start_frame),
            ("end_frame", "f", start_frame + 0x04),
            ("animation_speed", "f", start_frame + 0x08),
            ("rotation", "f", start_frame + 0x14),
            ("skill_no", "i", skill_no),
            ("apply_sp", "i", skill_no + 0x0C),
            ("action_type", "B", action_type),
            ("move_direction", "B", action_type + 1),
            ("sp_use_type", "B", action_type + 2),
            ("apply_speed_buff_type", "B", speed_buff),
            ("navigation_type", "B", navigation),
            ("item_access_level", "B", navigation + 0x0C),
        ),
        constant,
    )


# By size, oldest first. The number in a name is the first client with the shape.
PARAMETERS_979 = _early_table(0x10B, 0x04, 0xAC, 0xD4, 0xDC, 0xF0)
PARAMETERS_1137 = _early_table(0x10F, 0x08, 0xB0, 0xD8, 0xE0, 0xF4)
PARAMETERS_1164 = _early_table(0x113, 0x08, 0xB0, 0xDA, 0xE2, 0xF8)
PARAMETERS_1203 = _early_table(0x117, 0x08, 0xB0, 0xDC, 0xE4, 0xFC)
PARAMETERS_1366 = _early_table(0x11B, 0x08, 0xB4, 0xE0, 0xE8, 0x100)
PARAMETERS_1396 = _early_table(0x11F, 0x08, 0xB8, 0xE4, 0xEC, 0x104)
PARAMETERS_1421 = _early_table(0x12F, 0x08, 0xC8, 0xF4, 0xFC, 0x114)
PARAMETERS_1439 = _early_table(0x141, 0x08, 0xDA, 0x106, 0x10E, 0x126)
# Two shapes of 323 bytes: client 1474 moved the bytes from 0x10A on by one.
PARAMETERS_1466 = _early_table(0x143, 0x08, 0xDA, 0x106, 0x10E, 0x126, constant=(0x128, 2))
PARAMETERS_1474 = _early_table(0x143, 0x08, 0xDA, 0x106, 0x10F, 0x127, constant=(0x129, 2))
PARAMETERS_1524 = _early_table(0x14A, 0x08, 0xE0, 0x10C, 0x115, 0x12D)
PARAMETERS_1565 = _early_table(0x149, 0x08, 0xE0, 0x10C, 0x115, 0x12D)
PARAMETERS_1784 = _early_table(0x151, 0x08, 0xE8, 0x114, 0x11D, 0x135)

PARAMETERS_1818 = ParameterTable(
    238,
    (
        ("rotation", "f", 0x08),
        ("skill_no", "H", 0x5C),
        ("apply_sp", "i", 0x62),
        ("action_type", "B", 0xA7),
        ("move_direction", "B", 0xA8),
        ("sp_use_type", "B", 0xA9),
        ("apply_speed_buff_type", "B", 0xB0),
        ("navigation_type", "B", 0xC8),
        ("item_access_level", "B", 0xD4),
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

# Layouts 24 (245 bytes), 25 (246), 26 and 27 (247) grew after every named field, at 0xEE and 0xEF.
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
