"""`skill.dbss`: the rule record of every skill rank.

`skilloffset.dbss` maps each skill key (`skill_no << 16 | level`) to its
record. A record, in order (Layout 5 shown):

    u32 skill_key | u32 level_1_key | u8 is_attack_skill
    | ascii action_name | u32 action_hash | u8 is_prompt_for_learning
    | u16 need_skill_point | u32 need_level | u64 need_money_for_learning
    | u32 need_item_key_for_learning | u64 need_item_count_for_learning
    | u16 need_skill_level_1 | u16 need_skill_no_1 | u16 need_skill_level_2
    | u16 need_skill_no_2
    | u8 do_require_point_need | f32 require_hp | u32 resource_cost
    | u32 require_sub_resource_point | u8 sub_resource_type | u32 stamina_cost
    | u8[21] item cost and reuse rules | u32 cooldown_ms | u32[10] buff_ids
    | utf16 description | utf16 script | u8 | u8 has_party_buff | u8[3]
    | u8 is_developing_contents | u8 is_fusion | u8[29] flags and linked skills
    | u32 n + n x u32 next_skill_keys | u32 text_no
    | u32 m + m x u32 related_cool_time_skill_keys | f32 target_search_angle
    | u8 is_except_cool_time | u8 is_active_item_skill | u8

Layout 4 (clients 3242 to 3458) stores `buff_ids` as u16. Layout 3 (2259 to
3235) also stores `reuse_group`, one of the reuse rules, as u16 instead of u32.
Layout 2 (2250) adds a u32 list of `special_weapon_hit_effects` after
`related_cool_time_skill_keys`, and Layout 1 (1481 to 2243) has that list and
ends after `is_except_cool_time`. Nothing in the file names its layout, so it
is read with the first layout, in client order, that reads every record.

Strings are a u64 unit count plus UTF-16LE (text) or ASCII (action_name).
Full layout in docs/file-formats/dbss/skill_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.inline_text import decode_inline_text
from _common.pabr_offset import PabrOffsetRow, parse_pabr_u32_offset_rows
from _common.record_reader import RecordReader
from _common.shared_parse import shared_parse
from _common.skill import split_skill_key

_U8 = struct.Struct("<B")
_U32 = struct.Struct("<I")
_KEY_PAIR = struct.Struct("<II")
_BUFF_SLOTS = 10
# is_prompt_for_learning to need_skill_no_2, the learning rules. The skill
# points, level and required skills are also in skillsimply.dbss.
_LEARNING = struct.Struct("<BHIQIQHHHH")
# do_require_point_need and require_hp.
_HP_COST_SIZE = 5
# require_sub_resource_point and sub_resource_type.
_SUB_RESOURCE_SIZE = 5
# is_usable_while_in_cool_time to link_tooltip_skill_key (36 bytes); only
# has_party_buff, is_developing_contents and is_fusion are read.
_SCRIPT_TAIL = struct.Struct("<xB3xBB29x")
# target_search_angle and is_except_cool_time.
_COOL_TIME_END_SIZE = 5
# is_active_item_skill, then unknown_end.
_ACTIVE_ITEM_END = struct.Struct("<Bx")


@dataclass(frozen=True)
class SkillLayout:
    """One documented Skill Record shape. `number` is its Layout N in the doc."""

    number: int
    # need_item_key to cooldown_ms: the item cost and the reuse rules, with a
    # u32 reuse_group (21 bytes) or a u16 one (19).
    use_rules_size: int
    # Ten buff ID slots, u32 or u16.
    buff_ids: struct.Struct
    # Layouts 1 and 2: a u32 list of special_weapon_hit_effects after
    # related_cool_time_skill_keys.
    has_special_weapon_hit_effects: bool
    # u8 is_active_item_skill and the zero byte unknown_end, from Layout 2 on.
    has_is_active_item_skill: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


_U32_BUFF_IDS = struct.Struct(f"<{_BUFF_SLOTS}I")
_U16_BUFF_IDS = struct.Struct(f"<{_BUFF_SLOTS}H")

# Newest first.
LAYOUTS = (
    SkillLayout(
        5, use_rules_size=21, buff_ids=_U32_BUFF_IDS, has_special_weapon_hit_effects=False, has_is_active_item_skill=True,
        clients=(ClientRange(3464),),
    ),
    SkillLayout(
        4, use_rules_size=21, buff_ids=_U16_BUFF_IDS, has_special_weapon_hit_effects=False, has_is_active_item_skill=True,
        clients=(ClientRange(3242, 3458),),
    ),
    SkillLayout(
        3, use_rules_size=19, buff_ids=_U16_BUFF_IDS, has_special_weapon_hit_effects=False, has_is_active_item_skill=True,
        clients=(ClientRange(2259, 3235),),
    ),
    SkillLayout(
        2, use_rules_size=19, buff_ids=_U16_BUFF_IDS, has_special_weapon_hit_effects=True, has_is_active_item_skill=True,
        clients=(ClientRange(2250, 2250),),
    ),
    SkillLayout(
        1, use_rules_size=19, buff_ids=_U16_BUFF_IDS, has_special_weapon_hit_effects=True, has_is_active_item_skill=False,
        clients=(ClientRange(1481, 2243),),
    ),
)


@dataclass(frozen=True)
class SkillLearning:
    """What learning the rank takes; `0` in a field means no such requirement."""

    is_prompt_for_learning: int
    need_skill_point: int
    need_level: int
    need_money_for_learning: int
    need_item_key_for_learning: int
    need_item_count_for_learning: int
    need_skill_level_1: int
    need_skill_no_1: int
    need_skill_level_2: int
    need_skill_no_2: int

    @property
    def need_skills(self) -> tuple[tuple[int, int], ...]:
        """The set `(skill_no, level)` pairs that must be learned first, in slot order."""
        pairs = ((self.need_skill_no_1, self.need_skill_level_1), (self.need_skill_no_2, self.need_skill_level_2))
        return tuple(pair for pair in pairs if pair[0])


@dataclass(frozen=True)
class SkillRecord:
    skill_key: int
    action_name: str
    learning: SkillLearning
    resource_cost: int
    stamina_cost: int
    cooldown_ms: int
    buff_ids: tuple[int, ...]
    description_kr: str
    script: str
    # Whether its buffs are party buffs (buff.dbss `is_party_buff`).
    has_party_buff: bool
    is_developing_contents: bool
    is_fusion: bool
    next_skill_keys: tuple[int, ...]
    related_cool_time_skill_keys: tuple[int, ...]
    # Whether worn gear grants it (enchantactiveskillitem.bss). None in Layout 1, which ends before it.
    is_active_item_skill: bool | None

    @property
    def skill_no(self) -> int:
        return split_skill_key(self.skill_key)[0]

    @property
    def level(self) -> int:
        return split_skill_key(self.skill_key)[1]


def _key_list(reader: RecordReader) -> tuple[int, ...]:
    (count,) = reader.unpack(_U32)
    return reader.unpack(struct.Struct(f"<{count}I"))


def _parse_record(data: bytes, row: PabrOffsetRow, layout: SkillLayout) -> SkillRecord:
    """Walk one record. Raises ValueError when it does not end at its index size."""
    label = f"skill 0x{row.entry_id:08X}"
    reader = RecordReader(data, row.offset, row.offset + row.size, label)
    key, _level_1_key = reader.unpack(_KEY_PAIR)
    if key != row.entry_id:
        raise ValueError(f"record at 0x{row.offset:X} holds key 0x{key:08X}, index says 0x{row.entry_id:08X}")

    reader.unpack(_U8)  # is_attack_skill
    action_name = reader.text(wide=False)
    reader.unpack(_U32)  # action_hash
    learning = SkillLearning(*reader.unpack(_LEARNING))
    reader.skip(_HP_COST_SIZE)
    (resource_cost,) = reader.unpack(_U32)
    reader.skip(_SUB_RESOURCE_SIZE)
    (stamina_cost,) = reader.unpack(_U32)
    reader.skip(layout.use_rules_size)
    (cooldown_ms,) = reader.unpack(_U32)
    # The IDs fill the front slots; the rest are zero.
    buff_ids = tuple(buff_id for buff_id in reader.unpack(layout.buff_ids) if buff_id)
    description_kr = reader.text(wide=True)
    script = reader.text(wide=True)
    has_party_buff, is_developing_contents, is_fusion = reader.unpack(_SCRIPT_TAIL)
    next_skill_keys = _key_list(reader)
    reader.unpack(_U32)  # text_no
    related_cool_time_skill_keys = _key_list(reader)
    if layout.has_special_weapon_hit_effects:
        _key_list(reader)
    reader.skip(_COOL_TIME_END_SIZE)
    is_active_item_skill = bool(reader.unpack(_ACTIVE_ITEM_END)[0]) if layout.has_is_active_item_skill else None
    if not reader.at_end():
        raise ValueError(f"{label} ends {reader.remaining()} bytes before its index size")

    return SkillRecord(
        skill_key=key,
        action_name=action_name,
        learning=learning,
        resource_cost=resource_cost,
        stamina_cost=stamina_cost,
        cooldown_ms=cooldown_ms,
        buff_ids=buff_ids,
        description_kr=decode_inline_text(description_kr),
        script=script,
        has_party_buff=bool(has_party_buff),
        is_developing_contents=bool(is_developing_contents),
        is_fusion=bool(is_fusion),
        next_skill_keys=next_skill_keys,
        related_cool_time_skill_keys=related_cool_time_skill_keys,
        is_active_item_skill=is_active_item_skill,
    )


def parse_skill_records(data: bytes, offset_data: bytes) -> list[SkillRecord]:
    """One record per index row, in index order, read with the first layout
    (in client order) under which every record ends exactly at its index size.

    The whole file decides: a Layout 1 record with an empty description and
    script also walks as Layout 4, and on client 1784 the first 66 records do.
    Raises ValueError, naming where each layout broke, when none fits.
    """
    rows = parse_pabr_u32_offset_rows(offset_data)
    return parse_with_layouts(LAYOUTS, "skill.dbss", lambda layout: [_parse_record(data, row, layout) for row in rows])


@shared_parse
def build_skill_buff_index(data: bytes, offset_data: bytes) -> dict[int, tuple[int, ...]]:
    """Map a skill key to the buffs it applies, in slot order; skills without buffs are left out."""
    return {
        record.skill_key: record.buff_ids
        for record in parse_skill_records(data, offset_data)
        if record.buff_ids
    }
