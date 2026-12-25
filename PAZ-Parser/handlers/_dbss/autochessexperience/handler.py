"""autochessexperience.dbss preview handler: the experience each auto chess level needs."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e
from _common.offset_table import OffsetTableHandler, keyed_offset_handler
from _common.pabr_offset import parse_bare_u32_offset_rows
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, KEY_FIELD, parse_autochessexperience_records


_LANG_DIR = Path(__file__).parent / "lang"


def auto_chess_experience_offset_handler() -> OffsetTableHandler:
    return keyed_offset_handler(_LANG_DIR, parse_bare_u32_offset_rows, KEY_FIELD, "level")


class AutoChessExperienceHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["level"], "num", sort_key=KEY_FIELD),
            Column(labels["requiredExp"], "num", sort_key="need_exp"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return parse_autochessexperience_records(data)

    def cells(self, record: dict) -> list[str]:
        return [e(record[KEY_FIELD]), e(f"{record['need_exp']:,}")]
