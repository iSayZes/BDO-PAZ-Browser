"""familyskillcommon.bss preview handler: the settings and lists of the family skills in one table.

The file holds one set of values and three kinds of lists. Each becomes rows
of the same shape (`section`, `key`, `value`, `text`), so the tab search and
the CSV export cover the whole file.
"""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e
from _common.lang import load_handler_strings
from _common.pa_text import pa_cell, pa_fields
from _common.row_table import RowTableHandler
from _dbss.familyskill.text import common_description_tagged, family_skill_name
from .parser import FILE_NAME, FamilySkillCommonFile, parse_familyskillcommon_file


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
_LIST_SEPARATOR = ", "


def _row(section: str, key: int | None, value: int | None, text: str = "") -> dict:
    return {"section": section, "key": key, "value": value, **pa_fields("text", text)}


def _skill_line_text(keys: list[int]) -> str:
    return _LIST_SEPARATOR.join(f"{key} {family_skill_name(key)}".strip() for key in keys)


def section_rows(parsed: FamilySkillCommonFile) -> list[dict]:
    """The file as rows, in file order. Each `section` is the doc's field name."""
    return [
        _row("max_skill_point", None, parsed.max_skill_point, common_description_tagged(parsed.description_kr)),
        *(_row("level_grades", row["level"], row["grade_point"]) for row in parsed.level_grades),
        *(_row("experiences", row["total_point"], row["require_experience"]) for row in parsed.experiences),
        *(_row("skill_lines", index, None, _skill_line_text(keys)) for index, keys in enumerate(parsed.skill_lines)),
    ]


class FamilySkillCommonBssHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["section"], sort_key="section"),
            Column(labels["key"], "num", sort_key="key"),
            Column(labels["value"], "num", sort_key="value"),
            Column(labels["text"], sort_key="text"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        sections = load_handler_strings(self.lang, _LANG_DIR)["sections"]
        return [
            {**row, "section_name": sections[row["section"]]}
            for row in section_rows(parse_familyskillcommon_file(data))
        ]

    def cells(self, record: dict) -> list[str]:
        key, value = record["key"], record["value"]
        return [
            e(record["section_name"]),
            _EMPTY if key is None else e(key),
            _EMPTY if value is None else e(f"{value:,}"),
            pa_cell(record, "text"),
        ]
