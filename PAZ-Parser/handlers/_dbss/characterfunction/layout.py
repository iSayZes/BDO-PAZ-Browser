"""The documented `characterfunction.dbss` record layouts: head, function slots, tail.

A record is a 4-byte head, 40 function slots, then a short tail. A slot is
two u64-prefixed UTF-16LE strings, the button text (`name`) and its
`condition` script, followed by the slot's own fields. Three slots store the
condition first. The `unknown_<hex>` names are offsets in an all-empty record
of Layout 2 (732 bytes). The two slots that exist only in Layout 1, and
their fields, are named by their offset in its all-empty record (724 bytes).

Layout 3 is Layout 2 behind a u32 inline character ID, where Layouts 2 and 1
have a u16. Layout 1 stores the five item groups as u16 where Layout 2 has u32, a u16 in
`minor_lord_menu` where Layout 2 has two u8, a slot before
`imperial_delivery` and one after `hire_sailor`, no `pet_training` and
`lightstone` slots, and a 5-byte tail where Layout 2 has 7 bytes.

`loc_index` is `str_id4` of the button text in LOC type 32 (`str_id1` is the
character ID). Slots the client gives no LOC text have `None`.
Full layout in docs/file-formats/dbss/characterfunction_dbss.md.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Literal

from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange

FieldKind = Literal["u8", "u16", "u32", "u8[]", "u32[]"]


@dataclass(frozen=True)
class FieldSpec:
    name: str
    kind: FieldKind


@dataclass(frozen=True)
class SlotSpec:
    key: str
    loc_index: int | None
    fields: tuple[FieldSpec, ...] = ()
    condition_first: bool = False


@dataclass(frozen=True)
class FunctionLayout:
    """One documented record shape. `number` is its Layout N in the doc."""

    number: int
    slots: tuple[SlotSpec, ...]
    tail: tuple[FieldSpec, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    # `struct` code of the inline character ID in front of the record.
    id_code: str = "H"


def _u8(name: str) -> FieldSpec:
    return FieldSpec(name, "u8")


def _u16(name: str) -> FieldSpec:
    return FieldSpec(name, "u16")


def _u32(name: str) -> FieldSpec:
    return FieldSpec(name, "u32")


# On most slots a u8 after the strings is 1 exactly when the slot has button text.
_HAS_BUTTON = _u8("has_button")

# `shop_type` is an `eShopType` value (the `_shopType` table of
# panel_dialog_main_all.luac), `trade_group_type` an `ETradeGroupType`
# (1 Normal, 2 Desert) and `servant_type` an `eServantType` (0 Vehicle,
# 1 Ship; 6 on records without a stable).
# eShopType member names in value order, without the prefix. The file also
# stores 16 (eShopType_Count) on 9 NPCs.
SHOP_TYPE_NAMES: tuple[str, ...] = (
    "None", "Potion", "Weapon", "Jewel", "Furniture", "Collect", "Fish", "Worker",
    "Alchemy", "Cook", "PC", "Grocery", "RandomShop", "DayRandomShop", "ItemMarket",
    "Instrument",
)

HEAD_FIELDS: tuple[FieldSpec, ...] = (
    _u8("shop_type"),
    _u8("trade_group_type"),
    _u8("is_smuggle_shop"),
    _u8("servant_type"),
)

# (slot key, LOC index, field) of every `itemmaingroup.bss` group ID, in slot
# order: the shop window's Buy and Sell tab lists, and the trade item list.
# 0 for none.
_ITEM_GROUP_SLOTS: tuple[tuple[str, int | None, str], ...] = (
    ("shop", 0, "shop_buy_group"),
    ("shop_sell", None, "shop_sell_group"),
    ("guild_shop", 4, "guild_shop_buy_group"),
    ("guild_shop_sell", None, "guild_shop_sell_group"),
    ("trade", 2, "trade_group"),
)

# (slot key, field) of every `itemmaingroup.bss` group ID, in slot order.
ITEM_GROUP_FIELDS: tuple[tuple[str, str], ...] = tuple((key, field) for key, _, field in _ITEM_GROUP_SLOTS)


def _item_group_slots(kind: FieldKind) -> tuple[SlotSpec, ...]:
    return tuple(SlotSpec(key, loc, (FieldSpec(field, kind),)) for key, loc, field in _ITEM_GROUP_SLOTS)


# `vehicle_types` holds `CppEnums.VehicleType` values, `servant_where_type` a
# `CppEnums.ServantWhereType` (9 on records without a stable). The slots from
# `auction` to `extraction`; only `minor_lord_menu` differs between layouts.
def _service_slots(minor_lord_menu: SlotSpec) -> tuple[SlotSpec, ...]:
    return (
        SlotSpec("auction", 6, (_u16("auction_key"),)),
        SlotSpec("mating", None, (_u16("mating_key"),)),
        SlotSpec("inn", None, (_u16("inn_key"),)),
        SlotSpec("reward_explore", None),
        SlotSpec("learn_skill", 10, (_HAS_BUTTON,)),
        SlotSpec("repair", 11, (_HAS_BUTTON,)),
        SlotSpec("traces_of_blood", None, (_HAS_BUTTON,)),
        SlotSpec("storage", 12, (_HAS_BUTTON,)),
        SlotSpec("stable", 13, (_u8("servant_where_type"), FieldSpec("vehicle_types", "u8[]"))),
        SlotSpec("transport", 14, (_HAS_BUTTON,)),
        SlotSpec("transport_person", None, (_HAS_BUTTON,)),
        SlotSpec("conversation", 16, (_HAS_BUTTON, _u8("is_greet"))),
        SlotSpec("create_guild", 17, (_HAS_BUTTON,)),
        SlotSpec(
            "node_management",
            18,
            (FieldSpec("managed_node_keys", "u32[]"), FieldSpec("town_node_keys", "u32[]")),
        ),
        SlotSpec("lord_information", 19, (_HAS_BUTTON,)),
        minor_lord_menu,
        SlotSpec("extraction", 21, (_HAS_BUTTON,)),
    )


_IMPERIAL_DELIVERY = SlotSpec("imperial_delivery", 23, (_u16("territory_key"),))

_MARKET_SLOTS: tuple[SlotSpec, ...] = (
    SlotSpec("unknown_1aa", None, (_u16("unknown_1ba"),)),
    SlotSpec("knowledge_management", 24, (_HAS_BUTTON,)),
    SlotSpec("imperial_crafting_delivery", 25, (_HAS_BUTTON, _u8("supply_shop_key"))),
    SlotSpec("imperial_fishing_delivery", 26, (_HAS_BUTTON,)),
    SlotSpec("guild_supply_shop", None, (_HAS_BUTTON,)),
    SlotSpec("skill_addon", 28, (_HAS_BUTTON, _u8("is_stallion_skill_training"))),
    SlotSpec("give_gift", 29, (_HAS_BUTTON,), condition_first=True),
    SlotSpec("cleanse_gear", 30, (_HAS_BUTTON,), condition_first=True),
    SlotSpec("black_spirit_adventure", None, (_HAS_BUTTON,), condition_first=True),
    SlotSpec("central_market", 31, (_u16("territory_key"),)),
    SlotSpec("maritime_trade", None, (_u16("barter_region_key"),)),
    SlotSpec(
        "hire_sailor",
        32,
        (_u8("employee_job"), _HAS_BUTTON, _u8("unknown_27c"), _u16("employee_key")),
    ),
)

_REWARD_SLOTS: tuple[SlotSpec, ...] = (
    SlotSpec("season_special_gift", 34, (_u8("is_season_reward"),)),
    SlotSpec("hall_of_honor", 35, (_HAS_BUTTON,)),
    SlotSpec("yar", 36, (_u8("unknown_2b1"),)),
)

LAYOUT_2 = FunctionLayout(
    2,
    (
        *_item_group_slots("u32"),
        *_service_slots(SlotSpec("minor_lord_menu", None, (_HAS_BUTTON, _u8("unknown_186")))),
        _IMPERIAL_DELIVERY,
        *_MARKET_SLOTS,
        *_REWARD_SLOTS,
        SlotSpec("pet_training", 38, (_HAS_BUTTON, _u8("unknown_2c3"))),
        SlotSpec("lightstone", 39, (_u8("unknown_2d4"),)),
    ),
    (_u8("unknown_2d5"), _u8("unknown_2d6"), _u32("unknown_2d7"), _u8("unknown_2db")),
    (ClientRange(2834, LAST_NARROW_KEY_CLIENT),),
)

LAYOUT_3 = replace(LAYOUT_2, number=3, clients=(ClientRange(WIDE_KEY_CLIENT),), id_code="I")

LAYOUT_1 = FunctionLayout(
    1,
    (
        *_item_group_slots("u16"),
        *_service_slots(SlotSpec("minor_lord_menu", None, (_u16("unknown_185"),))),
        SlotSpec("unknown_18e", None, (_u16("unknown_19e"),)),
        _IMPERIAL_DELIVERY,
        *_MARKET_SLOTS,
        SlotSpec("unknown_287", None, (_HAS_BUTTON, _u32("unknown_298"))),
        *_REWARD_SLOTS,
    ),
    (_u32("unknown_2d7"), _u8("unknown_2db")),
    (ClientRange(1680, 1784),),
)

# Newest first.
LAYOUTS: tuple[FunctionLayout, ...] = (LAYOUT_3, LAYOUT_2, LAYOUT_1)
