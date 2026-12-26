"""instancedungeonskillstatic.dbss preview handler: the quick slot description of each instance dungeon skill."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from bdo_models import PazEntry

from _bss.publicskill.skill_rows import SKILL_FIELD, SKILL_NO_FIELD, skill_key_fields, skill_name_cell, skill_no_cell
from _common.html import Column
from _common.inline_text import decode_inline_text
from _common.loc import loc_tagged, resolve_text_binds
from _common.offset_table import OffsetColumn, OffsetTableHandler, offset_column, offset_records, size_column
from _common.pa_text import pa_cell, pa_fields
from _common.pabr_offset import parse_bare_u32_offset_rows
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, KEY_FIELD, OFFSET_FILE, parse_instancedungeonskillstatic_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
# LOC type 65, `str_id1` = skill number: the description in the user's language.
LOC_QUICK_SLOT_DESCRIPTION = 65


def instance_dungeon_skill_static_offset_handler() -> OffsetTableHandler:
    return OffsetTableHandler(
        _LANG_DIR,
        [
            OffsetColumn(KEY_FIELD, "skillKey"),
            offset_column("offset", "dataOffset"),
            size_column("size", "size"),
        ],
        offset_records(parse_bare_u32_offset_rows, KEY_FIELD),
    )


def _with_display_fields(record: dict) -> dict:
    """`record` with its skill number, level, name and description; a record without a key has only the Korean text."""
    skill_key = record[KEY_FIELD]
    skill = skill_key_fields(skill_key) if skill_key is not None else {
        SKILL_NO_FIELD: None, "skill_level": None, **pa_fields(SKILL_FIELD, ""),
    }
    tagged = loc_tagged(LOC_QUICK_SLOT_DESCRIPTION, skill[SKILL_NO_FIELD]) if skill_key is not None else ""
    korean = resolve_text_binds(decode_inline_text(record["description_kr"]))
    return {**record, **skill, **pa_fields("description", tagged or korean)}


class InstanceDungeonSkillStaticHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def companions(self, entry: PazEntry) -> list[str]:
        folder = entry.internal_path.rsplit("/", 1)[0]
        return [f"{folder}/{OFFSET_FILE}"]

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["skillNo"], "num", sort_key=SKILL_NO_FIELD),
            Column(labels["skill"], sort_key=SKILL_FIELD),
            Column(labels["description"], sort_key="description"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        rows = parse_instancedungeonskillstatic_records(data, companions.get(OFFSET_FILE))
        return [_with_display_fields(row) for row in rows]

    def cells(self, record: dict) -> list[str]:
        has_skill = record[SKILL_NO_FIELD] is not None
        return [
            skill_no_cell(record) if has_skill else _EMPTY,
            skill_name_cell(record) if has_skill else _EMPTY,
            pa_cell(record, "description"),
        ]
