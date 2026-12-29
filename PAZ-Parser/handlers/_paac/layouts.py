"""The 39 action chart layouts of docs/file-formats/other/actionchart_paac.md, newest first.

The differences are data here, so one walk reads them all. Each layout is the
next newer one with its changes, so an older layout is one more `replace()`.
One client's folder holds charts of several layouts: a chart that was not built
again keeps the layout of the client it came with, and no field names it. The
parser takes the first layout that reads the file to its end.
"""

from __future__ import annotations

import struct
from collections.abc import Mapping
from dataclasses import dataclass, replace
from enum import Enum

from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange
from . import element_parameters as parameters
from . import event_types as types
from .element_parameters import ParameterTable


class ItemList(Enum):
    """One list after an element's records: its field, the field of an item's value and the item's `struct` format.

    An item is a u8 value with the first and last clip frame it holds for.
    """

    CAMERA_ROTATION = ("camera_rotation_items", "camera_rotation", "<Bff")
    GUARD = ("guard_items", "guard_type", "<Bqq")
    GUARD_FLOAT = ("guard_items", "guard_type", "<Bff")
    UNKNOWN_THIRD = ("unknown_third_items", "unknown_00", "<Bff")

    def __init__(self, field: str, value_field: str, item_format: str) -> None:
        self.field = field
        self.value_field = value_field
        self.item = struct.Struct(item_format)


@dataclass(frozen=True)
class ChartLayout:
    number: int
    # Animation, Skeleton and Mesh Group start with an extra string (`DEFAULT`).
    group_strings: bool
    animation_event_size: int
    # Slot Entry count, and the size of each of a Slot's two byte arrays.
    slot_count: int
    hit_part_size: int
    # u16, then three u8 (up to Layout 33) or two u8 (Layouts 34 to 39), then a u32.
    package_header_u8_count: int
    event_types: Mapping[int, str]
    # Between an Element's names and its records: a u32, then up to two strings.
    element_u32_34: bool
    element_string_count: int
    # A u32 after the Condition Set of each Element Record.
    record_set_u32: bool
    # The lists after an element's records. None before Layout 27.
    element_items: tuple[ItemList, ...]
    # The Element Parameters shapes of the layout's clients, and of the older charts
    # whose few events also fit it.
    parameters: tuple[ParameterTable, ...]
    # Element Link: 19 bytes (up to Layout 33) or 18 (Layouts 34 to 39).
    element_link_size: int
    # Action Row A ends with a u32.
    action_row_a_u32: bool = True
    # A Frame Event's base. The last byte counts its Condition Sets.
    event_base_size: int = 7
    # u32 counts before the item lists. Layout 27 has a u16.
    has_wide_item_counts: bool = True
    # Break on Element Parameters of a shape not listed. Only the live layout reads other sizes, as hex.
    is_parameter_shape_fixed: bool = False
    clients: tuple[ClientRange, ...] = ()


LAYOUT_39 = ChartLayout(
    number=39,
    group_strings=True,
    animation_event_size=36,
    slot_count=42,
    hit_part_size=33,
    package_header_u8_count=2,
    event_types=types.TYPES_LIVE,
    element_u32_34=False,
    element_string_count=1,
    record_set_u32=False,
    element_items=(ItemList.CAMERA_ROTATION, ItemList.GUARD, ItemList.UNKNOWN_THIRD),
    parameters=(parameters.PARAMETERS_LIVE, parameters.PARAMETERS_3258, parameters.PARAMETERS_2919),
    element_link_size=18,
    clients=(ClientRange(WIDE_KEY_CLIENT),),
)

# u16 character keys in the Order events.
LAYOUT_38 = replace(
    LAYOUT_39,
    number=38,
    is_parameter_shape_fixed=True,
    event_types=types.TYPES_3537,
    clients=(ClientRange(3454, LAST_NARROW_KEY_CLIENT),),
)

# The Attack Catch reader of client 1784.
LAYOUT_37 = replace(LAYOUT_38, number=37, event_types=types.TYPES_3444, clients=(ClientRange(3387, 3444),))

# The sound event readers of client 1784.
LAYOUT_36 = replace(LAYOUT_37, number=36, event_types=types.TYPES_3258, clients=(ClientRange(3169, 3381),))

# The Effect and Effect Ground readers of client 1784.
LAYOUT_35 = replace(LAYOUT_36, number=35, event_types=types.TYPES_3158, clients=(ClientRange(3133, 3158),))

