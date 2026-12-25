"""instancefieldrank.bss preview handler: the ranked play tables of the Shadow Arena.

The four lists of the file share one table. The first column names the list a
row is from, and the cells of fields its list lacks show `-`.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from pathlib import Path

from _common.html import Column, e, icon_cell
from _common.item_key import item_count_list_cell
from _common.lang import load_handler_strings
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, RankFile, parse_instancefieldrank_file


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
_LIST_SEPARATOR = ", "

# (record field, label key) of the number columns, in column order.
_KEY_COLUMNS = (("instance_type", "instanceType"), ("instance_mode", "instanceMode"), ("ranking", "ranking"), ("tier", "tier"))
_VALUE_COLUMNS = (
    ("rank_point", "rankPoint"),
    ("tier_point", "tierPoint"),
    ("add_tier_point", "addTierPoint"),
    ("session_point", "sessionPoint"),
    ("reward_silver", "rewardSilver"),
    ("tournament_win_point", "tournamentWinPoint"),
    ("restore_bonus_point", "restoreBonusPoint"),
    ("champion_point", "championPoint"),
    ("rival_win_point", "rivalWinPoint"),
    ("rival_direct_kill_point", "rivalDirectKillPoint"),
    ("rival_tier_gap_cannot_promotion", "rivalTierGap"),
    ("tournament_kill_point", "tournamentKillPoint"),
)
# (record field, label key) of the lists of the mode options.
_LIST_COLUMNS = (("tier_params", "tierParams"), ("session_params", "sessionParams"))
_NAME_FIELD = "tier_name_kr"
_ICON_FIELD = "tier_icon_path"
# Every shown field, so a row holds None for the fields of the other lists.
_NO_FIELDS = dict.fromkeys(
    [field for field, _ in _KEY_COLUMNS + _VALUE_COLUMNS + _LIST_COLUMNS] + [_NAME_FIELD, _ICON_FIELD, "reward_items"]
)


def _joined_rows(rank: RankFile) -> list[tuple[str, dict]]:
    """Every row with the `kinds` lang key of its list, tier checks with the name and icon of their tier."""
    tiers = {row["tier"]: {field: row[field] for field in (_NAME_FIELD, _ICON_FIELD)} for row in rank.tiers}
    return [
        *(("modeOption", row) for row in rank.mode_options),
        *(("tierPoint", row) for row in rank.tier_points),
        *(("tierCheck", {**row, **tiers.get(row["tier"], {})}) for row in rank.tier_checks),
        *(("tier", row) for row in rank.tiers),
    ]


def _number_cell(value: int | None) -> str:
    return _EMPTY if value is None else e(value)


def _list_cell(values: Sequence[int] | None) -> str:
    return e(_LIST_SEPARATOR.join(str(value) for value in values or ())) or _EMPTY


def _reward_cell(items: Sequence[dict] | None) -> str:
    return item_count_list_cell((item["item_key"], item["item_count"]) for item in items or ()) or _EMPTY


class InstanceFieldRankHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["list"], sort_key="kind_name"),
            *(Column(labels[label], "num", sort_key=field) for field, label in _KEY_COLUMNS),
            Column(labels["tierIcon"], sort_key=_ICON_FIELD),
            Column(labels["tierName"], sort_key=_NAME_FIELD),
            *(Column(labels[label], "num", sort_key=field) for field, label in _VALUE_COLUMNS),
            Column(labels["rewardItems"]),
            *(Column(labels[label]) for _, label in _LIST_COLUMNS),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        kinds = load_handler_strings(self.lang, _LANG_DIR)["kinds"]
        return [
            {"kind": kind, "kind_name": kinds[kind], **_NO_FIELDS, **row}
            for kind, row in _joined_rows(parse_instancefieldrank_file(data))
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record["kind_name"]),
            *(_number_cell(record[field]) for field, _ in _KEY_COLUMNS),
            icon_cell(record[_ICON_FIELD] or ""),
            e(record[_NAME_FIELD] or _EMPTY),
            *(_number_cell(record[field]) for field, _ in _VALUE_COLUMNS),
            _reward_cell(record["reward_items"]),
            *(_list_cell(record[field]) for field, _ in _LIST_COLUMNS),
        ]
