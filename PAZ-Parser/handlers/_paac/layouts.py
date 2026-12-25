"""The six action chart layouts of docs/file-formats/other/actionchart_paac.md.

Layout 6 is client 3561 and later, Layout 5 clients 3483 to 3537 (checked on
both), Layout 4 client 3258, Layout 3 client 2919, Layout 2 client 2335 and
Layout 1 client 1784. The differences are data here, so one walk reads all six.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, replace

from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange
from .element_fields import (
    PARAMETERS_1784,
    PARAMETERS_2335,
    PARAMETERS_2919,
    PARAMETERS_3258,
    PARAMETERS_LIVE,
    ParameterTable,
)
from .events import TYPES_1784, TYPES_2335, TYPES_2919, TYPES_3258, TYPES_3537, TYPES_LIVE

# The three item lists of a Layout 3 to 6 Element: float, integer and float items.
_ITEM_SIZES = (9, 17, 9)


@dataclass(frozen=True)
class ChartLayout:
    number: int
    # Animation, Skeleton and Mesh Group start with an extra string (`DEFAULT`).
    group_strings: bool
    animation_event_size: int
    # Slot Entry count, and the size of each of a Slot's two byte arrays.
    slot_count: int
    hit_part_size: int
    # u16, then three u8 (Layouts 1 to 3) or two u8 (Layouts 4 to 6), then a u32.
    package_header_u8_count: int
    event_types: Mapping[int, str]
    # Layout 1 elements (the 1784 loader's) have two strings before their records
    # and a u32 in each record.
    element_strings_38: bool
    record_set_u32: bool
    # Item sizes of the u32-counted lists after an element's records; none before Layout 3.
    element_item_sizes: tuple[int, ...]
    parameters: ParameterTable
    # Element Link: 19 bytes (Layouts 1 to 3) or 18 (Layouts 4 to 6).
    element_link_size: int
    clients: tuple[ClientRange, ...] = ()


LAYOUT_6 = ChartLayout(
    number=6,
    group_strings=True,
    animation_event_size=36,
    slot_count=42,
    hit_part_size=33,
    package_header_u8_count=2,
    event_types=TYPES_LIVE,
    element_strings_38=False,
    record_set_u32=False,
    element_item_sizes=_ITEM_SIZES,
    parameters=PARAMETERS_LIVE,
    element_link_size=18,
    clients=(ClientRange(WIDE_KEY_CLIENT),),
)

# Layout 6 with u16 character keys in the Order events.
LAYOUT_5 = replace(
    LAYOUT_6, number=5, event_types=TYPES_3537, clients=(ClientRange(3483, LAST_NARROW_KEY_CLIENT),)
)

# Layout 5 with the Attack Catch and sound event readers of client 1784, and one
# parameter byte less.
LAYOUT_4 = replace(
    LAYOUT_5, number=4, event_types=TYPES_3258, parameters=PARAMETERS_3258, clients=(ClientRange(3258, 3258),)
)

# Layout 4 with three u8 in the package header, a 19-byte Element Link and the
# 1784 Effect, Effect Ground and StartCasting readers.
LAYOUT_3 = replace(
    LAYOUT_4,
    number=3,
    package_header_u8_count=3,
    event_types=TYPES_2919,
    parameters=PARAMETERS_2919,
    element_link_size=19,
    clients=(ClientRange(2919, 2919),),
)

LAYOUT_1 = ChartLayout(
    number=1,
    group_strings=False,
    animation_event_size=28,
    slot_count=32,
    hit_part_size=25,
    package_header_u8_count=3,
    event_types=TYPES_1784,
    element_strings_38=True,
    record_set_u32=True,
    element_item_sizes=(),
    parameters=PARAMETERS_1784,
    element_link_size=19,
    clients=(ClientRange(1784, 1784),),
)

# Layout 1 with Layout 5's Animation Event and Hit Part sizes, Layout 5's Element
# Records and no element strings at 0x38, and a few Layout 5 event readers.
LAYOUT_2 = replace(
    LAYOUT_1,
    number=2,
    animation_event_size=36,
    hit_part_size=33,
    event_types=TYPES_2335,
    element_strings_38=False,
    record_set_u32=False,
    parameters=PARAMETERS_2335,
    clients=(ClientRange(2335, 2335),),
)

# Newest first.
LAYOUTS = (LAYOUT_6, LAYOUT_5, LAYOUT_4, LAYOUT_3, LAYOUT_2, LAYOUT_1)
