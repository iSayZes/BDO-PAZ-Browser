"""sessionleveloption.bss preview handler: the Shadow Arena session levels, solo and duo."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e
from _common.rate import rate_percent
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, LEVEL_FIELD, parse_sessionleveloption_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
_RATE_FIELDS = frozenset({"add_rank_point_rate", "add_rank_point_rate_duo", "enter_rate"})
# The columns after the session level: record field -> label key.
_FIELDS = {
    "add_rank_point_rate": "rankPointRate",
    "enter_rate": "enterRate",
    "enter_ratio": "enterRatio",
    "min_user_count": "minPlayers",
    "add_rank_point_rate_duo": "rankPointRateDuo",
    "enter_ratio_duo": "enterRatioDuo",
    "min_user_count_duo": "minPlayersDuo",
}


def _text(record: dict, field: str) -> str:
    value = record.get(field)
    if value is None:
        return _EMPTY
    return rate_percent(value) if field in _RATE_FIELDS else str(value)


class SessionLevelOptionBssHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["sessionLevel"], "num", sort_key=LEVEL_FIELD),
            *(Column(labels[label], "num", sort_key=field) for field, label in _FIELDS.items()),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return parse_sessionleveloption_records(data)

    def cells(self, record: dict) -> list[str]:
        return [e(record[LEVEL_FIELD]), *(e(_text(record, field)) for field in _FIELDS)]
