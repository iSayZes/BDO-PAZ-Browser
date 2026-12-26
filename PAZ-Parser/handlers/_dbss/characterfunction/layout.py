"""The documented `characterfunction.dbss` record layouts: head, function slots, tail.

A record is a 4-byte head, the function slots, then a short tail. A slot is
two u64-prefixed UTF-16LE strings, the button text (`name`) and its
`condition` script, followed by the slot's own fields. Three slots store the
condition first. The `unknown_<hex>` names are offsets in an all-empty record
of Layout 16 (732 bytes). `unknown_18e`, `unknown_287` and their fields are
named by their offset in the all-empty record of Layout 6 (client 1784, 724
bytes), `unknown_2cf` by the one of Layout 11.

From Layout 1 (client 1346) on, slots were added near the end and others removed.
Layout 15 (client 2726) stores the five item groups as u32 where the older ones
have u16, and Layout 17 (client 3561) has a u32 inline character ID.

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
# `auction` to `extraction`.
_SERVICE_SLOTS: tuple[SlotSpec, ...] = (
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
    SlotSpec("minor_lord_menu", None, (_u16("minor_lord_region_key"),)),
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

_TRACES_OF_BLOOD = "traces_of_blood"
_TERRITORY_TRADE = SlotSpec("unknown_18e", None, (_u16("unknown_19e"),))
_EDAN = SlotSpec("unknown_287", None, (_HAS_BUTTON, _u32("unknown_298")))
_SEASON_SPECIAL_GIFT = SlotSpec("season_special_gift", 34, (_u8("is_season_reward"),))
_HALL_OF_HONOR = SlotSpec("hall_of_honor", 35, (_HAS_BUTTON,))
_YAR = SlotSpec("yar", 36, (_u8("is_yar"),))
_UNKNOWN_2CF = SlotSpec("unknown_2cf", None, (_HAS_BUTTON,))
_OLD_PET_TRAINING = SlotSpec("pet_training", 38, (_HAS_BUTTON,))
_PET_TRAINING = SlotSpec("pet_training", 38, (_HAS_BUTTON, _u8("unknown_2c3")))
_LIGHTSTONE = SlotSpec("lightstone", 39, (_u8("unknown_2d4"),))

# The last fields of every record. `text_no` is a row of the client's language file, 0 for none.
_TAIL = (_u32("text_no"), _u8("has_function"))


def _layout(
    number: int,
    clients: ClientRange,
    last_slots: tuple[SlotSpec, ...],
    *,
    has_traces_of_blood: bool = True,
    has_edan: bool = True,
    has_territory_trade: bool = True,
    item_group_kind: FieldKind = "u16",
    tail_start: tuple[FieldSpec, ...] = (),
) -> FunctionLayout:
    """A layout that ends in `last_slots`, the slots after `hire_sailor` and `unknown_287`."""
    return FunctionLayout(
        number,
        (
            *_item_group_slots(item_group_kind),
            *(slot for slot in _SERVICE_SLOTS if has_traces_of_blood or slot.key != _TRACES_OF_BLOOD),
            *((_TERRITORY_TRADE,) if has_territory_trade else ()),
            _IMPERIAL_DELIVERY,
            *_MARKET_SLOTS,
            *((_EDAN,) if has_edan else ()),
            *last_slots,
        ),
        (*tail_start, *_TAIL),
        (clients,),
    )


_YAR_SLOTS = (_SEASON_SPECIAL_GIFT, _HALL_OF_HONOR, _YAR)
_PET_SLOTS = (*_YAR_SLOTS, _UNKNOWN_2CF, _PET_TRAINING)
_LIVE_SLOTS = (*_YAR_SLOTS, _PET_TRAINING, _LIGHTSTONE)
_2D5 = _u8("unknown_2d5")
_LIVE_TAIL_START = (_2D5, _u8("unknown_2d6"))

_LAYOUT_16 = _layout(
    16,
    ClientRange(2834, LAST_NARROW_KEY_CLIENT),
    _LIVE_SLOTS,
    has_edan=False,
    has_territory_trade=False,
    item_group_kind="u32",
    tail_start=_LIVE_TAIL_START,
)

# Newest first.
LAYOUTS: tuple[FunctionLayout, ...] = (
    replace(_LAYOUT_16, number=17, clients=(ClientRange(WIDE_KEY_CLIENT),), id_code="I"),
    _LAYOUT_16,
    _layout(
        15,
        ClientRange(2726, 2825),
        _LIVE_SLOTS,
        has_edan=False,
        has_territory_trade=False,
        item_group_kind="u32",
        tail_start=(_2D5,),
    ),
    _layout(
        14, ClientRange(2575, 2717), _LIVE_SLOTS, has_edan=False, has_territory_trade=False, tail_start=(_2D5,)
    ),
    _layout(13, ClientRange(2553, 2567), _LIVE_SLOTS, has_edan=False, tail_start=(_2D5,)),
    _layout(12, ClientRange(2498, 2545), _LIVE_SLOTS, tail_start=(_2D5,)),
    _layout(11, ClientRange(2179, 2492), (*_PET_SLOTS, _LIGHTSTONE), tail_start=(_2D5,)),
    _layout(10, ClientRange(2052, 2171), (*_PET_SLOTS, _LIGHTSTONE)),
    _layout(9, ClientRange(1991, 2044), _PET_SLOTS),
    _layout(8, ClientRange(1914, 1985), (*_YAR_SLOTS, _UNKNOWN_2CF, _OLD_PET_TRAINING)),
    _layout(7, ClientRange(1790, 1908), (*_YAR_SLOTS, _UNKNOWN_2CF)),
    _layout(6, ClientRange(1680, 1784), _YAR_SLOTS),
    _layout(5, ClientRange(1614, 1674), (_SEASON_SPECIAL_GIFT, _HALL_OF_HONOR)),
    _layout(4, ClientRange(1594, 1608), (_SEASON_SPECIAL_GIFT,)),
    _layout(3, ClientRange(1386, 1590), (_SEASON_SPECIAL_GIFT,), has_traces_of_blood=False),
    _layout(2, ClientRange(1351, 1381), (), has_traces_of_blood=False),
    _layout(1, ClientRange(1346, 1348), (), has_traces_of_blood=False, has_edan=False),
)
