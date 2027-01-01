"""`regionclientdata*.xml` preview handler: one row per NPC spawn; the Text tab shows the XML."""

from __future__ import annotations

from collections.abc import Mapping
from functools import cache
from pathlib import Path

from bdo_models import PazEntry
from bdo_preview import TextHandler

from _common.character import character_name
from _common.html import Column, e, flag_cell
from _common.row_table import RowTableHandler
from _common.town import town_name
from .parser import parse_regionclientdata

_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
_TEXT_VIEW = TextHandler()


class RegionClientDataHandler(RowTableHandler):
    file_name = "regionclientdata"
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["regionKey"], "num", sort_key="region_key"),
            Column(labels["region"], sort_key="region"),
            Column(labels["characterId"], "num", sort_key="character_id"),
            Column(labels["name"], sort_key="name"),
            Column(labels["dialogIndex"], "num", sort_key="dialog_index"),
            Column("X", "num", sort_key="x"),
            Column("Y", "num", sort_key="y"),
            Column("Z", "num", sort_key="z"),
            Column(labels["spawnHours"], sort_key="spawn_start_hour"),
            Column(labels["hardcore"], sort_key="is_hardcore_npc"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        # 130,000 spawns share about 4,500 characters and 1,300 regions.
        region_name, name_of = cache(town_name), cache(character_name)
        return [
            {**record, "region": region_name(record["region_key"]), "name": name_of(record["character_id"])}
            for record in parse_regionclientdata(data)
        ]

    def render_text(self, data: bytes, entry: PazEntry, companions: dict[str, bytes]) -> str:
        return _TEXT_VIEW.render(data, entry, companions)

    def cells(self, record: dict) -> list[str]:
        return [
            e(record["region_key"]),
            e(record["region"] or _EMPTY),
            e(record["character_id"]),
            e(record["name"] or _EMPTY),
            e(record["dialog_index"]),
            *(e(f"{record[axis]:.0f}") for axis in ("x", "y", "z")),
            _hours_cell(record),
            flag_cell(record["is_hardcore_npc"]),
        ]


def _hours_cell(record: dict) -> str:
    start, end = record["spawn_start_hour"], record["spawn_end_hour"]
    return _EMPTY if start is None or end is None else e(f"{start:02d}:00 - {end:02d}:00")
