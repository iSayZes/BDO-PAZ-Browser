"""simplecommandtooltip.dbss preview handler: the simple command text of each skill."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e
from _common.offset_table import OffsetTableHandler, keyed_offset_handler
from _common.pa_text import pa_fields, pa_line_cell
from _common.pabr_offset import parse_bare_u32_offset_rows
from _common.row_table import RowTableHandler
from _common.skill import skill_name, split_skill_key
from _common.skill_cells import skill_link
from .parser import FILE_NAME, KEY_FIELD, parse_simplecommandtooltip_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"


def simple_command_tooltip_offset_handler() -> OffsetTableHandler:
    return keyed_offset_handler(_LANG_DIR, parse_bare_u32_offset_rows, KEY_FIELD, "skillKey")


def _with_skill(record: dict) -> dict:
    """The row plus the skill its key names and its text as `pa_fields`."""
    skill_no, level = split_skill_key(record[KEY_FIELD])
    return {
        **record,
        "skill_no": skill_no,
        "level": level,
        "skill_name": skill_name(skill_no),
        **pa_fields("command", record["command_kr"]),
    }


class SimpleCommandTooltipHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["skillNo"], "num", sort_key="skill_no"),
            Column(labels["level"], "num", sort_key="level"),
            Column(labels["skill"], sort_key="skill_name"),
            Column(labels["command"], sort_key="command"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return [_with_skill(record) for record in parse_simplecommandtooltip_records(data)]

    def cells(self, record: dict) -> list[str]:
        name = record["skill_name"]
        return [
            e(record["skill_no"]),
            e(record["level"]),
            skill_link(record["skill_no"], name) if name else _EMPTY,
            pa_line_cell(record, "command"),
        ]
