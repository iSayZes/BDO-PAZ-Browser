"""workertradeevent.bss preview handler: the road events of a worker trade company.

The Effect column (`effect.py`) reads the values by event type.
"""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e
from _common.lang import load_handler_strings
from _common.rate import rate_percent
from _common.row_table import RowTableHandler
from .effect import effect_text
from .parser import FILE_NAME, KEY_FIELD, parse_workertradeevent_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"


class WorkerTradeEventBssHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["eventKey"], "num", sort_key=KEY_FIELD),
            Column(labels["eventType"], sort_key="event_type"),
            Column(labels["eventRate"], "num", sort_key="event_rate"),
            Column(labels["effect"], sort_key="event_value_1"),
            Column(labels["description"], sort_key="description_kr"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        type_names = load_handler_strings(self.lang, _LANG_DIR)["eventTypes"]
        return [
            {
                **record,
                "event_type_name": type_names.get(str(record["event_type"]), str(record["event_type"])),
                "effect": effect_text(record),
            }
            for record in parse_workertradeevent_records(data)
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record[KEY_FIELD]),
            e(record["event_type_name"]),
            e(rate_percent(record["event_rate"])),
            e(record["effect"]),
            e(record["description_kr"] or _EMPTY),
        ]
