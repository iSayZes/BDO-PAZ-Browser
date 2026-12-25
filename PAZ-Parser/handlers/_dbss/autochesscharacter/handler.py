"""autochesscharacter.dbss preview handler: the auto chess characters and their stats per grade."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from bdo_models import PazEntry

from _common.binary import whole_float
from _common.character import character_name
from _common.character_link import (
    character_key_cell,
    character_row_ids,
    characterstatic_offset_companion,
    has_character_row,
)
from _common.html import Column, e
from _common.offset_table import OffsetColumn, OffsetTableHandler, offset_column, size_column
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, parse_autochesscharacter_records, parse_autochesscharacteroffset_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
_KEY_FIELD = "character_index"
# The number columns after the name: record field -> label key.
_NUMBER_FIELDS = {
    "grade": "grade",
    "class_type": "classType",
    "add_hp": "hp",
    "lvup_add_min_hp": "hpPerLevelMin",
    "lvup_add_max_hp": "hpPerLevelMax",
    "add_dd": "ap",
    "lvup_add_min_dd": "apPerLevelMin",
    "lvup_add_max_dd": "apPerLevelMax",
    "add_pv": "dp",
    "lvup_add_min_pv": "dpPerLevelMin",
    "lvup_add_max_pv": "dpPerLevelMax",
}


def auto_chess_character_offset_handler() -> OffsetTableHandler:
    return OffsetTableHandler(
        _LANG_DIR,
        [
            OffsetColumn(_KEY_FIELD, "characterId"),
            OffsetColumn("grade", "grade"),
            offset_column("offset", "dataOffset"),
            size_column("size", "size"),
        ],
        parse_autochesscharacteroffset_records,
    )


class AutoChessCharacterHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def companions(self, entry: PazEntry) -> list[str]:
        return [characterstatic_offset_companion(entry.internal_path)]

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["characterId"], "num", sort_key=_KEY_FIELD),
            Column(labels["character"], sort_key="name"),
            *(Column(labels[label], "num", sort_key=field) for field, label in _NUMBER_FIELDS.items()),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        row_ids = character_row_ids(companions)
        return [
            {
                **record,
                "name": character_name(record[_KEY_FIELD]),
                "has_character_row": has_character_row(row_ids, record[_KEY_FIELD]),
            }
            for record in parse_autochesscharacter_records(data)
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            character_key_cell(record[_KEY_FIELD], record["has_character_row"]),
            e(record["name"] or _EMPTY),
            *(e(whole_float(record[field])) for field in _NUMBER_FIELDS),
        ]
