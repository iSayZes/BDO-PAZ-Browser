"""`growthpasscategory.dbss`: the tabs of the Growth Pass window.

    u32 record_count | record_count x (u32 category_key | record body)

    record body: u32 category_key | name (UTF-16) | icon texture key (ASCII)
                 | u16 quest_chain_id | tail

Both strings carry a u64 length prefix (`RecordReader.text`). The tail is a
reward group (`_common/quest/reward_entry.py`) and u32 clear_counts[5] in
Layouts 1 to 4 (clients 1717 to 3412), one layout per reward entry size, and
20 zero bytes in Layout 5 (clients 1680 to 1698 and 3418 to 3537). Layout 6
(client 3561 on) has a u8 after the 20 zero bytes. Nothing in the
file names its layout, so it is read with the first layout, in client order,
whose bodies end at their offset row's size.
`growthpasscategoryoffset.dbss` (no magic, u32 keys) points at each body.
Full layouts in docs/file-formats/dbss/growthpasscategory_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import PabrOffsetRow, parse_bare_u32_offset_rows
from _common.quest.reward_entry import (
    REWARD_ENTRY_182,
    REWARD_ENTRY_186,
    REWARD_ENTRY_LAYOUT_1,
    REWARD_ENTRY_LAYOUT_2,
    RewardEntryLayout,
    RewardGroup,
    read_reward_group,
)
from _common.record_reader import RecordReader


FILE_NAME = "growthpasscategory.dbss"

_KEY_SIZE = 4
_U32 = struct.Struct("<I")
_U16 = struct.Struct("<H")
# One step of the category's reward row each.
_CLEAR_COUNTS = struct.Struct("<5I")
_U8 = struct.Struct("<B")
# Layouts 6 and 5 hold zero bytes: too few for a reward group and the clear counts.
_EMPTY_TAIL_SIZE = 20


@dataclass(frozen=True)
class BodyLayout:
    """One documented Record Body shape. `number` is its Layout N in the doc."""

    number: int
    # Entry size of the reward group after quest_chain_id; None for the 20 zero bytes.
    reward_entry: RewardEntryLayout | None
    # Layout 6 only: the u8 after the 20 zero bytes.
    has_unknown_layout_6_16: bool = False
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    BodyLayout(6, reward_entry=None, has_unknown_layout_6_16=True, clients=(ClientRange(3561),)),
    BodyLayout(5, reward_entry=None, clients=(ClientRange(1680, 1698), ClientRange(3418, 3537))),
    BodyLayout(4, REWARD_ENTRY_LAYOUT_2, clients=(ClientRange(2923, 3412),)),
    BodyLayout(3, REWARD_ENTRY_182, clients=(ClientRange(2583, 2919),)),
    BodyLayout(2, REWARD_ENTRY_186, clients=(ClientRange(2553, 2575),)),
    BodyLayout(1, REWARD_ENTRY_LAYOUT_1, clients=(ClientRange(1717, 2545),)),
)


@dataclass(frozen=True)
class GrowthPassCategory:
    category_key: int
    name_kr: str
    icon_texture: str
    quest_chain_id: int
    # None in Layouts 6 and 5.
    rewards: RewardGroup | None
    clear_counts: tuple[int, ...] | None
    # 0x16 bytes past icon_texture. None before Layout 6.
    unknown_layout_6_icon_texture_16: int | None


def parse_growthpasscategory_records(data: bytes, offset_data: bytes) -> list[GrowthPassCategory]:
    """Every category in offset table order, read with the first layout (in
    client order) whose bodies all end at their offset row's size.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    rows = parse_bare_u32_offset_rows(offset_data)
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: [_read_category(data, row, layout) for row in rows],
    )


def _read_category(data: bytes, row: PabrOffsetRow, layout: BodyLayout) -> GrowthPassCategory:
    start, end = row.offset, row.offset + row.size
    if start < _KEY_SIZE or end > len(data):
        raise ValueError(f"category {row.entry_id} runs past the file")

    if u32(data, start - _KEY_SIZE) != row.entry_id:
        raise ValueError(f"category {row.entry_id}: key copy before 0x{start:X} does not match")

    reader = RecordReader(data, start, end, f"category {row.entry_id}")
    (key,) = reader.unpack(_U32)
    if key != row.entry_id:
        raise ValueError(f"category {row.entry_id}: record key {key} does not match")
    name_kr = reader.text(wide=True)
    icon_texture = reader.text(wide=False)
    (quest_chain_id,) = reader.unpack(_U16)
    rewards: RewardGroup | None = None
    clear_counts: tuple[int, ...] | None = None
    if layout.reward_entry is None:
        reader.skip(_EMPTY_TAIL_SIZE)
    else:
        rewards = read_reward_group(reader, layout.reward_entry)
        clear_counts = reader.unpack(_CLEAR_COUNTS)
    unknown_16 = reader.unpack(_U8)[0] if layout.has_unknown_layout_6_16 else None
    if not reader.at_end():
        raise ValueError(f"category {row.entry_id}: {reader.remaining()} bytes left after the record")

    return GrowthPassCategory(row.entry_id, name_kr, icon_texture, quest_chain_id, rewards, clear_counts, unknown_16)
