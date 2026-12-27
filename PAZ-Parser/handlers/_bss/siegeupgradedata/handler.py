"""siegeupgradedata.bss preview handler: the siege upgrade steps, then the reward slots of `siegerewarddata.bss`."""
from __future__ import annotations

from pathlib import Path

from bdo_models import PazEntry

from _bss.siegerewarddata.handler import SiegeRewardDataBssHandler
from _common.html import Column, e, table
from _common.lang import handler_text, load_handler_strings
from _common.rate import rate_percent
from .parser import parse_siege_upgrade_data, reward_slot_records, upgrade_step_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
_UPGRADE_FIELDS = (
    "siege_upgrade_target",
    "siege_upgrade_type",
    "step",
    "upgrade_rate",
    "require_resources",
    "require_time",
)
_REWARD_FIELDS = ("block", "tier", "slot", "item_id", "count", "reward", "icon_path", "item_name")


class SiegeUpgradeDataBssHandler(SiegeRewardDataBssHandler):
    """One row per upgrade step, then one per reward slot. The columns of the other kind are empty."""

    def _columns(self) -> list[Column]:
        cols = load_handler_strings(self.lang, _LANG_DIR)["columns"]
        return [
            Column(cols["target"], sort_key="siege_upgrade_target"),
            Column(cols["type"], sort_key="siege_upgrade_type"),
            Column(cols["step"], "num", sort_key="step"),
            Column(cols["upgradeRate"], "num", sort_key="upgrade_rate"),
            Column(cols["resources"], "num", sort_key="require_resources"),
            Column(cols["time"], "num", sort_key="require_time"),
            *self._reward_columns(),
        ]

    def get_records(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
    ) -> list[dict]:
        parsed = parse_siege_upgrade_data(data)
        no_reward = dict.fromkeys(_REWARD_FIELDS)
        no_upgrade = dict.fromkeys(_UPGRADE_FIELDS)
        return [
            *({**step, **no_reward} for step in upgrade_step_records(parsed["upgrades"])),
            *({**no_upgrade, **slot} for slot in self._named_rewards(reward_slot_records(parsed))),
        ]

    def _enum_text(self, section: str, value: int) -> str:
        """The name of an upgrade target or type, or the number of an unknown one."""
        return load_handler_strings(self.lang, _LANG_DIR)[section].get(str(value), str(value))

    def _row_cells(self, record: dict) -> list[str]:
        if record["step"] is None:
            return [_EMPTY] * len(_UPGRADE_FIELDS) + self._reward_cells(record)
        return [
            e(self._enum_text("targets", record["siege_upgrade_target"])),
            e(self._enum_text("types", record["siege_upgrade_type"])),
            e(record["step"]),
            e(rate_percent(record["upgrade_rate"])),
            e(f"{record['require_resources']:,}"),
            e(f"{record['require_time']:,}"),
            *([_EMPTY] * len(self._reward_columns())),
        ]

    def render_records_page(
        self,
        records: list[dict],
        page: int,
        page_size: int,
    ) -> str:
        start = page * page_size
        step_count = sum(record["step"] is not None for record in records)
        meta = handler_text(self.lang, _LANG_DIR, "meta.count", steps=step_count, slots=len(records) - step_count)
        rows = [self._row_cells(record) for record in records[start : start + page_size]]
        return table(meta, self._columns(), rows)
