"""The `gameoption.bss` layouts: the head fields and option runs of each client range.

Every list is the live one with the fields a range adds, lacks or stores in
another width. Layouts 2 to 5 stop after the `MovementVerifyOption` run, as
the doc does. Layouts 1, 7 and 8 go on to the end of the `ItemMarket` run. The
lists of Layout 7 read Layout 6 too, which differs only past that run.
Full layouts in docs/file-formats/bss/gameoption_bss.md.
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass, replace
from typing import Protocol, TypeVar

from _common.client_versions import ClientRange
from .head_fields import HEAD_FIELDS, HeadField
from .run_fields import (
    BODY_RUNS,
    ETC_OPTION,
    GUILD_OPTION,
    ITEM_MARKET,
    MOVEMENT_VERIFY_OPTION,
    PAIR_LIST,
    SERVANT_OPTION,
)
from .runs import Run, RunField


class _Named(Protocol):
    @property
    def name(self) -> str: ...


_Field = TypeVar("_Field", bound=_Named)


@dataclass(frozen=True)
class GameOptionLayout:
    """One record shape. `number` is its Layout N in the doc."""

    number: int
    head: tuple[HeadField, ...]
    runs: tuple[Run, ...]
    # Test clients whose file this layout reads up to the end of `runs`. They
    # only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


def _before(fields: Iterable[_Field], name: str, *added: _Field) -> tuple[_Field, ...]:
    """`fields` with `added` in front of the field called `name`."""
    items = tuple(fields)
    index = [field.name for field in items].index(name)
    return (*items[:index], *added, *items[index:])


def _without(fields: Iterable[_Field], *names: str) -> tuple[_Field, ...]:
    return tuple(field for field in fields if field.name not in names)


def _head_formats(fields: Iterable[HeadField], **formats: str) -> tuple[HeadField, ...]:
    """`fields` with another `struct` format for each field named in `formats`."""
    return tuple(replace(field, fmt=formats.get(field.name, field.fmt)) for field in fields)


def _run_formats(fields: Iterable[RunField], **formats: str) -> tuple[RunField, ...]:
    return tuple(replace(field, fmt=formats.get(field.name, field.fmt)) for field in fields)


def _level_arrays(array_count: int) -> Run:
    """The arrays of 1000 four-byte values between the head and the first run."""
    return Run("", (RunField("unknown_c5", f"{4000 * array_count}s"),))


# The heads, newest first; each starts from the next newer one.
_HEAD_4 = _before(
    HEAD_FIELDS, "max_decreasable_hp_by_damage_rate_module", HeadField("percent_damage_pv_rate", "i"),
)
_HEAD_3 = _before(
    _before(
        _head_formats(_HEAD_4, unknown_04="28s", unknown_32="12s"),
        "unknown_48",
        HeadField("max_local_war_player", "i"),
    ),
    "expired_tent_check_day",
    HeadField("unknown_after_reset_awakening_need_exp", "4s"),
)
_HEAD_2 = _before(
    _head_formats(_HEAD_3, unknown_a9="12s"),
    "attack_to_servant_rate",
    HeadField("siege_bonus_damage_rate", "i"),
    HeadField("unknown_after_siege_bonus_damage_rate", "8s"),
)
_HEAD_1 = _without(_HEAD_2, "unknown_98")

_SERVANT_OPTION_3 = Run(
    SERVANT_OPTION.sheet,
    _before(SERVANT_OPTION.fields, "elephant_taming_item_key", RunField("taming_item_key", "I", "", "item")),
)
_SERVANT_OPTION_1 = Run(SERVANT_OPTION.sheet, _without(_SERVANT_OPTION_3.fields, "unknown_revive_costs_08"))


# The character key grew to a u32 with client 3561.
_ETC_OPTION_7 = Run(ETC_OPTION.sheet, _run_formats(ETC_OPTION.fields, desert_storm_shielder_character_keys="H"))


def _etc_option_1() -> Run:
    """The `EtcOption` run of Layout 1."""
    fields = _without(
        _ETC_OPTION_7.fields, "unknown_9e", "unknown_a2", "unknown_fe", "unknown_12c", "unknown_130",
    )
    fields = _run_formats(fields, pruning="H", catchbug="H")
    added = {
        "is_check_for_operation": (RunField("territory_trade_authority_auction_sale_time", "Q"),),
        "world_chat_condition": (
            RunField("normal_trade_drop_rate", "i"),
            RunField("smuggling_trade_drop_rate", "i"),
            RunField("territory_trade_drop_rate", "i"),
            RunField("territory_trade_authority_bidder_count", "h"),
        ),
        "prevent_downgrade_item_key": (
            RunField("localwar_item_rate", "i"),
            RunField("localwar_item_key", "I", "", "item"),
            RunField("horserace_item_key", "I", "", "item"),
        ),
        "desert_storm_shielder_character_key_count": (
            RunField("user_chat_block_with_item", "I", "", "item"),
        ),
        "comeback_standard_time": (
            RunField("defence_pose_decrease_guard_rate", "i"),
            RunField("defence_pose_decrease_damage_rate", "i"),
            RunField("balance_channel_decrease_damage_rate", "i"),
        ),
    }
    for name, new_fields in added.items():
        fields = _before(fields, name, *new_fields)
    return Run(ETC_OPTION.sheet, fields)


# What Layout 1 holds from the arrays to the end of the GuildOption run.
_RUNS_TO_GUILD_1 = (
    _level_arrays(14),
    _SERVANT_OPTION_1,
    MOVEMENT_VERIFY_OPTION,
    _etc_option_1(),
    Run("", (RunField("unknown_etc_option_00", "166896s"),)),
    Run(GUILD_OPTION.sheet, _without(GUILD_OPTION.fields, "unknown_king_or_lord_tent_attack_percents_28")),
)
# 18 u32 in front of the pair list; gone from client 1804 on.
_PAIR_LIST_1 = Run(
    "",
    (
        RunField("unknown_guild_option_00", "I", "18"),
        RunField("unknown_guild_option_48", "I"),
        RunField("unknown_guild_option_4c", "BI", "unknown_guild_option_48"),
    ),
)

# Newest first. Layout 1 is there twice, with and without the 18 u32.
LAYOUTS: tuple[GameOptionLayout, ...] = (
    GameOptionLayout(8, HEAD_FIELDS, BODY_RUNS, (ClientRange(3561),)),
    GameOptionLayout(
        7,
        HEAD_FIELDS,
        tuple(_ETC_OPTION_7 if run is ETC_OPTION else run for run in BODY_RUNS),
        (ClientRange(3464, 3537),),
    ),
    GameOptionLayout(
        5, HEAD_FIELDS, (_level_arrays(12), SERVANT_OPTION, MOVEMENT_VERIFY_OPTION), (ClientRange(3037, 3454),),
    ),
    GameOptionLayout(
        4, _HEAD_4, (_level_arrays(26), SERVANT_OPTION, MOVEMENT_VERIFY_OPTION), (ClientRange(2978, 3021),),
    ),
    GameOptionLayout(
        3, _HEAD_3, (_level_arrays(14), _SERVANT_OPTION_3, MOVEMENT_VERIFY_OPTION), (ClientRange(2567, 2794),),
    ),
    GameOptionLayout(
        2, _HEAD_2, (_level_arrays(14), _SERVANT_OPTION_3, MOVEMENT_VERIFY_OPTION), (ClientRange(2384, 2560),),
    ),
    GameOptionLayout(1, _HEAD_1, (*_RUNS_TO_GUILD_1, PAIR_LIST, ITEM_MARKET), (ClientRange(1804, 1980),)),
    GameOptionLayout(1, _HEAD_1, (*_RUNS_TO_GUILD_1, _PAIR_LIST_1, ITEM_MARKET), (ClientRange(1474, 1794),)),
)
