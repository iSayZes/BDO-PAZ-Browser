"""entercondition.bss preview handler: the conditions of each level."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e, text_list_cell
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, parse_entercondition


_LANG_DIR = Path(__file__).parent / "lang"
_SCRIPT_PREVIEW_COUNT = 4


def _script_calls(record: dict) -> list[str]:
    """Each condition call of the level: `checkBattleStatCompare(0,>=,350)`."""
    return [
        call.strip()
        for condition in record["conditions"]
        for call in condition["script"].split(";")
        if call.strip()
    ]


class EnterConditionHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["group"], "num", sort_key="group"),
            Column(labels["level"], "num", sort_key="level"),
            Column(labels["conditionKeys"], sort_key="condition_keys"),
            Column(labels["conditions"], sort_key="condition_calls"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return [{**record, "condition_calls": _script_calls(record)} for record in parse_entercondition(data)]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record["group"]),
            e(record["level"]),
            e(", ".join(map(str, record["condition_keys"]))),
            text_list_cell(record["condition_calls"], _SCRIPT_PREVIEW_COUNT),
        ]
