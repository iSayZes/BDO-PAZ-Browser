"""shadowarenacompass.dbss preview handler: the compass icon of each Shadow Arena character."""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.character import character_name
from _common.html import Column, e, icon_cell
from _common.offset_table import OffsetTableHandler, keyed_offset_handler
from _common.pabr_offset import parse_bare_offset_rows
from _common.row_table import RowTableHandler
from _common.ui_texture import ui_texture_path
from .parser import FILE_NAME, KEY_FIELD, parse_shadowarenacompass_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"


def shadow_arena_compass_offset_handler() -> OffsetTableHandler:
    return keyed_offset_handler(_LANG_DIR, parse_bare_offset_rows, KEY_FIELD, "characterId")


class ShadowArenaCompassHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["characterId"], "num", sort_key=KEY_FIELD),
            Column(labels["character"], sort_key="character_name"),
            Column(labels["icon"], sort_key="icon_path"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return [
            {**record, "character_name": character_name(record[KEY_FIELD])}
            for record in parse_shadowarenacompass_records(data)
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record[KEY_FIELD]),
            e(record["character_name"] or _EMPTY),
            icon_cell(ui_texture_path(record["icon_path"])),
        ]
