"""Layouts of the server option tables that fit the PABR value tables.

Each file's doc is `docs/file-formats/bss/<stem>_bss.md`. The field names follow
the sheets of the version 1784 server datasheets
(`WorldMarketVariedPrice`, `WorldMarketVariedTradeCount`,
`DynamicBSSOption_Table`, `LightUserBonus_Table`, `FamilyPointStat`,
`Water_Table` and `Underground_Table`), and the 2016
`gc::LightUserBonusStaticStatus` and `gc::BitmapDropInfo`.
"""

from __future__ import annotations

from dataclasses import replace

from _common.client_versions import ClientRange
from .layout import Framing, RowCount, ValueField, ValueTable, without_fields
from .names import rgb_text
from .server_names import light_user_reward_text


# The reward slots of a light user bonus row (DisConnectedTime1 to 10, Bonus1 to 10).
LIGHT_USER_REWARD_SLOTS = 10
# disconnected_time (i64), bonus (u32); lightuserbonus_bss.md, Reward.
_LIGHT_USER_REWARD = "qI"


def _bitmap_drop_layout(
    file_name: str, drop_id_fmt: str, clients: ClientRange, framing: Framing = Framing.PABR
) -> ValueTable:
    """A colour key of a server bitmap, its copy and its drop ID.

    Only clients 435 to 504 fill the copy and the drop ID, so neither has a column.
    """
    return ValueTable(
        file_name,
        (
            ValueField("color_key", "I", "color", display=rgb_text),
            ValueField("color_key_dup", "I"),
            ValueField("drop_id", drop_id_fmt),
        ),
        RowCount.COUNTED,
        framing,
        count_key="colors",
        clients=(clients,),
    )


def _bitmap_drop_table(file_name: str) -> ValueTable:
    """The layouts of waterinfo_bss.md, which undergroundinfo_bss.md shares.

    The drop ID is a u16 up to Layout 2, and Layout 1 is the Layout 2 rows with no
    PABR magic, string table or trailer.
    """
    return replace(
        _bitmap_drop_layout(file_name, "I", ClientRange(2726)),
        older_layouts=(
            _bitmap_drop_layout(file_name, "H", ClientRange(805, 2717)),
            _bitmap_drop_layout(file_name, "H", ClientRange(435, 794), Framing.BARE),
        ),
    )


_VARIED_PRICE = ValueTable(
    "variedprice.bss",
    (
        ValueField("start_range_price", "Q", "startRangePrice"),
        ValueField("end_range_price", "Q", "endRangePrice"),
        ValueField("unit_price", "Q", "unitPrice"),
        ValueField("pass_bidding_count", "Q", "passBiddingCount"),
        ValueField("world_market_price_point", "Q", "worldMarketPricePoint"),
    ),
    RowCount.COUNTED,
    count_key="priceRanges",
    clients=(ClientRange(1127),),
)
_VARIED_PRICE = replace(
    _VARIED_PRICE,
    older_layouts=(
        replace(
            _VARIED_PRICE,
            fields=without_fields(_VARIED_PRICE.fields, "world_market_price_point"),
            clients=(ClientRange(1064, 1122),),
        ),
    ),
)

_LIGHT_USER_KEY = ValueField("key", "H", "key")
_LIGHT_USER_REWARD_FIELDS = (
    ValueField(
        "rewards",
        _LIGHT_USER_REWARD,
        "rewards",
        fixed_count=LIGHT_USER_REWARD_SLOTS,
        list_display=light_user_reward_text,
    ),
    ValueField("valid_reward_count", "I", "validRewardCount"),
)
_LIGHT_USER_BONUS = ValueTable(
    "lightuserbonus.bss",
    (_LIGHT_USER_KEY, *_LIGHT_USER_REWARD_FIELDS),
    RowCount.COUNTED,
    clients=(ClientRange(805),),
)
# Layout 2 is the same rows without the PABR magic, string table and trailer.
# Layout 1 also has a u16 after the key.
_LIGHT_USER_BONUS = replace(
    _LIGHT_USER_BONUS,
    older_layouts=(
        replace(_LIGHT_USER_BONUS, framing=Framing.BARE, clients=(ClientRange(526, 794),)),
        replace(
            _LIGHT_USER_BONUS,
            fields=(_LIGHT_USER_KEY, ValueField("unknown_after_key", "H"), *_LIGHT_USER_REWARD_FIELDS),
            framing=Framing.BARE,
            clients=(ClientRange(435, 521),),
        ),
    ),
)


SERVER_TABLES: tuple[ValueTable, ...] = (
    _VARIED_PRICE,
    ValueTable(
        "variedtradecount.bss",
        (
            ValueField("min_family_point", "Q", "minFamilyPoint"),
            ValueField("max_family_point", "Q", "maxFamilyPoint"),
            ValueField("add_trade_count", "Q", "addTradeCount"),
        ),
        RowCount.COUNTED,
        count_key="familyPointRanges",
    ),
    # One flag per static status type, at the type's index (dynamicbssoption_bss.md).
    ValueTable(
        "dynamicbssoption.bss",
        (ValueField("real", "B", "real"),),
        RowCount.TO_TABLE_START,
        count_key="staticStatusTypes",
        index_column="index",
    ),
    _LIGHT_USER_BONUS,
    ValueTable(
        "familypointstat.bss",
        (
            ValueField("index", "H", "index"),
            ValueField("point", "I", "point"),
            ValueField("offence_point", "f", "offencePoint"),
            ValueField("defence_point", "f", "defencePoint"),
            ValueField("hp", "f", "hp"),
            ValueField("mp", "I", "mp"),
            ValueField("sp", "I", "sp"),
            ValueField("weight", "I", "weight"),
            ValueField("inventory", "B", "inventory"),
            ValueField("hit", "f", "hit"),
            ValueField("dv", "f", "dv"),
            ValueField("unknown_27", "I"),
        ),
        RowCount.COUNTED,
        count_key="familyStatSteps",
    ),
    _bitmap_drop_table("waterinfo.bss"),
    _bitmap_drop_table("undergroundinfo.bss"),
)
