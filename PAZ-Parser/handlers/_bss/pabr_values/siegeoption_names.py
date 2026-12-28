"""Cell texts of the retired siege option tables (`siegeoption_tables.py`)."""

from __future__ import annotations

from collections.abc import Sequence


# The `SiegeObjectType_*` columns of the version 1784 `Object_Table` sheet, in
# the client's spelling (siegeobjectmaxcount_bss.md). The other types have none.
SIEGE_OBJECT_TYPE_NAMES: dict[int, str] = {
    3: "Baricade",
    10: "Healling",
    11: "Cannon",
    12: "Elephant",
    13: "Repair",
    14: "Mine",
    15: "Bomb",
    16: "Tank",
    17: "Catapult",
    18: "Flame",
    19: "SupplyBase",
    20: "BaricadeDoor",
    21: "WoodenFenceBase",
    22: "DefenceTower",
    23: "SiegeTower",
    24: "LargeSiegeTower",
    25: "AdvancedBase",
    26: "AdvancedBaseTower",
    29: "BallistaFactory",
    30: "ResourceFactory",
    31: "PlayerUpgradeBuilding",
    32: "SiegeSkillBuilding",
    33: "OgreBuilding",
    35: "AutoFlameBuilding",
}


def siege_object_type_text(object_type: int) -> str:
    """`11 Cannon`, or the number alone for a type without a name."""
    return f"{object_type} {SIEGE_OBJECT_TYPE_NAMES.get(object_type, '')}".rstrip()


def number_text(value: float) -> str:
    """`-1130305.5` -> `-1,130,305.5`: at most two decimals, no trailing zeros."""
    return f"{value:,.2f}".rstrip("0").rstrip(".")


def vector_text(values: Sequence[float]) -> str:
    """`x, y, z` of a position or a box size."""
    return ", ".join(f"{value:.2f}".rstrip("0").rstrip(".") for value in values)


def cost_step_text(entry: Sequence[float]) -> str:
    """`240: 2`: the base value a cost starts at and the cost."""
    base_value, cost = entry
    return f"{number_text(base_value)}: {number_text(cost)}"
