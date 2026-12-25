"""familyskill.dbss preview handler: the levels of the four family skills."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e, sprite_icon_cell
from _common.lang import load_handler_strings
from _common.offset_table import OffsetTableHandler, keyed_offset_handler
from _common.pabr_offset import parse_pabr_u32_offset_rows
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, KEY_FIELD, parse_familyskill_records
from .text import family_skill_description, family_skill_name, module_value_text


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"


def family_skill_offset_handler() -> OffsetTableHandler:
    return keyed_offset_handler(_LANG_DIR, parse_pabr_u32_offset_rows, KEY_FIELD, "familySkillKey")


class FamilySkillHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["familySkillKey"], "num", sort_key=KEY_FIELD),
            Column(labels["icon"], sort_key="icon_path"),
            Column(labels["name"], sort_key="name"),
            Column(labels["description"], sort_key="description"),
            Column(labels["level"], "num", sort_key="level"),
            Column(labels["effect"], sort_key="module_name"),
            Column(labels["effectValue"], "num", sort_key="module_param"),
            Column(labels["needPoint"], "num", sort_key="need_point"),
            Column(labels["limitGrade"], "num", sort_key="limit_grade"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        modules = load_handler_strings(self.lang, _LANG_DIR)["modules"]
        return [
            {
                **record,
                "name": family_skill_name(record[KEY_FIELD], record["name_kr"]),
                "description": family_skill_description(record[KEY_FIELD], record["description_kr"]),
                "module_name": modules.get(str(record["module_no"]), str(record["module_no"])),
            }
            for record in parse_familyskill_records(data)
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record[KEY_FIELD]),
            sprite_icon_cell(record["icon_path"], record["background_uv"]),
            e(record["name"] or _EMPTY),
            e(record["description"] or _EMPTY),
            # Stored from 0, shown as the names count it ("Lv. 1").
            e(record["level"] + 1),
            e(record["module_name"]),
            e(module_value_text(record["module_no"], record["module_param"])),
            e(record["need_point"]),
            e(record["limit_grade"]),
        ]
