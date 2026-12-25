"""battletier.dbss preview handler: the Shadow Arena rank tiers."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e
from _common.offset_table import OffsetTableHandler, keyed_offset_handler
from _common.pabr_offset import parse_bare_u32_offset_rows
from _common.rate import rate_percent
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, KEY_FIELD, parse_battletier_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
# The columns after the tier: record field -> label key.
_NUMBER_FIELDS = {"rank_upgrade_default_point": "upgradePoints", "rank_minus_point": "minusPoints"}
_RATIO_FIELDS = {"rank_ratio_min": "ratioMin", "rank_ratio_max": "ratioMax"}
_TEXT_FIELDS = {
    "rank_upgrade_condition": "condition",
    "tier_icon_path": "icon",
    "tier_bg_path": "background",
    "tier_effect_path": "effect",
    "tier_effect_bg_path": "effectBackground",
    "upgrade_tier_effect_path": "upgradeEffect",
    "upgrade_tier_effect_bg_path": "upgradeEffectBackground",
}
# The ratio of the tiers without one (Layout 1).
_NO_RATIO = 0xFFFF_FFFF


def battle_tier_offset_handler() -> OffsetTableHandler:
    return keyed_offset_handler(_LANG_DIR, parse_bare_u32_offset_rows, KEY_FIELD, "tier")


def _points_text(points: int | None) -> str:
    return _EMPTY if points is None else f"{points:,}"


def _ratio_text(ratio: int | None) -> str:
    return _EMPTY if ratio is None or ratio == _NO_RATIO else rate_percent(ratio)


class BattleTierHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        numbers = {**_NUMBER_FIELDS, **_RATIO_FIELDS}
        return [
            Column(labels["tier"], "num", sort_key=KEY_FIELD),
            *(Column(labels[label], "num", sort_key=field) for field, label in numbers.items()),
            *(Column(labels[label], sort_key=field) for field, label in _TEXT_FIELDS.items()),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return parse_battletier_records(data)

    def cells(self, record: dict) -> list[str]:
        return [
            e(record[KEY_FIELD]),
            *(e(_points_text(record.get(field))) for field in _NUMBER_FIELDS),
            *(e(_ratio_text(record.get(field))) for field in _RATIO_FIELDS),
            *(e(record.get(field) or _EMPTY) for field in _TEXT_FIELDS),
        ]
