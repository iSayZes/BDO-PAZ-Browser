"""Layouts of the fishing tables that fit the PABR value tables.

Each file's doc is `docs/file-formats/bss/<stem>_bss.md`. The names follow the
`IceFishing` and `DiscardFish` sheets of a private server's
`DataSheets.bexcel` on client 1784. `lifeequipitemstaticstatusmanager.bss`
of the same batch has a list per life skill and its own handler
(`_bss/lifeequipitemstaticstatusmanager/`).
"""

from __future__ import annotations

from dataclasses import replace

from _common.client_versions import ClientRange
from .layout import RowCount, ValueField, ValueTable, without_fields
from .lifeskill_names import discard_grade_text, fishing_level_text


# A u32 from Layout 2, a u16 in Layout 1 (icefisingstaticstatus_bss.md).
_REWARD_DROP_GROUP = ValueField("reward_drop_group", "I", "rewardDropGroup")

ICE_FISHING_FIELDS: tuple[ValueField, ...] = (
    ValueField("mini_game_group", "H", "miniGameGroup"),
    ValueField("min_wait_time", "Q", "minWaitTime"),
    ValueField("max_wait_time", "Q", "maxWaitTime"),
    ValueField("game_total_time", "Q", "gameTotalTime"),
    ValueField("game_min_time", "Q", "gameMinTime"),
    ValueField("game_max_time", "Q", "gameMaxTime"),
    ValueField("fish_hp", "I", "fishHp"),
    ValueField("decrease_hp", "I", "decreaseHp"),
    ValueField("time_per_tick", "Q", "timePerTick"),
    ValueField("critical_percent", "I", "criticalPercent"),
    ValueField("critical_decrease_hp", "I", "criticalDecreaseHp"),
    ValueField("possible_percent", "I", "possiblePercent"),
    ValueField("total_block", "I", "totalBlock"),
    ValueField("minigame_time", "Q", "minigameTime"),
    ValueField("random_minigame_time", "Q", "randomMinigameTime"),
    ValueField("fish_speed", "I", "fishSpeed"),
    ValueField("random_fish_speed", "I", "randomFishSpeed"),
    ValueField("player_move_speed", "I", "playerMoveSpeed"),
    ValueField("endurance_decrease", "I", "enduranceDecrease"),
    _REWARD_DROP_GROUP,
)


def _ice_fishing(fields: tuple[ValueField, ...], clients: ClientRange) -> ValueTable:
    return ValueTable(
        "icefisingstaticstatus.bss",
        fields,
        RowCount.COUNTED,
        count_key="miniGameGroups",
        clients=(clients,),
    )


_ICE_FISHING = replace(
    _ice_fishing(ICE_FISHING_FIELDS, ClientRange(2726)),
    older_layouts=(
        _ice_fishing(
            (*without_fields(ICE_FISHING_FIELDS, _REWARD_DROP_GROUP.name), replace(_REWARD_DROP_GROUP, fmt="H")),
            ClientRange(1784, 2717),
        ),
    ),
)


LIFE_SKILL_TABLES: tuple[ValueTable, ...] = (
    _ICE_FISHING,
    ValueTable(
        "discardfish.bss",
        (
            ValueField("index", "I", "index"),
            ValueField("fishing_level", "I", "fishingLevel", display=fishing_level_text),
            ValueField("grade", "B", "discardGrade", display=discard_grade_text),
        ),
        RowCount.COUNTED,
        count_key="discardSteps",
    ),
)
