"""growthpasstotalreward.dbss preview handler: a reward per step of completed Growth Pass quests."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e
from _common.quest.reward_text import reward_texts, rewards_cell
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, parse_growthpasstotalreward_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"


class GrowthPassTotalRewardHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["totalRewardKey"], "num", sort_key="total_reward_key"),
            Column(labels["totalClearCount"], "num", sort_key="total_clear_count"),
            # A list column: it would only sort by its string form.
            Column(labels["rewards"]),
            Column(labels["rewardSellPrice"], "num", sort_key="reward_sell_price"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return [
            {**record, "base_reward_texts": reward_texts(record["base_rewards"])}
            for record in parse_growthpasstotalreward_records(data)
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record["total_reward_key"]),
            e(record["total_clear_count"]),
            rewards_cell(record["base_rewards"]) or _EMPTY,
            e(f"{record['reward_sell_price']:,}"),
        ]
