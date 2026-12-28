"""`familyskillcommon.bss`: the point cap, the experience steps and the skill lines of the family skills.

    PABR | u32 max_skill_point | u32 description_ref | u32 max_skill_level
    | u32 count | count x (u32 level, u32 grade_point)
    | u32 count | count x (u32 total_point, i64 require_experience)
    | 4 x skill line (u32 count | count x u32 family_skill_key)
    | string table | u32 table_start | u32 0

Layout 1 in docs/file-formats/bss/familyskillcommon_bss.md.
"""

from __future__ import annotations

import struct
from typing import NamedTuple

from _common.counted_rows import read_counted_structs, read_counted_u32s
from _common.pabr_strings import check_rows_end, checked_string_table_start, read_string_table, string_at
from _common.record_reader import RecordReader


FILE_NAME = "familyskillcommon.bss"
SKILL_LINE_COUNT = 4

_VALUES_START = 0x04
_HEAD = struct.Struct("<III")
_LEVEL_GRADE = struct.Struct("<II")
_EXPERIENCE = struct.Struct("<Iq")


class FamilySkillCommonFile(NamedTuple):
    max_skill_point: int
    description_kr: str
    max_skill_level: int
    # {level, grade_point}: the points a character level adds to the cap.
    level_grades: list[dict]
    # {total_point, require_experience}: the EXP from this many points to the next.
    experiences: list[dict]
    # The family skill keys of each skill, lowest level first.
    skill_lines: list[list[int]]


def parse_familyskillcommon_file(data: bytes) -> FamilySkillCommonFile:
    """The settings and the lists after them.

    Raises ValueError on a bad magic or trailer, when a count runs past the
    string table, or when the lists do not end where it starts.
    """
    end = checked_string_table_start(data, FILE_NAME)
    reader = RecordReader(data, _VALUES_START, end, FILE_NAME)
    max_skill_point, description_ref, max_skill_level = reader.unpack(_HEAD)
    parsed = FamilySkillCommonFile(
        max_skill_point=max_skill_point,
        description_kr=string_at(read_string_table(data), description_ref),
        max_skill_level=max_skill_level,
        level_grades=read_counted_structs(reader, _LEVEL_GRADE, ("level", "grade_point"), f"{FILE_NAME} level"),
        experiences=read_counted_structs(
            reader, _EXPERIENCE, ("total_point", "require_experience"), f"{FILE_NAME} experience"
        ),
        skill_lines=[read_counted_u32s(reader, f"{FILE_NAME} skill line") for _ in range(SKILL_LINE_COUNT)],
    )
    check_rows_end(data, reader.pos, f"{FILE_NAME} lists")
    return parsed
