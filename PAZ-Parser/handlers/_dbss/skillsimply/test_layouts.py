"""The four documented record layouts read back from a small built file and its offset file."""

from __future__ import annotations

import struct

import pytest

from bdo_preview import set_handler_client
from .parser import parse_skillsimply_records


_KEY = 0x03350001  # skill 821, level 1
_RELATED_KEY = 0x00030001
_CLASS_MASK = 1 << 28
_STAFF = 6
_BUFF_MODULE = 179

# What follows is_attack_skill, as skillsimply_dbss.md writes each layout.
_EXCEPT_COOL_TIME = b"\x01"
_RELATED_KEYS = struct.pack("<II", 1, _RELATED_KEY)
_ENDS = {
    4: _EXCEPT_COOL_TIME + _RELATED_KEYS + bytes([_BUFF_MODULE]),
    3: _EXCEPT_COOL_TIME + _RELATED_KEYS,
    2: _RELATED_KEYS,
    1: b"",
}
_END_FIELDS = {
    4: (True, (_RELATED_KEY,), _BUFF_MODULE),
    3: (True, (_RELATED_KEY,), None),
    2: (None, (_RELATED_KEY,), None),
    1: (None, (), None),
}


def _record(end: bytes) -> bytes:
    return (
        struct.pack("<IIIBx", _KEY, _KEY, 1, 0)  # skill_key, level_1_key, kind, branch, opposite_branch
        + struct.pack("<II", 1, 0x6016CFF7)  # contents_group_hashes
        + struct.pack("<BIH", 1, 30, 820)  # is_auto_learn_skill_by_level, need_level, previous_rank_no
        + struct.pack("<I", 0)  # next_rank_keys
        + bytes([_STAFF, 1, 0, 1, 1, 2, 1, 0, 0])  # the equip type bytes
        + struct.pack("<IIB", 0, 0, 1)  # equipped_item_key, skill_owner_type, has_awakening_abilities
        + struct.pack("<IBBxBHQ", _KEY, 0, 0, 1, 1, _CLASS_MASK)
        + struct.pack("<HHHH8xH4x", 1, 820, 0, 0, 7)  # required skills, need_skill_point
        + struct.pack("<Q", 0)  # exclusive_skill_nos
        + struct.pack("<8xB", 1)  # is_attack_skill
        + end
    )


def _files(record: bytes) -> tuple[bytes, bytes]:
    """`skillsimply.dbss` holding one record and its `skillsimplyoffset.dbss`."""
    data = struct.pack("<II", 1, _KEY) + record
    return data, struct.pack("<IIII", 1, _KEY, 8, len(record))


@pytest.mark.parametrize("layout", sorted(_ENDS))
def test_each_layout_reads_the_same_record(layout: int) -> None:
    (record,) = parse_skillsimply_records(*_files(_record(_ENDS[layout])))

    assert (record.skill_key, record.need_level, record.previous_rank_no) == (_KEY, 30, 820)
    assert (record.require_equip_type, record.is_weapon, record.is_sub_weapon, record.equip_slot) == (
        _STAFF, True, False, 0,
    )
    assert (record.class_mask, record.need_skill_nos, record.need_skill_point) == (_CLASS_MASK, (820,), 7)
    assert record.has_awakening_abilities
    assert record.is_attack_skill
    assert (
        record.is_except_cool_time, record.related_cool_time_skill_keys, record.need_buff_module_type,
    ) == _END_FIELDS[layout]


def test_a_record_with_a_byte_too_many_names_where_each_layout_broke() -> None:
    data, offset_data = _files(_record(_ENDS[4]) + b"\x00")

    with pytest.raises(
        ValueError, match=r"fits no known layout \(Layout 4: .*; Layout 3: .*; Layout 2: .*; Layout 1: "
    ):
        parse_skillsimply_records(data, offset_data)


def test_the_layout_covering_the_client_is_tried_first() -> None:
    set_handler_client(1481)
    data, offset_data = _files(_record(_ENDS[4]) + b"\x00")

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 2: .*; Layout 4: .*; Layout 3: "):
        parse_skillsimply_records(data, offset_data)
