"""charactertrigger.bss preview handler: one row per trigger object character."""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from bdo_models import PazEntry

from _common.character import character_name
from _common.character_link import (
    character_key_cell,
    character_row_ids,
    characterstatic_offset_companion,
    has_character_row,
)
from _common.html import Column, e, flag_cell
from _common.lang import load_handler_strings
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, KEY_FIELD, parse_charactertrigger_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"


def _flag_or_empty(value: int | None) -> str:
    """A yes/no cell, or the empty mark for a Layout 1 row, which has no flag."""
    return _EMPTY if value is None else flag_cell(bool(value))


class CharacterTriggerBssHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def companions(self, entry: PazEntry) -> list[str]:
        return [characterstatic_offset_companion(entry.internal_path)]

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["characterKey"], "num", sort_key=KEY_FIELD),
            Column(labels["name"], sort_key="name"),
            Column(labels["triggerType"], sort_key="trigger_type_name"),
            Column(labels["script"], sort_key="trigger_script_class_name"),
            Column(labels["keptFar"], sort_key="not_delete_far_from_self"),
        ]

    def _type_name(self, trigger_type: int) -> str:
        """The trigger type's name in the UI language, else the number."""
        names = load_handler_strings(self.lang, _LANG_DIR)["types"]
        return names.get(str(trigger_type), str(trigger_type))

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        row_ids = character_row_ids(companions)
        return [
            {
                **record,
                "name": character_name(record[KEY_FIELD]),
                "has_character_row": has_character_row(row_ids, record[KEY_FIELD]),
                "trigger_type_name": self._type_name(record["trigger_type"]),
            }
            for record in parse_charactertrigger_records(data)
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            character_key_cell(record[KEY_FIELD], record["has_character_row"]),
            e(record["name"]) if record["name"] else _EMPTY,
            e(record["trigger_type_name"]),
            e(record["trigger_script_class_name"]) if record["trigger_script_class_name"] else _EMPTY,
            _flag_or_empty(record["not_delete_far_from_self"]),
        ]
