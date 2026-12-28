"""`skillsimply.dbss`: the learning rules of every skill rank.

`skillsimplyoffset.dbss` (bare u32 rows, no magic) maps each skill key to its
record. A record, in order (Layout 4 shown):

    u32 skill_key | u32 level_1_key | u32 kind | u8 branch | u8 opposite_branch
    | u32 n + n x u32 contents_group_hashes
    | u8 is_auto_learn_skill_by_level | u32 need_level | u16 previous_rank_no
    | u32 n + n x u32 next_rank_keys
    | u8 require_equip_type | u8 is_weapon | u8 is_sub_weapon | u8[4]
    | u8 equip_slot | u8 | u32 equipped_item_key | u32 skill_owner_type
    | u8 has_awakening_abilities
    | u32 first_rank_key | u8 is_fusion | u8 condition
    | u8 piece_count_of_partial_skill | u8 can_quick_slot
    | u16 max_level | u64 class_mask
    | u16 need_skill_level_1 + u16 need_skill_no_1 | u16 + u16 need_skill_no_2
    | u64 need_money_for_learning | u16 need_skill_point | u32 need_item_key_for_learning
    | u64 n + n x u16 exclusive_skill_nos
    | u64 need_item_count_for_learning | u8 is_attack_skill | u8 is_except_cool_time
    | u32 n + n x u32 related_cool_time_skill_keys | u8 need_buff_module_type

Layout 3 (clients 1493 to 1674) has no `need_buff_module_type`, Layout 2 (1426
to 1489) also no `is_except_cool_time`, and Layout 1 (1292 to 1417) ends after
`is_attack_skill`. Their records
hold None for the two fields and an empty key list. Nothing in the file names
its layout, so it is read with the first layout, in client order, that reads
every record.

Full layout and the sheet columns behind the names in
docs/file-formats/dbss/skillsimply_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import PabrOffsetRow, parse_bare_u32_offset_rows
from _common.record_reader import RecordReader
from _common.skill import split_skill_key
from _common.contents_group import contents_group_key

_U16 = struct.Struct("<H")
_U32 = struct.Struct("<I")
_U64 = struct.Struct("<Q")
# skill_key, level_1_key, kind, branch, then opposite_branch.
_HEAD = struct.Struct("<IIIBx")
# is_auto_learn_skill_by_level, need_level, previous_rank_no.
_RANK = struct.Struct("<BIH")
# The nine equip type bytes (itemenchant_dbss.md, Equip Type Bytes), of which
# is_extractable to is_two_handed and enchant_fail_type are skipped, then
# equipped_item_key (0 on every record), skill_owner_type and has_awakening_abilities.
_EQUIP = struct.Struct("<BBB4xBx4xIB")
# first_rank_key, is_fusion, condition, piece_count_of_partial_skill (always 0), can_quick_slot, max_level, class_mask.
_CLASS = struct.Struct("<IBBxBHQ")
# Two (need_skill_level, need_skill_no) pairs, need_money_for_learning, need_skill_point and
# need_item_key_for_learning. The money and item come from skill.dbss, whose handler shows them.
_NEEDS = struct.Struct("<2xH2xH8xH4x")
# need_item_count_for_learning, then is_attack_skill.
_ATTACK = struct.Struct("<8xB")
_U8 = struct.Struct("<B")


@dataclass(frozen=True)
class SkillSimplyLayout:
    """One documented record shape. `number` is its Layout N in the doc."""

    number: int
    # Which fields follow is_attack_skill.
    has_is_except_cool_time: bool
    has_related_cool_time_skill_keys: bool
    has_need_buff_module_type: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    SkillSimplyLayout(
        4, has_is_except_cool_time=True, has_related_cool_time_skill_keys=True, has_need_buff_module_type=True,
        clients=(ClientRange(1680),),
    ),
    SkillSimplyLayout(
        3, has_is_except_cool_time=True, has_related_cool_time_skill_keys=True, has_need_buff_module_type=False,
        clients=(ClientRange(1493, 1674),),
    ),
    SkillSimplyLayout(
        2, has_is_except_cool_time=False, has_related_cool_time_skill_keys=True, has_need_buff_module_type=False,
        clients=(ClientRange(1426, 1489),),
    ),
    SkillSimplyLayout(
        1, has_is_except_cool_time=False, has_related_cool_time_skill_keys=False, has_need_buff_module_type=False,
        clients=(ClientRange(1292, 1417),),
    ),
)


@dataclass(frozen=True)
class SkillSimplyRecord:
    skill_key: int
    kind: int
    branch: int
    contents_group_hashes: tuple[int, ...]
    is_auto_learn_skill_by_level: bool
    need_level: int
    previous_rank_no: int
    next_rank_keys: tuple[int, ...]
    require_equip_type: int
    is_weapon: bool
    is_sub_weapon: bool
    equip_slot: int
    skill_owner_type: int
    # Whether the skill has Skill Add-on options (skillawakeningability2.bss).
    has_awakening_abilities: bool
    first_rank_key: int
    is_fusion: bool
    condition: bool
    can_quick_slot: bool
    max_level: int
    class_mask: int
    need_skill_nos: tuple[int, ...]
    need_skill_point: int
    exclusive_skill_nos: tuple[int, ...]
    is_attack_skill: bool
    # None on the layouts that end before it.
    is_except_cool_time: bool | None
    related_cool_time_skill_keys: tuple[int, ...]
    # None on the layouts that end before it.
    need_buff_module_type: int | None

    @property
    def skill_no(self) -> int:
        return split_skill_key(self.skill_key)[0]

    @property
    def level(self) -> int:
        return split_skill_key(self.skill_key)[1]

    @property
    def contents_group_keys(self) -> tuple[int | None, ...]:
        """The decoded `contents_group_hashes`; None for a hash no 16-bit key gives."""
        return tuple(contents_group_key(stored_hash) for stored_hash in self.contents_group_hashes)


def _list(reader: RecordReader, count_fmt: struct.Struct, item_code: str) -> tuple[int, ...]:
    (count,) = reader.unpack(count_fmt)
    return reader.unpack(struct.Struct(f"<{count}{item_code}"))


def _parse_record(data: bytes, row: PabrOffsetRow, layout: SkillSimplyLayout) -> SkillSimplyRecord:
    """Walk one record. Raises ValueError when it does not end at its index size."""
    label = f"skill simply 0x{row.entry_id:08X}"
    reader = RecordReader(data, row.offset, row.offset + row.size, label)
    key, _level_1_key, kind, branch = reader.unpack(_HEAD)
    if key != row.entry_id:
        raise ValueError(f"record at 0x{row.offset:X} holds key 0x{key:08X}, index says 0x{row.entry_id:08X}")

    contents_group_hashes = _list(reader, _U32, "I")
    is_auto_learn_skill_by_level, need_level, previous_rank_no = reader.unpack(_RANK)
    next_rank_keys = _list(reader, _U32, "I")
    require_equip_type, is_weapon, is_sub_weapon, equip_slot, skill_owner_type, has_awakening_abilities = (
        reader.unpack(_EQUIP)
    )
    first_rank_key, is_fusion, condition, can_quick_slot, max_level, class_mask = reader.unpack(_CLASS)
    need_skill_no_1, need_skill_no_2, need_skill_point = reader.unpack(_NEEDS)
    exclusive_skill_nos = _list(reader, _U64, "H")
    (is_attack_skill,) = reader.unpack(_ATTACK)
    is_except_cool_time = bool(reader.unpack(_U8)[0]) if layout.has_is_except_cool_time else None
    related_cool_time_skill_keys = _list(reader, _U32, "I") if layout.has_related_cool_time_skill_keys else ()
    need_buff_module_type = reader.unpack(_U8)[0] if layout.has_need_buff_module_type else None
    if not reader.at_end():
        raise ValueError(f"{label} ends {reader.remaining()} bytes before its index size")

    return SkillSimplyRecord(
        skill_key=key,
        kind=kind,
        branch=branch,
        contents_group_hashes=contents_group_hashes,
        is_auto_learn_skill_by_level=bool(is_auto_learn_skill_by_level),
        need_level=need_level,
        previous_rank_no=previous_rank_no,
        next_rank_keys=next_rank_keys,
        require_equip_type=require_equip_type,
        is_weapon=bool(is_weapon),
        is_sub_weapon=bool(is_sub_weapon),
        equip_slot=equip_slot,
        skill_owner_type=skill_owner_type,
        has_awakening_abilities=bool(has_awakening_abilities),
        first_rank_key=first_rank_key,
        is_fusion=bool(is_fusion),
        condition=bool(condition),
        can_quick_slot=bool(can_quick_slot),
        max_level=max_level,
        class_mask=class_mask,
        # Zero means no required skill.
        need_skill_nos=tuple(no for no in (need_skill_no_1, need_skill_no_2) if no),
        need_skill_point=need_skill_point,
        exclusive_skill_nos=exclusive_skill_nos,
        is_attack_skill=bool(is_attack_skill),
        is_except_cool_time=is_except_cool_time,
        related_cool_time_skill_keys=related_cool_time_skill_keys,
        need_buff_module_type=need_buff_module_type,
    )


def parse_skillsimply_offset_rows(offset_data: bytes) -> list[PabrOffsetRow]:
    """`skillsimplyoffset.dbss`: a u32 count, then u32 key, offset and size rows."""
    return parse_bare_u32_offset_rows(offset_data)


def parse_skillsimply_records(data: bytes, offset_data: bytes) -> list[SkillSimplyRecord]:
    """One record per index row, in index order, read with the first layout
    (in client order) under which every record ends exactly at its index size.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    rows = parse_skillsimply_offset_rows(offset_data)
    return parse_with_layouts(
        LAYOUTS, "skillsimply.dbss", lambda layout: [_parse_record(data, row, layout) for row in rows]
    )
