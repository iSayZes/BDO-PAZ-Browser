"""The seven documented layouts read back from small built files: the live client does not ship the table."""

from __future__ import annotations

import struct

import pytest

from bdo_models import PazEntry
from tests.table_builders import pabr_file

from .handler import SiegeUpgradeDataBssHandler
from .parser import FILE_NAME, UPGRADE_STEPS, parse_siege_upgrade_data, reward_slot_records


_MEDAL, _HONOR = 15692, 44392
_UPGRADE = struct.pack("<IBB3I3q3q", 1, 2, 1, 200000, 100000, 50000, 100, 200, 300, 10, 20, 30)
_BLOCK_HEAD = struct.pack("<IH", _MEDAL, 1)
_TIER_GRID = struct.pack("<16H4I", *range(1, 17), *[_HONOR] * 4)
_TIER = struct.pack("<4H4I", 1, 2, 3, 4, 65306, 65307, 65308, _HONOR)
# The parts of the Major Rewards, in the order the layouts added them.
_MAJOR_PARTS = (
    struct.pack("<4HI", 1, 1, 1, 5, _HONOR),
    struct.pack("<4I", 45964, 45971, 45970, _MEDAL),
    b"".join(struct.pack("<HI", 1, item_id) for item_id in range(45965, 45970)),
    struct.pack("<IH", 59796, 1),
)
_GRID_BLOCK = _BLOCK_HEAD + _TIER_GRID
_MAJOR = b"".join(_MAJOR_PARTS)

_VALUES = {
    1: _UPGRADE,
    2: _UPGRADE + _GRID_BLOCK,
    3: _UPGRADE + _GRID_BLOCK + _MAJOR_PARTS[0],
    4: _UPGRADE + _GRID_BLOCK + b"".join(_MAJOR_PARTS[:2]),
    5: _UPGRADE + _GRID_BLOCK + b"".join(_MAJOR_PARTS[:3]),
    6: _UPGRADE + _GRID_BLOCK + _MAJOR,
    7: _UPGRADE + _GRID_BLOCK + _MAJOR + _BLOCK_HEAD + _TIER + _MAJOR,
}
# Four medals and the plus item for each of the four tiers of the Tier Grid.
_GRID_SLOTS = 20
_TIER_SLOTS = 5
_MAJOR_SLOTS = 11
_SLOTS = {
    1: 0,
    2: _GRID_SLOTS,
    # The plus item is the only item ID of Layout 3's Major Rewards.
    3: _GRID_SLOTS + 1,
    4: _GRID_SLOTS + 5,
    5: _GRID_SLOTS + 10,
    6: _GRID_SLOTS + _MAJOR_SLOTS,
    7: _GRID_SLOTS + _MAJOR_SLOTS + _TIER_SLOTS + _MAJOR_SLOTS,
}


@pytest.mark.parametrize("layout", _VALUES)
def test_each_layout_reads_the_upgrade_and_its_blocks(layout: int) -> None:
    parsed = parse_siege_upgrade_data(pabr_file(_VALUES[layout]))

    assert parsed["upgrades"] == [
        {
            "siege_upgrade_target": 2,
            "siege_upgrade_type": 1,
            "upgrade_rates": [200000, 100000, 50000],
            "require_resources": [100, 200, 300],
            "require_times": [10, 20, 30],
        }
    ]
    assert (parsed["grid_block"] is None, parsed["tier_block"] is None) == (layout == 1, layout < 7)
    assert len(reward_slot_records(parsed)) == _SLOTS[layout]


def test_a_tier_grid_holds_one_medal_count_per_tier() -> None:
    slots = reward_slot_records(parse_siege_upgrade_data(pabr_file(_VALUES[2])))

    win_medals = [(slot["tier"], slot["item_id"], slot["count"]) for slot in slots if slot["slot"] == "win_medal"]
    assert win_medals == [(1, _MEDAL, 1), (2, _MEDAL, 2), (3, _MEDAL, 3), (4, _MEDAL, 4)]


@pytest.mark.parametrize("layout", _VALUES)
def test_the_handler_shows_steps_then_slots(layout: int) -> None:
    handler = SiegeUpgradeDataBssHandler()
    handler.lang = "en"
    entry = PazEntry("PAD00001.PAZ", f"gamecommondata/binary/{FILE_NAME}", 0, 0, 0, 0, 0)

    records = handler.get_records(pabr_file(_VALUES[layout]), entry, {})

    assert [record["step"] for record in records[:UPGRADE_STEPS]] == [1, 2, 3]
    assert len({frozenset(record) for record in records if record["step"] is None}) <= 1
    html = handler.render_records_page(records, 0, len(records))
    assert "Cannon" in html and "Defense" in html
    assert html.count("<tr") == UPGRADE_STEPS + _SLOTS[layout] + 1


@pytest.mark.parametrize("layout", _VALUES)
def test_a_truncated_file_raises(layout: int) -> None:
    with pytest.raises(ValueError):
        parse_siege_upgrade_data(pabr_file(_VALUES[layout])[:-1])


def test_blocks_no_layout_ends_at_name_every_break() -> None:
    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 7: .*; Layout 1: "):
        parse_siege_upgrade_data(pabr_file(_VALUES[6] + b"\x00"))
