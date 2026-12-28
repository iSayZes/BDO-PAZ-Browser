"""instancefieldcommonlimitentertime.bss preview handler: the entries of each game service."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, GAME_SERVICE_TYPES, parse_instancefieldcommonlimitentertime_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
# What an empty cell of the source sheet compiles to.
_NO_HOURS = [0, 0]


def _hours_text(hours: list[int]) -> str:
    return _EMPTY if hours == _NO_HOURS else f"{hours[0]}-{hours[1]}"


class InstanceFieldCommonLimitEnterTimeHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["serviceType"], "num", sort_key="service_type"),
            Column(labels["service"], sort_key="service_name"),
            Column(labels["instanceType"], "num", sort_key="instance_type"),
            Column(labels["instanceMapKey"], "num", sort_key="instance_map_key"),
            Column(labels["nationType"], "num", sort_key="nation_type"),
            Column(labels["openTimes"], sort_key="open_times"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return [
            {**record, "service_name": GAME_SERVICE_TYPES.get(record["service_type"], "")}
            for record in parse_instancefieldcommonlimitentertime_records(data)
        ]

    def cells(self, record: dict) -> list[str]:
        map_key = record["instance_map_key"]
        return [
            e(record["service_type"]),
            e(record["service_name"] or _EMPTY),
            e(record["instance_type"]),
            _EMPTY if map_key is None else e(map_key),
            e(record["nation_type"]),
            e(", ".join(_hours_text(hours) for hours in record["open_times"])),
        ]