# The StartCasting reader of client 1784.
LAYOUT_34 = replace(LAYOUT_35, number=34, event_types=types.TYPES_2919, clients=(ClientRange(2932, 3125),))

# Three u8 in the package header and a 19-byte Element Link.
LAYOUT_33 = replace(
    LAYOUT_34, number=33, package_header_u8_count=3, element_link_size=19, clients=(ClientRange(2834, 2923),)
)

# The Attack Bounds reader of client 1784.
LAYOUT_32 = replace(LAYOUT_33, number=32, event_types=types.TYPES_2825, clients=(ClientRange(2703, 2825),))

# The Model Animation reader of client 1784.
LAYOUT_31 = replace(LAYOUT_32, number=31, event_types=types.TYPES_2695, clients=(ClientRange(2629, 2695),))

# No group strings.
LAYOUT_30 = replace(LAYOUT_31, number=30, group_strings=False, clients=(ClientRange(2612, 2619),))

# f32 frames in the guard list.
LAYOUT_29 = replace(
    LAYOUT_30,
    number=29,
    element_items=(ItemList.CAMERA_ROTATION, ItemList.GUARD_FLOAT, ItemList.UNKNOWN_THIRD),
    parameters=(parameters.PARAMETERS_2919, parameters.PARAMETERS_2513),
    clients=(ClientRange(2513, 2606),),
)

# The guard type is a parameter byte.
LAYOUT_28 = replace(
    LAYOUT_29,
    number=28,
    element_items=(ItemList.CAMERA_ROTATION, ItemList.UNKNOWN_THIRD),
    parameters=(parameters.PARAMETERS_2510,),
    clients=(ClientRange(2507, 2510),),
)

# One item list, with a u16 count.
LAYOUT_27 = replace(
    LAYOUT_28,
    number=27,
    element_items=(ItemList.CAMERA_ROTATION,),
    has_wide_item_counts=False,
    clients=(ClientRange(2492, 2503),),
)

# No item list.
LAYOUT_26 = replace(
    LAYOUT_27,
    number=26,
    element_items=(),
    parameters=(parameters.PARAMETERS_2372,),
    clients=(ClientRange(2407, 2487),),
)

# A 0xB4 event without fields.
LAYOUT_25 = replace(LAYOUT_26, number=25, event_types=types.TYPES_2401, clients=(ClientRange(2378, 2401),))

# 32 slots.
LAYOUT_24 = replace(
    LAYOUT_25,
    number=24,
    slot_count=32,
    parameters=(parameters.PARAMETERS_2372, parameters.PARAMETERS_2335),
    clients=(ClientRange(2372, 2372),),
)

# The Set Battle FX reader of client 1784.
LAYOUT_23 = replace(
    LAYOUT_24,
    number=23,
    event_types=types.TYPES_1985,
    parameters=(parameters.PARAMETERS_2335,),
    clients=(ClientRange(1991, 2358),),
)

# Shorter Animation Events and Hit Parts.
LAYOUT_22 = replace(
    LAYOUT_23,
    number=22,
    animation_event_size=28,
    hit_part_size=25,
    clients=(ClientRange(1985, 1985),),
)

# Sound Kill as a data block.
LAYOUT_21 = replace(LAYOUT_22, number=21, event_types=types.TYPES_1937, clients=(ClientRange(1937, 1980),))

# Order events without character keys.
LAYOUT_20 = replace(LAYOUT_21, number=20, event_types=types.TYPES_1790, clients=(ClientRange(1933, 1933),))

# Two strings before the element records.
LAYOUT_19 = replace(
    LAYOUT_20,
    number=19,
    element_string_count=2,
    parameters=(parameters.PARAMETERS_2335, parameters.PARAMETERS_1818),
    clients=(ClientRange(1818, 1927),),
)

# A u32 before those strings and one in each Element Record, and the long parameters.
# The game code of client 1784 reads this layout, but knows no event type after 0xAB.
LAYOUT_18 = replace(
    LAYOUT_19,
    number=18,
    element_u32_34=True,
    record_set_u32=True,
    parameters=(parameters.PARAMETERS_1784,),
    clients=(ClientRange(1754, 1804),),
)

# A CallLuaEvent with one u32 less and no event types after 0xAB.
LAYOUT_17 = replace(LAYOUT_18, number=17, event_types=types.TYPES_1749, clients=(ClientRange(1674, 1749),))

