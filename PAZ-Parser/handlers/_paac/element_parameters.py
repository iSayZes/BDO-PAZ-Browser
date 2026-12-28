"""The shapes of the Element Parameters, per client range.

Offsets are the doc's Element Parameters (docs/file-formats/other/actionchart_paac.md).
A block carries its size, so a layout lists every shape its clients have.
"""

from __future__ import annotations

from dataclasses import dataclass

_PERCENT_FIELDS = frozenset({"animation_speed", "stamina_speed", "damage_rate", "varied_animation_speed"})
# The speeds of mounts and ships, at one place in every shape of clients 1439 to 1804.
_EARLY_VEHICLE_FIELDS = (
    ("max_varied_speed", "i", 0xB8),
    ("max_move_speed", "i", 0xC0),
    ("varied_animation_speed", "f", 0xC4),
    ("base_varied_speed", "i", 0xC8),
    ("varied_speed_rate", "f", 0xCC),
    ("cur_servant_gear", "B", 0xD8),
)


@dataclass(frozen=True)
class ParameterTable:
    """One shape of the Element Parameters: its size and its named fields as (field, struct format, offset).

    `constant` is a byte (offset, value) every block of the shape holds. It
    tells apart two shapes of one size. The `percent_fields` are whole
    percentages in the file (120 is a speed of 1.2).
    """

    size: int
    fields: tuple[tuple[str, str, int], ...]
    constant: tuple[int, int] | None = None
    percent_fields: frozenset[str] = frozenset()

    def fits(self, parameters: bytes) -> bool:
        if len(parameters) != self.size:
            return False
        return self.constant is None or parameters[self.constant[0]] == self.constant[1]


def _early_table(
    size: int, start_frame: int, skill_no: int, action_type: int, speed_buff: int, navigation: int,
    constant: tuple[int, int] | None = None, *, has_sub_resource: bool = True, has_vehicle_speeds: bool = True,
) -> ParameterTable:
    """A shape of clients 979 to 1804. Bytes were added between its field groups, never inside one."""
    sub_resource = (("sub_resource_type", "B", navigation - 0x03),) if has_sub_resource else ()
    return ParameterTable(
        size,
        (
            ("start_frame", "f", start_frame),
            ("end_frame", "f", start_frame + 0x04),
            ("animation_speed", "f", start_frame + 0x08),
            ("rotation", "f", start_frame + 0x14),
            ("rotation_vertical", "f", start_frame + 0x18),
            ("damage_rate", "f", start_frame + 0x7C),
            ("stamina_speed", "f", start_frame + 0x8C),
            ("vary_max_sp_by_vehicle", "i", start_frame + 0x90),
            *(_EARLY_VEHICLE_FIELDS if has_vehicle_speeds else ()),
            ("skill_no", "i", skill_no),
            ("social_action_key", "H", skill_no + 0x04),
            ("apply_sp", "i", skill_no + 0x0C),
            ("attack_absorb_amount", "H", skill_no + 0x12),
            ("attack_absorb_second_amount", "H", skill_no + 0x14),
            ("need_combine_wave_point", "i", action_type - 0x0A),
            ("action_type", "B", action_type),
            ("move_direction", "B", action_type + 1),
            ("sp_use_type", "B", action_type + 2),
            ("guard_type", "B", speed_buff - 1),
            ("apply_speed_buff_type", "B", speed_buff),
            *sub_resource,
            ("navigation_type", "B", navigation),
            ("interaction_type", "B", navigation + 0x01),
            ("vehicle_skill_key", "B", navigation + 0x04),
            ("battle_aimed_action_type", "B", navigation + 0x06),
            ("item_access_level", "B", navigation + 0x0C),
            ("add_pv", "B", navigation + 0x0E),
        ),
        constant,
    )


