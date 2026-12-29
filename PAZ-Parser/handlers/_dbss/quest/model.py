from __future__ import annotations

from typing import TypedDict

from _common.quest.reward_entry import RewardEntry


class FamilyStat(TypedDict):
    """One permanent Family-stat reward from a counted reward entry."""

    entry: int
    type: int
    label: str
    value: float | None


class QuestItem(TypedDict):
    item_key: int
    item_count: int


class QuestPosition(TypedDict):
    x: float
    y: float
    z: float
    radius: float


class AdventurerNote(TypedDict):
    url: str
    author: str


class AdventurerNoteGroup(TypedDict):
    service_resource_type: int
    links: list[AdventurerNote]


class QuestRecord(TypedDict):
    """One quest; a field that is None is not stored by the file's layout."""

    row: int
    offset: int
    size: int
    packed_quest_id: int
    packed_quest_id_echo: int | None
    quest_chain_id: int
    quest_id: int
    accept_dialog_key: int
    complete_dialog_key: int
    remove_quest: int
    condition_script: str
    action_script: str
    do_guide: str
    objective_text_kr: str
    # Unix times (start, end), or none.
    period: list[int] | None
    # `NAEU;2025/05/29-09:00;2025/06/11-23:59`, one per service region.
    period_texts: list[str] | None
    quest_category: int
    quest_region: int
    select_type: int | None
    repeat_time: int
    repeat_day: int
    limit_time: int
    reset_limit_time: int
    recommend_level: int | None
    expected_price: int | None
    accept_push_item: int
    guide_force: int
    guide_auto_erase: int
    is_main_quest: int
    is_user_base_quest: int
    is_escort_quest: int
    is_hide_quest_count: int
    is_hidden_ui: int | None
    region_key: int | None
    region_keys: list[int] | None
    contents_group_hashes: list[int] | None
    base_rewards: list[RewardEntry]
    select_rewards: list[RewardEntry]
    season_rewards: list[RewardEntry]
    reward_sell_price: int
    complete_remove_items: list[QuestItem] | None
    positions: list[QuestPosition]
    complete_display_kr: str
    title_kr: str
    description_kr: str
    accept_dialog_kr: str
    progress_dialog_kr: str
    complete_dialog_kr: str
    not_accept_dialog_kr: str | None
    accept_dialog_conditions: list[str] | None
    progress_dialog_conditions: list[str] | None
    complete_dialog_conditions: list[str] | None
    accept_dialog_texts_kr: list[str] | None
    progress_dialog_texts_kr: list[str] | None
    complete_dialog_texts_kr: list[str] | None
    icon_path: str
    growth_pass_icon_path: str
    adventurer_notes: list[AdventurerNoteGroup] | None
    is_hard_core_quest: int | None
    # A row of remotequestlist.bss.
    is_remote_quest: int | None
    # A sequentialqueststaticstatusmanager.bss key, 0 for none, and the
    # quest's place in that sequence, from 1 up.
    sequential_quest_key: int | None
    sequential_quest_order: int | None
    text_no: int
    quest_position_type: int | None
    family_stats: list[FamilyStat]