# No u32 before the element strings.
LAYOUT_16 = replace(
    LAYOUT_17,
    number=16,
    element_u32_34=False,
    parameters=(parameters.PARAMETERS_1784, parameters.PARAMETERS_1565),
    clients=(ClientRange(1565, 1668),),
)

# One element string, and other type numbers from 0x99 on.
LAYOUT_15 = replace(
    LAYOUT_16,
    number=15,
    event_types=types.TYPES_1559,
    element_string_count=1,
    parameters=(parameters.PARAMETERS_1524, parameters.PARAMETERS_1474),
    clients=(ClientRange(1519, 1559),),
)

# No element string.
LAYOUT_14 = replace(
    LAYOUT_15,
    number=14,
    element_string_count=0,
    parameters=(parameters.PARAMETERS_1474,),
    clients=(ClientRange(1504, 1509),),
)

LAYOUT_13 = replace(LAYOUT_14, number=13, event_types=types.TYPES_1500, clients=(ClientRange(1474, 1500),))

LAYOUT_12 = replace(
    LAYOUT_13,
    number=12,
    parameters=(parameters.PARAMETERS_1466, parameters.PARAMETERS_1439),
    clients=(ClientRange(1439, 1466),),
)

LAYOUT_11 = replace(
    LAYOUT_12,
    number=11,
    event_types=types.TYPES_1433,
    parameters=(parameters.PARAMETERS_1421,),
    clients=(ClientRange(1433, 1433),),
)

LAYOUT_10 = replace(LAYOUT_11, number=10, event_types=types.TYPES_1430, clients=(ClientRange(1421, 1430),))

LAYOUT_9 = replace(
    LAYOUT_10,
    number=9,
    event_types=types.TYPES_1500,
    parameters=(parameters.PARAMETERS_1396, parameters.PARAMETERS_1366),
    clients=(ClientRange(1386, 1417),),
)

LAYOUT_8 = replace(
    LAYOUT_9,
    number=8,
    event_types=types.TYPES_1381,
    parameters=(parameters.PARAMETERS_1366, parameters.PARAMETERS_1203),
    clients=(ClientRange(1346, 1381),),
)

LAYOUT_7 = replace(
    LAYOUT_8,
    number=7,
    event_types=types.TYPES_1341,
    parameters=(parameters.PARAMETERS_1203,),
    clients=(ClientRange(1286, 1341),),
)

LAYOUT_6 = replace(
    LAYOUT_7,
    number=6,
    event_types=types.TYPES_1280,
    parameters=(parameters.PARAMETERS_1203, parameters.PARAMETERS_1164),
    clients=(ClientRange(1187, 1280),),
)

LAYOUT_5 = replace(
    LAYOUT_6,
    number=5,
    event_types=types.TYPES_1183,
    parameters=(parameters.PARAMETERS_1164, parameters.PARAMETERS_1137, parameters.PARAMETERS_979),
    clients=(ClientRange(1118, 1183),),
)

LAYOUT_4 = replace(
    LAYOUT_5,
    number=4,
    event_types=types.TYPES_1114,
    parameters=(parameters.PARAMETERS_979,),
    clients=(ClientRange(1096, 1114),),
)

# Action Row A without its u32.
LAYOUT_3 = replace(LAYOUT_4, number=3, action_row_a_u32=False, clients=(ClientRange(1081, 1088),))

LAYOUT_2 = replace(LAYOUT_3, number=2, event_base_size=6, clients=(ClientRange(1044, 1076),))

LAYOUT_1 = replace(LAYOUT_2, number=1, event_types=types.TYPES_1036, clients=(ClientRange(979, 1036),))

# Newest first.
LAYOUTS = (
    LAYOUT_39, LAYOUT_38, LAYOUT_37, LAYOUT_36, LAYOUT_35, LAYOUT_34, LAYOUT_33, LAYOUT_32, LAYOUT_31,
    LAYOUT_30, LAYOUT_29, LAYOUT_28, LAYOUT_27, LAYOUT_26, LAYOUT_25, LAYOUT_24, LAYOUT_23, LAYOUT_22,
    LAYOUT_21, LAYOUT_20, LAYOUT_19, LAYOUT_18, LAYOUT_17, LAYOUT_16, LAYOUT_15, LAYOUT_14, LAYOUT_13,
    LAYOUT_12, LAYOUT_11, LAYOUT_10, LAYOUT_9, LAYOUT_8, LAYOUT_7, LAYOUT_6, LAYOUT_5, LAYOUT_4,
    LAYOUT_3, LAYOUT_2, LAYOUT_1,
)
