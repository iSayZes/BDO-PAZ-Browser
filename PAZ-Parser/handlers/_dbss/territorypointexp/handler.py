"""explorepointexperience.dbss and supportpointexperience.dbss preview handlers: one row per territory."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e, html_list_cell
from _common.item_key import item_key_text
from _common.lang import load_handler_strings
from _common.loc import loc_text
from _common.offset_table import OffsetTableHandler, keyed_offset_handler
from _common.row_table import RowTableHandler
from .parser import (
    EXP_FIELD,
    EXPLORE_POINT,
    ITEM_FIELD,
    KEY_FIELD,
    SUPPORT_POINT,
    PointExpTable,
    parse_point_exp_offset_rows,
    parse_point_exp_records,
)


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
_LEVEL_SEPARATOR = "; "
# The territory names of each table, keyed by territory key: LOC keeps the texts
# of both after the client dropped the files.
_NAME_LOC_TYPES = {EXPLORE_POINT.file_name: 4, SUPPORT_POINT.file_name: 14}
_LEVELS_LABELS = {EXPLORE_POINT.file_name: "exploreLevels", SUPPORT_POINT.file_name: "supportLevels"}


def territory_point_exp_offset_handler() -> OffsetTableHandler:
    return keyed_offset_handler(_LANG_DIR, parse_point_exp_offset_rows, KEY_FIELD, "territoryKey")


class TerritoryPointExpHandler(RowTableHandler):
    lang_dir = _LANG_DIR

    def __init__(self, table: PointExpTable) -> None:
        self._table = table
        self.file_name = table.file_name

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["territoryKey"], "num", sort_key=KEY_FIELD),
            Column(labels["territory"], sort_key="territory"),
            # A list column: it would only sort by its string form.
            Column(labels[_LEVELS_LABELS[self.file_name]]),
        ]

    def _level_text(self, level: dict) -> str:
        """`50: 250 EXP`, with the item of a client that stores one."""
        text = load_handler_strings(self.lang, _LANG_DIR)["cells"]["level"].format(
            points=level[self._table.points_field], exp=f"{level[EXP_FIELD]:,}"
        )
        return f"{text}, {item_key_text(level[ITEM_FIELD])}" if level[ITEM_FIELD] else text

    def _level_texts(self, levels: list[dict]) -> list[str]:
        """Every level the table fills in: most territories stop after the second."""
        return [self._level_text(level) for level in levels if level[self._table.points_field] or level[EXP_FIELD]]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        loc_type = _NAME_LOC_TYPES[self.file_name]
        return [
            {
                **record,
                "territory": loc_text(loc_type, record[KEY_FIELD]) or record["territory_name"],
                "levels_text": _LEVEL_SEPARATOR.join(self._level_texts(record["levels"])),
            }
            for record in parse_point_exp_records(data, self._table)
        ]

    def cells(self, record: dict) -> list[str]:
        levels = [e(text) for text in self._level_texts(record["levels"])]
        return [
            e(record[KEY_FIELD]),
            e(record["territory"] or _EMPTY),
            html_list_cell(levels, separator="<br>") or _EMPTY,
        ]
