"""The five documented Skill Record layouts read back from a small built file and its offset file."""

from __future__ import annotations

import struct
from dataclasses import astuple, dataclass

import pytest

from bdo_preview import set_handler_client
from .parser import SkillLearning, parse_skill_records


_KEY = 0x00020001  # skill 2, level 1
_NEXT_KEY = 0x00020002
_RELATED_KEY = 0x00030001
_COOLDOWN_MS = 12000
_BUFF_IDS = (356, 353)
_DESCRIPTION = "검술 수련"
_SCRIPT = "ALL_AP_UP(1);"
# Distinct values in every learning field, so a field read from the wrong bytes shows.
_LEARNING = SkillLearning(
    is_prompt_for_learning=1,
    need_skill_point=3,
    need_level=16,
    need_money_for_learning=5_000_000_000,
    need_item_key_for_learning=44195,
    need_item_count_for_learning=7,
    need_skill_level_1=1,
    need_skill_no_1=3328,
    need_skill_level_2=2,
    need_skill_no_2=3347,
)
_LEARNING_BLOCK = struct.Struct("<BHIQIQHHHH")


@dataclass(frozen=True)
class _Shape:
    """One layout as skill_dbss.md writes it."""

    # need_item_key to cooldown_ms: 21 bytes with a u32 reuse_group, 19 with a u16.
    use_rules_size: int
    buff_id_format: str
    has_special_weapon_hit_effects: bool
    # What follows target_search_angle and is_except_cool_time.
    end: bytes
    is_active_item_skill: bool | None


# is_active_item_skill, unknown_end.
_ACTIVE_ITEM_END = bytes([1, 0])
_SHAPES = {
    5: _Shape(21, "I", False, _ACTIVE_ITEM_END, True),
    4: _Shape(21, "H", False, _ACTIVE_ITEM_END, True),
    3: _Shape(19, "H", False, _ACTIVE_ITEM_END, True),
    2: _Shape(19, "H", True, _ACTIVE_ITEM_END, True),
    1: _Shape(19, "H", True, b"", None),
}


def _str16(text: str) -> bytes:
    return struct.pack("<Q", len(text)) + text.encode("utf-16-le")


def _str8(text: str) -> bytes:
    return struct.pack("<Q", len(text)) + text.encode("ascii")


def _key_list(*keys: int) -> bytes:
    return struct.pack(f"<I{len(keys)}I", len(keys), *keys)


def _record(shape: _Shape, key: int = _KEY, *, has_text_and_links: bool = True) -> bytes:
    description, script = (_DESCRIPTION, _SCRIPT) if has_text_and_links else ("", "")
    next_keys, related_keys = ((_NEXT_KEY,), (_RELATED_KEY,)) if has_text_and_links else ((), ())
    buff_slots = _BUFF_IDS + (0,) * (10 - len(_BUFF_IDS))
    return (
        struct.pack("<IIB", key, key, 0)
        + _str8("")
        + struct.pack("<I", 0)  # action_hash
        + _LEARNING_BLOCK.pack(*astuple(_LEARNING))
        + bytes(5)  # do_require_point_need, require_hp
        + struct.pack("<I", 0)  # resource_cost
        + bytes(5)  # require_sub_resource_point, sub_resource_type
        + struct.pack("<I", 0)  # stamina_cost
        + bytes(shape.use_rules_size)
        + struct.pack("<I", _COOLDOWN_MS)
        + struct.pack(f"<10{shape.buff_id_format}", *buff_slots)
        + _str16(description)
        + _str16(script)
        + bytes([0, has_text_and_links]) + bytes(34)  # has_party_buff is the second byte
        + _key_list(*next_keys)
        + struct.pack("<I", 0)
        + _key_list(*related_keys)
        + (_key_list() if shape.has_special_weapon_hit_effects else b"")
        + bytes(5)  # target_search_angle, is_except_cool_time
        + shape.end
    )


def _files(*records: tuple[int, bytes]) -> tuple[bytes, bytes]:
    """`skill.dbss` holding `records` (key, record) and its `skilloffset.dbss`."""
    data = bytearray(struct.pack("<I", len(records)))
    rows = bytearray()
    for key, record in records:
        data += struct.pack("<I", key)  # key_prefix
        rows += struct.pack("<III", key, len(data), len(record))
        data += record
    rows_end = 8 + len(rows)
    offset_data = b"PABR" + struct.pack("<I", len(records)) + bytes(rows) + struct.pack("<III", 0, rows_end, 0)
    return bytes(data), offset_data


@pytest.mark.parametrize("layout", sorted(_SHAPES))
def test_each_layout_reads_the_same_record(layout: int) -> None:
    (record,) = parse_skill_records(*_files((_KEY, _record(_SHAPES[layout]))))

    assert (record.skill_key, record.cooldown_ms, record.buff_ids) == (_KEY, _COOLDOWN_MS, _BUFF_IDS)
    assert (record.description_kr, record.script) == (_DESCRIPTION, _SCRIPT)
    assert (record.next_skill_keys, record.related_cool_time_skill_keys) == ((_NEXT_KEY,), (_RELATED_KEY,))
    assert record.learning == _LEARNING
    assert record.has_party_buff
    assert record.is_active_item_skill is _SHAPES[layout].is_active_item_skill


def test_need_skills_pairs_each_set_skill_with_its_level() -> None:
    assert _LEARNING.need_skills == ((3328, 1), (3347, 2))
    assert SkillLearning(0, 0, 0, 0, 0, 0, 0, 0, 1, 3347).need_skills == ((3347, 1),)


def test_a_bare_layout_1_record_also_walks_as_layout_4() -> None:
    """Why the whole file picks the layout: with no text and no linked skills
    Layout 4 reads the record to its end, 2 bytes off from the cooldown on."""
    (record,) = parse_skill_records(*_files((_KEY, _record(_SHAPES[1], has_text_and_links=False))))

    assert record.cooldown_ms != _COOLDOWN_MS


def test_the_whole_file_picks_the_layout() -> None:
    shape = _SHAPES[1]
    bare = _record(shape, has_text_and_links=False)
    data, offset_data = _files((_KEY, bare), (_NEXT_KEY, _record(shape, _NEXT_KEY)))

    first, _second = parse_skill_records(data, offset_data)

    assert (first.cooldown_ms, first.buff_ids) == (_COOLDOWN_MS, _BUFF_IDS)


def test_a_record_with_a_byte_too_many_names_where_each_layout_broke() -> None:
    data, offset_data = _files((_KEY, _record(_SHAPES[5]) + b"\x00"))

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 5: .*; Layout 4: .*; Layout 3: .*; Layout 2: .*; Layout 1: "):
        parse_skill_records(data, offset_data)


def test_the_layout_covering_the_client_is_tried_first() -> None:
    set_handler_client(1784)
    data, offset_data = _files((_KEY, bytes(16)))

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 1: .*; Layout 5: .*; Layout 4: "):
        parse_skill_records(data, offset_data)
