"""Layouts of one-record option tables that only older clients ship.

The last clients with them are in each doc's Versions. The layout numbers in
the comments are those of the docs.
"""

from __future__ import annotations

from dataclasses import replace

from _common.client_versions import ClientRange
from _common.rate import rate_percent
from .layout import Framing, RowCount, ValueField, ValueTable


# candidatedata_bss.md: Layout 1 is the same record without the PABR magic and trailer.
_CANDIDATE = ValueTable(
    "candidatedata.bss",
    (
        ValueField("player_level", "i", "minLevel"),
        ValueField("money_condition", "q", "requiredSilver"),
        ValueField("weapon_condition", "f", "mainWeaponScore"),
        ValueField("awake_weapon_condition", "f", "awakeningWeaponScore"),
    ),
    clients=(ClientRange(805, 2553),),
)

# edanaoption_bss.md: Layout 1 has an unnamed i64 and no summon condition.
_POINT_LIMITS = (
    ValueField("max_point_per_day", "I", "maxPointPerDay"),
    ValueField("max_point_of_contract", "I", "maxContractPoint"),
)
_SUMMONED_MONSTERS = (
    ValueField("number_of_monster", "q", "maxMonsters"),
    ValueField("summon_monster_distance", "f", "monsterDistance"),
    ValueField("monster_attack_increase_rate", "I", "monsterApIncrease", display=rate_percent),
)
_HADUM_REALM = ValueTable(
    "edanaoption.bss",
    (*_POINT_LIMITS, *_SUMMONED_MONSTERS, ValueField("summon_condition", "I", "minLevel")),
    clients=(ClientRange(1164, 2575),),
)

# userusepearlreward_bss.md: Layout 1 is the same rows without the PABR magic and trailer.
_PEARL_STAMPS = ValueTable(
    "userusepearlreward.bss",
    (
        ValueField("stamp_count", "q", "pearlStamps"),
        ValueField("max_pearl_price", "q", "maxPearlPrice"),
    ),
    RowCount.COUNTED,
    count_key="pearlStampRewards",
    clients=(ClientRange(805, 2553),),
)


def _with_older(table: ValueTable, older: ValueTable) -> ValueTable:
    return replace(table, older_layouts=(older,))


OLDER_CLIENT_TABLES: tuple[ValueTable, ...] = (
    _with_older(_CANDIDATE, replace(_CANDIDATE, framing=Framing.BARE, clients=(ClientRange(711, 794),))),
    _with_older(
        _HADUM_REALM,
        replace(
            _HADUM_REALM,
            fields=(*_POINT_LIMITS, ValueField("unknown_0c", "q"), *_SUMMONED_MONSTERS),
            clients=(ClientRange(1144, 1156),),
        ),
    ),
    _with_older(_PEARL_STAMPS, replace(_PEARL_STAMPS, framing=Framing.BARE, clients=(ClientRange(531, 794),))),
)
