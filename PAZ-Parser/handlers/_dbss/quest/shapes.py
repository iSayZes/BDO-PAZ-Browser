"""Where Layouts 2 to 13 of `quest.dbss` put the fields the scanned walk reads.

Every scanned layout holds the same Record (docs/file-formats/dbss/quest_dbss.md
"Layout 13"); they differ in the Quest Head, the Record End and the Reward
Entry size. A `ScanShape` gives the parser the offsets those differences move.
"""

from __future__ import annotations

from dataclasses import dataclass

from _common.quest.reward_entry import (
    REWARD_ENTRY_182,
    REWARD_ENTRY_186,
    REWARD_ENTRY_LAYOUT_1,
    REWARD_ENTRY_LAYOUT_2,
    RewardEntryLayout,
)

_ECHO_SIZE = 4


@dataclass(frozen=True)
class ScanShape:
    """One scanned layout's Quest Head, Record End and Reward Entry sizes."""

    # Quest Head bytes before packed_quest_id: quest_category, then
    # unknown_old_texts_b_0e on Layouts 3 to 6.
    before_quest_id: int
    # unknown_q04 to unknown_q07 after packed_quest_id: 1, 3 or 4 of them.
    q_bytes: int
    # Layout 13 and 12 count unknown_list (u32 count, u16 values); older
    # layouts store one u16.
    counted_list: bool
    # Quest Head bytes from the end of unknown_list to base_reward_count.
    after_list: int
    # block_kind's offset from the echo's end when the Record End holds it
    # (Layouts 2 to 5); None when it is the Quest Head byte 8 bytes after
    # unknown_list.
    block_kind_in_end: int | None
    entry: RewardEntryLayout
    # Bytes between the icon path and the echo, the common size first.
    post_icon_sizes: tuple[int, ...]
    # Bytes from the end of the echo to the next record.
    trailer_size: int
    # quest_category counts in `CppEnums.QuestType` (clients up to 2492)
    # instead of `__eQuestType`.
    cpp_quest_types: bool = False

    @property
    def echo_to_next(self) -> int:
        """Bytes from the echo's start to the next record's start."""
        return _ECHO_SIZE + self.trailer_size


# unknown_list_00, unknown_list_04, block_kind
_HEAD_TAIL = 9
# Layout 13 adds unknown_list_09, reset_limit_time and unknown_list_0b.
_MOVED_FIELDS = 10
# unknown_list_00 alone, when the Record End holds unknown_list_04 and block_kind.
_LIST_00_ONLY = 4

LAYOUT_13_SHAPE = ScanShape(4, 4, True, _HEAD_TAIL + _MOVED_FIELDS, None, REWARD_ENTRY_LAYOUT_2, (8, 0), 11)
LAYOUT_12_SHAPE = ScanShape(4, 4, True, _HEAD_TAIL, None, REWARD_ENTRY_LAYOUT_2, (16, 8), 13)
LAYOUT_11_SHAPE = ScanShape(4, 4, False, _HEAD_TAIL, None, REWARD_ENTRY_LAYOUT_2, (16, 8), 13)
LAYOUT_10_SHAPE = ScanShape(4, 4, False, _HEAD_TAIL, None, REWARD_ENTRY_182, (16, 8), 13)
LAYOUT_9_SHAPE = ScanShape(4, 3, False, _HEAD_TAIL, None, REWARD_ENTRY_182, (16, 8), 13)
LAYOUT_8_SHAPE = ScanShape(4, 3, False, _HEAD_TAIL, None, REWARD_ENTRY_186, (16, 8), 13)
LAYOUT_7_SHAPE = ScanShape(4, 3, False, _HEAD_TAIL, None, REWARD_ENTRY_LAYOUT_1, (16, 8), 13)
LAYOUT_6_SHAPE = ScanShape(8, 3, False, _HEAD_TAIL, None, REWARD_ENTRY_LAYOUT_1, (16, 8), 13, True)
LAYOUT_5_SHAPE = ScanShape(8, 3, False, _LIST_00_ONLY, 12, REWARD_ENTRY_LAYOUT_1, (16, 8), 18, True)
LAYOUT_4_SHAPE = ScanShape(8, 3, False, _LIST_00_ONLY, 12, REWARD_ENTRY_LAYOUT_1, (16, 8), 17, True)
LAYOUT_3_SHAPE = ScanShape(8, 3, False, _LIST_00_ONLY, 16, REWARD_ENTRY_LAYOUT_1, (24, 16), 22, True)
LAYOUT_2_SHAPE = ScanShape(4, 1, False, _LIST_00_ONLY, 20, REWARD_ENTRY_LAYOUT_1, (24, 16), 28, True)