# By size, oldest first. The number in a name is the first client with the shape.
PARAMETERS_979 = _early_table(0x10B, 0x04, 0xAC, 0xD4, 0xDC, 0xF0, has_sub_resource=False, has_vehicle_speeds=False)
PARAMETERS_1137 = _early_table(0x10F, 0x08, 0xB0, 0xD8, 0xE0, 0xF4, has_vehicle_speeds=False)
PARAMETERS_1164 = _early_table(0x113, 0x08, 0xB0, 0xDA, 0xE2, 0xF8, has_vehicle_speeds=False)
PARAMETERS_1203 = _early_table(0x117, 0x08, 0xB0, 0xDC, 0xE4, 0xFC, has_vehicle_speeds=False)
PARAMETERS_1366 = _early_table(0x11B, 0x08, 0xB4, 0xE0, 0xE8, 0x100, has_vehicle_speeds=False)
PARAMETERS_1396 = _early_table(0x11F, 0x08, 0xB8, 0xE4, 0xEC, 0x104, has_vehicle_speeds=False)
PARAMETERS_1421 = _early_table(0x12F, 0x08, 0xC8, 0xF4, 0xFC, 0x114, has_vehicle_speeds=False)
PARAMETERS_1439 = _early_table(0x141, 0x08, 0xDA, 0x106, 0x10E, 0x126)
# Two shapes of 323 bytes: client 1474 moved the bytes from 0x10A on by one.
PARAMETERS_1466 = _early_table(0x143, 0x08, 0xDA, 0x106, 0x10E, 0x126, constant=(0x128, 2))
PARAMETERS_1474 = _early_table(0x143, 0x08, 0xDA, 0x106, 0x10F, 0x127, constant=(0x129, 2))
PARAMETERS_1524 = _early_table(0x14A, 0x08, 0xE0, 0x10C, 0x115, 0x12D)
PARAMETERS_1565 = _early_table(0x149, 0x08, 0xE0, 0x10C, 0x115, 0x12D)
PARAMETERS_1784 = _early_table(0x151, 0x08, 0xE8, 0x114, 0x11D, 0x135)


def _later_table(
    size: int, start_frame: int, action_type: int, speed_buff: int, navigation: int, *,
    has_guard_type: bool = True, has_wide_social_key: bool = False,
) -> ParameterTable:
    """A shape of clients 1818 and later: i16 frames, and speeds as a u16 or u8 percentage.

    `rotation`, `skill_no` and `apply_sp` never moved. From Layout 29 on the
    guard type is an item list of the Element. Client 2834 moved the
    `social_action_key` and made it a u16.
    """
    guard: tuple[tuple[str, str, int], ...] = (("guard_type", "B", speed_buff - 1),) if has_guard_type else ()
    social_kind, social_offset = ("H", action_type - 0x13) if has_wide_social_key else ("B", navigation + 0x1D)
    return ParameterTable(
        size,
        (
            ("rotation", "f", 0x08),
            ("rotation_vertical", "f", 0x0C),
            ("varied_speed_rate", "f", 0x54),
            ("skill_no", "H", 0x5C),
            ("apply_sp", "i", 0x62),
            ("attack_absorb_amount", "H", 0x66),
            ("attack_absorb_second_amount", "H", 0x68),
            ("need_combine_wave_point", "i", start_frame - 0x06),
            ("start_frame", "h", start_frame),
            ("end_frame", "h", start_frame + 0x02),
            ("vary_max_sp_by_vehicle", "i", start_frame + 0x0C),
            ("max_varied_speed", "H", start_frame + 0x12),
            ("max_move_speed", "H", start_frame + 0x16),
            ("base_varied_speed", "H", start_frame + 0x18),
            ("social_action_key", social_kind, social_offset),
            ("animation_speed", "H", action_type - 0x11),
            ("damage_rate", "B", action_type - 0x04),
            ("stamina_speed", "B", action_type - 0x02),
            ("varied_animation_speed", "B", action_type - 0x01),
            ("action_type", "B", action_type),
            ("move_direction", "B", action_type + 1),
            ("sp_use_type", "B", action_type + 2),
            *guard,
            ("apply_speed_buff_type", "B", speed_buff),
            ("sub_resource_type", "B", navigation - 0x03),
            ("navigation_type", "B", navigation),
            ("interaction_type", "B", navigation + 0x01),
            ("vehicle_skill_key", "B", navigation + 0x04),
            ("battle_aimed_action_type", "B", navigation + 0x06),
            ("item_access_level", "B", navigation + 0x0C),
            ("add_pv", "B", navigation + 0x0E),
            ("cur_servant_gear", "B", navigation + 0x12),
        ),
        percent_fields=_PERCENT_FIELDS,
    )


PARAMETERS_1818 = _later_table(238, 0x78, 0xA7, 0xB0, 0xC8)
PARAMETERS_2335 = _later_table(242, 0x7A, 0xA9, 0xB2, 0xCC)
PARAMETERS_2372 = _later_table(246, 0x7C, 0xAB, 0xB4, 0xD0)
PARAMETERS_2510 = _later_table(245, 0x7C, 0xAB, 0xB3, 0xCF)
PARAMETERS_2513 = _later_table(244, 0x7C, 0xAB, 0xB2, 0xCE, has_guard_type=False)
# These grew after every named field, at 0xEE and 0xEF.
PARAMETERS_2919 = _later_table(245, 0x7C, 0xAD, 0xB4, 0xD0, has_guard_type=False, has_wide_social_key=True)
PARAMETERS_3258 = _later_table(246, 0x7C, 0xAD, 0xB4, 0xD0, has_guard_type=False, has_wide_social_key=True)
PARAMETERS_LIVE = _later_table(247, 0x7C, 0xAD, 0xB4, 0xD0, has_guard_type=False, has_wide_social_key=True)
