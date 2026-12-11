"""The 200-byte stat body of `experience.bss` level records.

`hardcorecharacterstatstaticstatus.bss` rows hold the same body after a u8
class type, and `servantexperience.dbss` records hold it with the mount
values that name `max_hp` and `max_mp`. The `unknown_*` names use offsets
from the start of the body, so every file names a field alike. The luck and
speed limits follow the `Pc_Table` and `Servant_Table` sheet columns. Layout in
docs/file-formats/bss/experience_bss.md, Stat Body.
"""

from __future__ import annotations

import struct

from _common.binary import whole_float


# max_hp, max_mp, unknown_20, max_critical_rate, max_drop_item_luck,
# max_fishing_luck, max_collection_luck, unknown_50, max_varied_speed[3],
# unknown_70, ap_bonus, dp_bonus. Every skipped byte is 0 on client 3464.
STAT_BODY = struct.Struct("<4xfI20xf20x4I8xf16x3Ifff76x")
STAT_BODY_SIZE = 200
assert STAT_BODY.size == STAT_BODY_SIZE

# The 270-byte body of Layout 1 (clients 1519 to 2891), unaligned: an i16 after
# max_mp moves every later field 2 bytes on, the zero run before
# max_varied_speed is 12 bytes longer and 132 bytes follow dp_bonus (unknown_d2
# and unknown_de among them). Same fields in the same order as `STAT_BODY`.
LAYOUT_1_STAT_BODY = struct.Struct("<4xfI22xf20x4I8xf28x3Ifff132x")
assert LAYOUT_1_STAT_BODY.size == 270

STAT_FIELDS = (
    "ap_bonus",
    "dp_bonus",
    "max_hp",
    "max_mp",
    "max_critical_rate",
    "max_drop_item_luck",
    "max_fishing_luck",
    "max_collection_luck",
    "max_varied_speed",
    "unknown_20",
    "unknown_50",
    "unknown_70",
)


def stat_fields(values: tuple) -> dict:
    """The record fields of one unpacked `STAT_BODY` or `LAYOUT_1_STAT_BODY`."""
    (
        max_hp, max_mp, unknown_20,
        max_critical_rate, max_drop_item_luck, max_fishing_luck, max_collection_luck,
        unknown_50, *max_varied_speed, unknown_70, ap_bonus, dp_bonus,
    ) = values
    return {
        "ap_bonus": whole_float(ap_bonus),
        "dp_bonus": whole_float(dp_bonus),
        "max_hp": whole_float(max_hp),
        "max_mp": max_mp,
        "max_critical_rate": max_critical_rate,
        "max_drop_item_luck": max_drop_item_luck,
        "max_fishing_luck": max_fishing_luck,
        "max_collection_luck": max_collection_luck,
        "max_varied_speed": max_varied_speed,
        "unknown_20": whole_float(unknown_20),
        "unknown_50": whole_float(unknown_50),
        "unknown_70": whole_float(unknown_70),
    }
