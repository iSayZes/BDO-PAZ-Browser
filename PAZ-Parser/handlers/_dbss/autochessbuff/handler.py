"""autochessbuff.dbss preview handler: the team effects of the auto chess minigame."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e
from _common.offset_table import OffsetTableHandler, keyed_offset_handler
from _common.pabr_offset import parse_bare_u32_offset_rows
from _common.row_table import RowTableHandler
from _common.skill import skill_name
from _common.skill_cells import skill_list_cell
from .parser import FILE_NAME, KEY_FIELD, parse_autochessbuff_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"


def auto_chess_buff_offset_handler() -> OffsetTableHandler:
    return keyed_offset_handler(_LANG_DIR, parse_bare_u32_offset_rows, KEY_FIELD, "index")


class AutoChessBuffHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["index"], "num", sort_key=KEY_FIELD),
            Column(labels["effect"], sort_key="effect_name_kr"),
            Column(labels["description"], sort_key="description_kr"),
            Column(labels["condition"], sort_key="condition"),
            Column(labels["skill"], sort_key="skill_name"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return [
            {**record, "skill_name": skill_name(record["skill_no"])}
            for record in parse_autochessbuff_records(data)
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record[KEY_FIELD]),
            e(record["effect_name_kr"] or _EMPTY),
            e(record["description_kr"] or _EMPTY),
            e(record["condition"] or _EMPTY),
            skill_list_cell([record["skill_no"]], 1),
        ]
