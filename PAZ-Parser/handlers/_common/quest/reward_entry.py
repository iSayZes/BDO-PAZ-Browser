"""The quest reward entry and the reward group around it.

`quest.dbss`, `challenge.dbss`, `guildquest.dbss`, `growthpasscategory.dbss`,
`growthpasstotalreward.dbss` and `moonblessingss.dbss` store the same entry.
It opens with the 2016 `gc::QuestRewardElement` members, byte-packed with the
pointer dropped:

    u32 reward_type | i64 experience | i32 skill_experience
    | i32 product_experience | u8 life_experience_type | i32 life_experience
    | u32 item_key | i64 item_count | u16 intimacy_character | i32 intimacy_value

then the members of the reward types the 2016 enum does not have, here in the
188-byte entry:

    i32 mental_card_key | u16 coupon | u8 exp_grade | u32 instance_contents_point
    | u8[49] character_stat | u8[53] family_stat | i32 family_stat_point
    | i32 bonus_money_rate | u16 edan_pass_open | u32 max_fever_point
    | u32 add_fever_point | u8 has_add_fever_drop_rate | u8 season_no
    | i32 battle_pass_point | i64 explore_exp

`reward_type` picks the member that holds the reward. Newer clients dropped
members and left the rest in place:

    188 bytes  up to client 2545  every member
    186 bytes  2553 to 2575       no edan_pass_open
    182 bytes  2583 to 2919       one i32 (unknown_9c) in place of
                                  family_stat_point and bonus_money_rate
    178 bytes  2923 to 3537       no battle_pass_point
    180 bytes  3561 on            u32 intimacy_character

A list is a u32 count and the entries back to back. A reward group is three
lists (base, select and season rewards) and an i64, the vendor value of the
rewards. "Reward Entry" and "Reward Group Value" in
docs/file-formats/dbss/quest_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass, replace
from typing import Any, TypedDict

from _common.record_reader import RecordReader


REWARD_ENTRY_SIZE = 178

# gc::RewardType of the 2016 client.
REWARD_EXP = 0
REWARD_SKILL_EXP = 1
REWARD_LIFE_EXP = 2
REWARD_ITEM = 3
REWARD_INTIMACY = 4
# Later types: the client Lua enum names, matched to their values by the
# Quest_Table script calls of client 1784 (Reward Types in quest_dbss.md).
REWARD_KNOWLEDGE = 5
REWARD_EXP_GRADE = 7
REWARD_SKILL_EXP_GRADE = 8
REWARD_EXPLORE_EXP = 9
REWARD_FAMILY_STAT = 12
REWARD_FEVER_POINT = 17
REWARD_SEASON_REWARD = 18
REWARD_TYPE_NAMES = {
    REWARD_EXP: "eRewardExp",
    REWARD_SKILL_EXP: "eRewardSkillExp",
    REWARD_LIFE_EXP: "eRewardLifeExp",
    REWARD_ITEM: "eRewardItem",
    REWARD_INTIMACY: "eRewardIntimacy",
    REWARD_KNOWLEDGE: "eRewardKnowledge",
    REWARD_EXP_GRADE: "eRewardExpGrade",
    REWARD_SKILL_EXP_GRADE: "eRewardSkillExpGrade",
    REWARD_EXPLORE_EXP: "eRewardExploreExp",
    REWARD_FAMILY_STAT: "eRewardFamilyStat",
    # The client Lua spells this one `__eeRewardFeverPoint`.
    REWARD_FEVER_POINT: "eeRewardFeverPoint",
    REWARD_SEASON_REWARD: "eRewardSeasonReward",
}

# Start of the Family Stat Union (`quest.dbss`).
FAMILY_STAT_OFFSET = 0x67

# intimacy_character is a u16, a u32 from client 3561 on.
_HEAD = struct.Struct("<IqiiBiIqHi")
_HEAD_U32_CHARACTER = struct.Struct("<IqiiBiIqIi")
# The members after the head, up to the family stat union.
_STAT_FORMAT = "iHBI49s53s"
_STAT_FIELDS = (
    "mental_card_key", "coupon", "exp_grade", "instance_contents_point", "character_stat", "family_stat",
)
_FEVER_FORMAT = "IIBB"
_FEVER_FIELDS = ("max_fever_point", "add_fever_point", "has_add_fever_drop_rate", "season_no")
# Members some entry sizes lack; read_reward_entry returns None for those.
_OPTIONAL_FIELDS = ("family_stat_point", "bonus_money_rate", "edan_pass_open", "unknown_9c", "battle_pass_point")
_U32 = struct.Struct("<I")
_I64 = struct.Struct("<q")


@dataclass(frozen=True)
class RewardEntryLayout:
    """One documented Reward Entry shape: the 2016 head, then `tail`."""

    tail: struct.Struct
    tail_fields: tuple[str, ...]
    head: struct.Struct = _HEAD

    @property
    def size(self) -> int:
        return self.head.size + self.tail.size


def _entry_layout(middle: dict[str, str], has_battle_pass_point: bool) -> RewardEntryLayout:
    """The entry whose members between the family stat and the fever points are `middle` (name to format)."""
    battle_pass = {"battle_pass_point": "i"} if has_battle_pass_point else {}
    tail_format = "".join(("<", _STAT_FORMAT, *middle.values(), _FEVER_FORMAT, *battle_pass.values(), "q"))
    return RewardEntryLayout(
        struct.Struct(tail_format), (*_STAT_FIELDS, *middle, *_FEVER_FIELDS, *battle_pass, "explore_exp")
    )


_POINT_AND_RATE = {"family_stat_point": "i", "bonus_money_rate": "i"}
REWARD_ENTRY_LAYOUT_1 = _entry_layout({**_POINT_AND_RATE, "edan_pass_open": "H"}, has_battle_pass_point=True)
REWARD_ENTRY_186 = _entry_layout(_POINT_AND_RATE, has_battle_pass_point=True)
REWARD_ENTRY_182 = _entry_layout({"unknown_9c": "i"}, has_battle_pass_point=True)
REWARD_ENTRY_LAYOUT_2 = _entry_layout({"unknown_9c": "i"}, has_battle_pass_point=False)
# Client 3561 on.
REWARD_ENTRY_180 = replace(REWARD_ENTRY_LAYOUT_2, head=_HEAD_U32_CHARACTER)


class RewardEntry(TypedDict):
    reward_type: int
    experience: int
    skill_experience: int
    product_experience: int
    life_experience_type: int
    life_experience: int
    item_key: int
    item_count: int
    intimacy_character: int
    intimacy_value: int
    # Knowledge (mentalcard.dbss card) of type 5.
    mental_card_key: int
    # Coupon number of type 6.
    coupon: int
    # expgrade() argument of type 7.
    exp_grade: int
    # instancecontentspoint() argument of type 10.
    instance_contents_point: int
    # The character stat union of type 11, as hex.
    character_stat: str
    # The Family Stat Union as hex; quest.dbss decodes it.
    family_stat: str
    # Types 13, 15 and 16; None in the entry sizes without the member.
    family_stat_point: int | None
    bonus_money_rate: int | None
    edan_pass_open: int | None
    # The 182 and 178-byte entries keep one of family_stat_point and
    # bonus_money_rate; which one is open.
    unknown_9c: int | None
    # Agris Fever points of type 17, and whether it adds the drop rate of the
    # game options.
    max_fever_point: int
    add_fever_point: int
    has_add_fever_drop_rate: int
    # Season of type 18.
    season_no: int
    # Type 19; None in the 178-byte entry.
    battle_pass_point: int | None
    # Contribution EXP of type 9.
    explore_exp: int


class RewardGroup(TypedDict):
    base_reward_count: int
    base_rewards: list[RewardEntry]
    select_reward_count: int
    select_rewards: list[RewardEntry]
    season_reward_count: int
    season_rewards: list[RewardEntry]
    # What a vendor pays for the reward items, computed when the file is built.
    reward_sell_price: int


def read_reward_entry(reader: RecordReader, layout: RewardEntryLayout = REWARD_ENTRY_LAYOUT_2) -> RewardEntry:
    """One entry at the reader's position."""
    (
        reward_type,
        experience,
        skill_experience,
        product_experience,
        life_experience_type,
        life_experience,
        item_key,
        item_count,
        intimacy_character,
        intimacy_value,
    ) = reader.unpack(layout.head)
    tail: dict[str, Any] = dict.fromkeys(_OPTIONAL_FIELDS) | dict(zip(layout.tail_fields, reader.unpack(layout.tail), strict=True))
    return RewardEntry(
        reward_type=reward_type,
        experience=experience,
        skill_experience=skill_experience,
        product_experience=product_experience,
        life_experience_type=life_experience_type,
        life_experience=life_experience,
        item_key=item_key,
        item_count=item_count,
        intimacy_character=intimacy_character,
        intimacy_value=intimacy_value,
        mental_card_key=tail["mental_card_key"],
        coupon=tail["coupon"],
        exp_grade=tail["exp_grade"],
        instance_contents_point=tail["instance_contents_point"],
        character_stat=tail["character_stat"].hex(),
        family_stat=tail["family_stat"].hex(),
        family_stat_point=tail["family_stat_point"],
        bonus_money_rate=tail["bonus_money_rate"],
        edan_pass_open=tail["edan_pass_open"],
        unknown_9c=tail["unknown_9c"],
        max_fever_point=tail["max_fever_point"],
        add_fever_point=tail["add_fever_point"],
        has_add_fever_drop_rate=tail["has_add_fever_drop_rate"],
        season_no=tail["season_no"],
        battle_pass_point=tail["battle_pass_point"],
        explore_exp=tail["explore_exp"],
    )


def read_reward_list(reader: RecordReader, layout: RewardEntryLayout = REWARD_ENTRY_LAYOUT_2) -> list[RewardEntry]:
    """A u32 count, then that many entries."""
    (count,) = reader.unpack(_U32)
    return [read_reward_entry(reader, layout) for _ in range(count)]


def read_reward_group(reader: RecordReader, layout: RewardEntryLayout = REWARD_ENTRY_LAYOUT_2) -> RewardGroup:
    """The base, select and season reward lists, then their vendor value."""
    base_rewards = read_reward_list(reader, layout)
    select_rewards = read_reward_list(reader, layout)
    season_rewards = read_reward_list(reader, layout)
    (reward_sell_price,) = reader.unpack(_I64)
    return RewardGroup(
        base_reward_count=len(base_rewards),
        base_rewards=base_rewards,
        select_reward_count=len(select_rewards),
        select_rewards=select_rewards,
        season_reward_count=len(season_rewards),
        season_rewards=season_rewards,
        reward_sell_price=reward_sell_price,
    )
