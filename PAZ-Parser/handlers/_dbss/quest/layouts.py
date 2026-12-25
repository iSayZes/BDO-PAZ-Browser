"""The record of `quest.dbss` in each of its layouts, in file order.

Full layouts in docs/file-formats/dbss/quest_dbss.md. Later clients moved
single fields between the Quest Head (around `packed_quest_id`) and the Record
End (after the icons), and added the dialog variants and the period.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import cached_property

from _common.client_versions import ClientRange
from _common.quest.reward_entry import (
    REWARD_ENTRY_180,
    REWARD_ENTRY_182,
    REWARD_ENTRY_186,
    REWARD_ENTRY_LAYOUT_1,
    REWARD_ENTRY_LAYOUT_2,
)
from .fields import DialogKeys, EntryList, Fixed, LinkGroups, QuestPart, Rewards, TextLists, Texts, ValueList


@dataclass(frozen=True)
class QuestLayout:
    """One documented Record and the clients that store it."""

    number: int
    parts: tuple[QuestPart, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    # quest_category counts in `CppEnums.QuestType` (clients up to 2492)
    # instead of `__eQuestType`.
    cpp_quest_types: bool = False

    @cached_property
    def names(self) -> frozenset[str]:
        return frozenset(name for part in self.parts for name in part.names)


_ITEMS = EntryList("unknown_items", Fixed("Iq", "item_key item_count"))
_POSITIONS = EntryList("positions", Fixed("4f", "x y z radius"))
_ICONS = Texts("icon_path growth_pass_icon_path", wide=False)
_DIALOGS = "complete_display_kr title_kr description_kr complete_dialog_kr accept_dialog_kr progress_dialog_kr"

# Layout 19: the NPC of each dialog key is a u32.
_LEAD_19 = (DialogKeys(), Fixed("I", "remove_quest"), Texts("condition_script action_script"))
# Layouts 18 to 4: the record up to the Quest Head.
_LEAD = (
    Fixed("III", "accept_dialog_key complete_dialog_key remove_quest"),
    Texts("condition_script action_script"),
)
_DIALOG_CONDITIONS = (TextLists("accept_dialog_conditions progress_dialog_conditions complete_dialog_conditions"),)
_PERIOD_TIMES = (ValueList("period", "q"),)
_PERIOD_TEXTS = (TextLists("period_texts"),)
_GOAL = (Texts("do_guide objective_text_kr"),)

# From the reward lists to the Record End.
_BODY = (_ITEMS, _POSITIONS, Texts(_DIALOGS))
_DIALOG_VARIANTS = (TextLists("accept_dialog_texts_kr progress_dialog_texts_kr complete_dialog_texts_kr"), _ICONS)
_NOT_ACCEPT_DIALOG = (Texts("not_accept_dialog_kr"), _ICONS)

_REGION_KEYS = ValueList("region_keys", "H")
_REPEAT = "unknown_region_keys_00 repeat_time repeat_day"

_HEAD_18 = (
    Fixed("II4B", "quest_category packed_quest_id guide_force is_main_quest guide_auto_erase unknown_q07"),
    _REGION_KEYS,
    Fixed("IIBBBQ", f"{_REPEAT} is_user_base_quest reset_limit_time limit_time"),
)
# Seven bytes more after limit_time.
_HEAD_19 = (*_HEAD_18, Fixed("BHI", "unknown_limit_time_08 unknown_limit_time_09 unknown_limit_time_0b"))
_HEAD_17 = (*_HEAD_18[:2], Fixed("IIB", _REPEAT))
_HEAD_16 = (
    Fixed(
        "II4BHIIB",
        f"quest_category packed_quest_id guide_force is_main_quest guide_auto_erase unknown_q07 region_key {_REPEAT}",
    ),
)
_HEAD_12 = (
    Fixed("II3BHIIB", f"quest_category packed_quest_id guide_force is_main_quest guide_auto_erase region_key {_REPEAT}"),
)
_HEAD_8 = (
    Fixed(
        "III3BHIIB",
        f"quest_category select_type packed_quest_id guide_force is_main_quest guide_auto_erase region_key {_REPEAT}",
    ),
)
_HEAD_7 = (
    Fixed(
        "III3BHI",
        "quest_category select_type packed_quest_id guide_force is_main_quest guide_auto_erase region_key "
        "unknown_region_keys_00",
    ),
)
_HEAD_4 = (Fixed("IIBHI", "quest_category packed_quest_id guide_force region_key unknown_region_keys_00"),)

_END_18 = (
    Fixed("IIIBBB", "packed_quest_id_echo quest_region accept_push_item unknown_end_0c is_escort_quest is_hide_quest_count"),
)
_END_17 = (
    Fixed(
        "QIII5B",
        "limit_time packed_quest_id_echo quest_region accept_push_item unknown_end_0c is_user_base_quest "
        "is_escort_quest is_hide_quest_count reset_limit_time",
    ),
)
_END_7 = (
    Fixed(
        "QIIII6B",
        "limit_time packed_quest_id_echo repeat_time quest_region accept_push_item repeat_day unknown_end_0c "
        "is_user_base_quest is_escort_quest is_hide_quest_count reset_limit_time",
    ),
)
_END_6 = (
    Fixed(
        "QIIII5B",
        "limit_time packed_quest_id_echo repeat_time quest_region accept_push_item repeat_day "
        "is_user_base_quest is_escort_quest is_hide_quest_count reset_limit_time",
    ),
)
_END_5 = (
    Fixed(
        "QQIIIII6B",
        "expected_price limit_time packed_quest_id_echo repeat_time recommend_level quest_region accept_push_item "
        "repeat_day is_user_base_quest is_escort_quest is_hide_quest_count is_hidden_ui reset_limit_time",
    ),
)
_END_4 = (
    Fixed(
        "QQIIIIII8B",
        "expected_price limit_time packed_quest_id_echo repeat_time recommend_level quest_region select_type "
        "accept_push_item repeat_day is_user_base_quest is_escort_quest is_hide_quest_count guide_auto_erase "
        "is_hidden_ui is_main_quest reset_limit_time",
    ),
)

_REWARDS_178 = Rewards(REWARD_ENTRY_LAYOUT_2)
_REWARDS_180 = Rewards(REWARD_ENTRY_180)
_REWARDS_182 = Rewards(REWARD_ENTRY_182)
_REWARDS_186 = Rewards(REWARD_ENTRY_186)
_REWARDS_188 = Rewards(REWARD_ENTRY_LAYOUT_1)

# Client 2059 only: both icons and the repeat fields before the ID.
_LAYOUT_3 = (
    *_LEAD,
    *_GOAL,
    _ICONS,
    Fixed("IBIBIBH", "quest_category is_user_base_quest repeat_time repeat_day packed_quest_id guide_force region_key"),
    ValueList("contents_group_hashes", "I"),
    Fixed("I", "unknown_region_keys_00"),
    _REWARDS_188,
    *_BODY,
    Texts("not_accept_dialog_kr"),
    Fixed(
        "QQIIIII6B",
        "expected_price limit_time packed_quest_id_echo recommend_level quest_region select_type accept_push_item "
        "is_escort_quest is_hide_quest_count guide_auto_erase is_hidden_ui is_main_quest reset_limit_time",
    ),
)

_OLD_LEAD = (
    Fixed("II", "accept_dialog_key complete_dialog_key"),
    Texts("complete_display_kr"),
    Fixed("I", "recommend_level"),
    Texts("condition_script action_script"),
)
_OLD_REST = (
    Texts("objective_text_kr do_guide"),
    Fixed("B", "is_escort_quest"),
    _REWARDS_188,
    Fixed("QIIB", "expected_price accept_push_item remove_quest guide_auto_erase"),
    Texts("title_kr description_kr"),
    _POSITIONS,
    _ICONS,
    LinkGroups("adventurer_notes"),
    Texts("accept_dialog_kr not_accept_dialog_kr complete_dialog_kr progress_dialog_kr"),
    Fixed(
        "IBBIIIIBHBB",
        "repeat_time repeat_day is_user_base_quest quest_region quest_category select_type packed_quest_id "
        "guide_force region_key is_hidden_ui is_main_quest",
    ),
    ValueList("contents_group_hashes", "I"),
    Fixed("QBIB", "limit_time reset_limit_time unknown_contents_group_hashes_09 is_hide_quest_count"),
)

_TO_GOAL = (*_LEAD, *_GOAL)
_TO_GOAL_WITH_CONDITIONS = (*_LEAD, *_DIALOG_CONDITIONS, *_GOAL)
_TO_GOAL_WITH_PERIOD_TEXTS = (*_LEAD, *_DIALOG_CONDITIONS, *_PERIOD_TEXTS, *_GOAL)
_TO_GOAL_WITH_PERIOD = (*_LEAD, *_DIALOG_CONDITIONS, *_PERIOD_TIMES, *_GOAL)
_TO_GOAL_19 = (*_LEAD_19, *_DIALOG_CONDITIONS, *_PERIOD_TIMES, *_GOAL)
_BODY_WITH_VARIANTS = (*_BODY, *_DIALOG_VARIANTS)
_BODY_AND_ICONS = (*_BODY, _ICONS)

# Newest first.
LAYOUTS = (
    QuestLayout(19, (*_TO_GOAL_19, *_HEAD_19, _REWARDS_180, *_BODY_WITH_VARIANTS, *_END_18), (ClientRange(3561),)),
    QuestLayout(
        18,
        (*_TO_GOAL_WITH_PERIOD, *_HEAD_18, _REWARDS_178, *_BODY_WITH_VARIANTS, *_END_18),
        (ClientRange(3537, 3537),),
    ),
    QuestLayout(
        17, (*_TO_GOAL_WITH_PERIOD, *_HEAD_17, _REWARDS_178, *_BODY_WITH_VARIANTS, *_END_17), (ClientRange(3095, 3482),)
    ),
    QuestLayout(
        16, (*_TO_GOAL_WITH_PERIOD, *_HEAD_16, _REWARDS_178, *_BODY_WITH_VARIANTS, *_END_17), (ClientRange(2935, 3086),)
    ),
    QuestLayout(
        15,
        (*_TO_GOAL_WITH_PERIOD_TEXTS, *_HEAD_16, _REWARDS_178, *_BODY_WITH_VARIANTS, *_END_17),
        (ClientRange(2923, 2932),),
    ),
    QuestLayout(
        14,
        (*_TO_GOAL_WITH_PERIOD_TEXTS, *_HEAD_16, _REWARDS_182, *_BODY_WITH_VARIANTS, *_END_17),
        (ClientRange(2872, 2919),),
    ),
    QuestLayout(
        13,
        (*_TO_GOAL_WITH_CONDITIONS, *_HEAD_16, _REWARDS_182, *_BODY_WITH_VARIANTS, *_END_17),
        (ClientRange(2794, 2863),),
    ),
    QuestLayout(
        12,
        (*_TO_GOAL_WITH_CONDITIONS, *_HEAD_12, _REWARDS_182, *_BODY_WITH_VARIANTS, *_END_17),
        (ClientRange(2583, 2783),),
    ),
    QuestLayout(
        11,
        (*_TO_GOAL_WITH_CONDITIONS, *_HEAD_12, _REWARDS_186, *_BODY_WITH_VARIANTS, *_END_17),
        (ClientRange(2575, 2575),),
    ),
    QuestLayout(10, (*_TO_GOAL, *_HEAD_12, _REWARDS_186, *_BODY_AND_ICONS, *_END_17), (ClientRange(2553, 2567),)),
    QuestLayout(9, (*_TO_GOAL, *_HEAD_12, _REWARDS_188, *_BODY_AND_ICONS, *_END_17), (ClientRange(2498, 2545),)),
    QuestLayout(8, (*_TO_GOAL, *_HEAD_8, _REWARDS_188, *_BODY_AND_ICONS, *_END_17), (ClientRange(2421, 2492),), True),
    QuestLayout(7, (*_TO_GOAL, *_HEAD_7, _REWARDS_188, *_BODY_AND_ICONS, *_END_7), (ClientRange(2352, 2414),), True),
    QuestLayout(6, (*_TO_GOAL, *_HEAD_7, _REWARDS_188, *_BODY_AND_ICONS, *_END_6), (ClientRange(2259, 2347),), True),
    QuestLayout(
        5, (*_TO_GOAL, *_HEAD_7, _REWARDS_188, *_BODY, *_NOT_ACCEPT_DIALOG, *_END_5), (ClientRange(2073, 2250),), True
    ),
    QuestLayout(
        4, (*_TO_GOAL, *_HEAD_4, _REWARDS_188, *_BODY, *_NOT_ACCEPT_DIALOG, *_END_4), (ClientRange(2063, 2067),), True
    ),
    QuestLayout(3, _LAYOUT_3, (ClientRange(2059, 2059),), True),
    QuestLayout(2, (*_OLD_LEAD, _ITEMS, *_OLD_REST), (ClientRange(2005, 2052),), True),
    QuestLayout(1, (*_OLD_LEAD, *_OLD_REST), (ClientRange(1717, 2000),), True),
)
