"""`siegeupgradedata.bss`: the siege upgrade steps, then the siege medals and rewards, up to client 2553.

    PABR | u32 count | count x Upgrade | Grid Block | Tier Block
         | string table | u32 table_start | u32 0
    Upgrade (62 bytes): u8 siege_upgrade_target | u8 siege_upgrade_type
         | u32[3] upgrade_rates | i64[3] require_resources | i64[3] require_times

That is Layout 7 (clients 2122 to 2553). The two blocks are those of
`siegerewarddata.bss`, which ships them on their own from client 2560 on, and
its parser reads them. Older layouts end earlier: Layout 6 after the Grid
Block, Layouts 5 to 2 inside the Grid Block's Major Rewards, and Layout 1
after the upgrades. Full layouts in
docs/file-formats/bss/siegeupgradedata_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _bss.siegerewarddata.parser import (
    MajorParts,
    grid_block_slots,
    read_grid_block,
    read_tier_block,
    tier_block_slots,
)
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import check_rows_end, checked_string_table_start
from _common.record_reader import RecordReader


FILE_NAME = "siegeupgradedata.bss"
# The steps of one upgrade, each with its own rate, resources and time.
UPGRADE_STEPS = 3

_UPGRADES_START = 0x04
_COUNT = struct.Struct("<I")
_UPGRADE = struct.Struct(f"<BB{UPGRADE_STEPS}I{UPGRADE_STEPS}q{UPGRADE_STEPS}q")


@dataclass(frozen=True)
class UpgradeLayout:
    """What follows the upgrades. `number` is its Layout N in the doc."""

    number: int
    # How far the Grid Block goes, None without a Grid Block.
    major_parts: MajorParts | None
    has_tier_block: bool = False
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    UpgradeLayout(7, MajorParts.ALL, has_tier_block=True, clients=(ClientRange(2122, 2553),)),
    UpgradeLayout(6, MajorParts.ALL, clients=(ClientRange(1743, 2107),)),
    UpgradeLayout(5, MajorParts.RELEASE_MEDALS, clients=(ClientRange(1690, 1737),)),
    UpgradeLayout(4, MajorParts.ITEMS, clients=(ClientRange(1659, 1685),)),
    UpgradeLayout(3, MajorParts.COUNTS, clients=(ClientRange(1594, 1649),)),
    UpgradeLayout(2, MajorParts.NONE, clients=(ClientRange(885, 1590),)),
    UpgradeLayout(1, None, clients=(ClientRange(872, 879),)),
)


def _read_upgrade(reader: RecordReader) -> dict:
    target, upgrade_type, *values = reader.unpack(_UPGRADE)
    return {
        "siege_upgrade_target": target,
        "siege_upgrade_type": upgrade_type,
        "upgrade_rates": values[:UPGRADE_STEPS],
        "require_resources": values[UPGRADE_STEPS : 2 * UPGRADE_STEPS],
        "require_times": values[2 * UPGRADE_STEPS :],
    }


def _parse_layout(data: bytes, end: int, layout: UpgradeLayout) -> dict:
    reader = RecordReader(data, _UPGRADES_START, end, FILE_NAME)
    (count,) = reader.unpack(_COUNT)
    if count * _UPGRADE.size > reader.remaining():
        raise ValueError(f"upgrade count {count:,} runs past the string table")
    parsed = {
        "upgrades": [_read_upgrade(reader) for _ in range(count)],
        "grid_block": None if layout.major_parts is None else read_grid_block(reader, layout.major_parts),
        "tier_block": read_tier_block(reader) if layout.has_tier_block else None,
    }
    check_rows_end(data, reader.pos, f"{FILE_NAME} blocks")
    return parsed


def parse_siege_upgrade_data(data: bytes) -> dict:
    """`upgrades`, `grid_block` and `tier_block`, a block the layout lacks as None.

    Read with the first layout (in client order) that ends where the string
    table starts. Raises ValueError on a bad magic or trailer, and, naming
    where each layout broke, when none fits.
    """
    end = checked_string_table_start(data, FILE_NAME)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_layout(data, end, layout))


def upgrade_step_records(upgrades: list[dict]) -> list[dict]:
    """One record per upgrade and step (1-based)."""
    return [
        {
            "siege_upgrade_target": upgrade["siege_upgrade_target"],
            "siege_upgrade_type": upgrade["siege_upgrade_type"],
            "step": step,
            "upgrade_rate": rate,
            "require_resources": resources,
            "require_time": time,
        }
        for upgrade in upgrades
        for step, (rate, resources, time) in enumerate(
            zip(upgrade["upgrade_rates"], upgrade["require_resources"], upgrade["require_times"], strict=True), start=1
        )
    ]


def reward_slot_records(parsed: dict) -> list[dict]:
    """The reward slots of both blocks, in file order (`siegerewarddata/parser.py`)."""
    grid_block, tier_block = parsed["grid_block"], parsed["tier_block"]
    return [
        *(grid_block_slots(grid_block) if grid_block is not None else []),
        *(tier_block_slots(tier_block) if tier_block is not None else []),
    ]
