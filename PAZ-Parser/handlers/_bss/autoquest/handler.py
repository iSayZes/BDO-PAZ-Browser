"""autoquest.bss preview handler: the quests of the auto quest table and their type."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e, icon_cell
from _common.icon_index import IconKind, icon_path
from _common.pa_text import pa_cell, pa_fields
from _common.quest.quest import pack_quest_id, quest_title_tagged
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, parse_autoquest_records


_LANG_DIR = Path(__file__).parent / "lang"


class AutoQuestBssHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["mainId"], "num", sort_key="quest_chain_id"),
            Column(labels["subId"], "num", sort_key="quest_id"),
            Column(labels["icon"], sort_key="icon_path"),
            Column(labels["title"], sort_key="title"),
            Column(labels["type"], "num", sort_key="type"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return [
            {
                **record,
                **pa_fields("title", quest_title_tagged(record["quest_chain_id"], record["quest_id"])),
                "icon_path": icon_path(IconKind.QUEST, pack_quest_id(record["quest_chain_id"], record["quest_id"])),
            }
            for record in parse_autoquest_records(data)
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record["quest_chain_id"]),
            e(record["quest_id"]),
            icon_cell(record["icon_path"]),
            pa_cell(record, "title"),
            e(record["type"]),
        ]
