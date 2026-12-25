"""shadowarenaattendance.bss preview handler: the Shadow Arena attendance event and its daily rewards."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e, html_list_cell
from _common.item_key import item_count_text
from _common.row_table import RowTableHandler
from _common.utc_time import utc_text
from .parser import FILE_NAME, KEY_FIELD, parse_shadowarenaattendance_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
_LIST_SEPARATOR = ", "


def _reward_text(reward: dict) -> str:
    """`1: Silver x1,000`: the day, then the item and its count."""
    return f'{reward["day"]}: {item_count_text(reward["item_key"], reward["item_count"])}'


class ShadowArenaAttendanceBssHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["attendanceKey"], "num", sort_key=KEY_FIELD),
            Column(labels["name"], sort_key="title_kr"),
            Column(labels["eventPeriod"], sort_key="event_period_kr"),
            Column(labels["startDate"], sort_key="start_date"),
            Column(labels["attendanceEndDate"], sort_key="attendance_end_date"),
            # A list column: it would only sort by its string form.
            Column(labels["rewards"]),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return [
            {**record, "rewards_text": _LIST_SEPARATOR.join(_reward_text(reward) for reward in record["rewards"])}
            for record in parse_shadowarenaattendance_records(data)
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record[KEY_FIELD]),
            e(record["title_kr"] or _EMPTY),
            e(record["event_period_kr"] or _EMPTY),
            e(f'{utc_text(record["start_date"])} UTC'),
            e(f'{utc_text(record["attendance_end_date"])} UTC'),
            html_list_cell([e(_reward_text(reward)) for reward in record["rewards"]], separator="<br>") or _EMPTY,
        ]
