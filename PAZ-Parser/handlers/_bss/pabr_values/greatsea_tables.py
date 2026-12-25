"""Layouts of the Great Ocean tables that fit the PABR value tables.

`greatseaevent.dbss` has an offset file and is not one of them.
"""

from __future__ import annotations

from dataclasses import replace

from _common.client_versions import ClientRange
from _common.vehicle_type import vehicle_type_text
from .fields import CHARACTER_KEY, ITEM_ID, MAP_COLOR, with_narrow_keys
from .layout import RowCount, ValueField, ValueTable, fields_through, unknown_fields, without_fields


# The IslandExplore_Option columns of a private server on client 1784
# (greatseaoption_bss.md, Field Names), in the field order of Layout 5.
_GREAT_SEA_OPTION_FIELDS: tuple[ValueField, ...] = (
    ValueField("food_consume", "I", "foodConsume"),
    ValueField("explore_cool_time", "I", "exploreCoolTime"),
    ValueField("ship_management_range", "f", "shipManagementRange"),
    ValueField("barter_range", "f", "barterRange"),
    ValueField("reset_cool_time", "B", "resetCoolTime"),
    ValueField("unknown_15", "B"),
    ValueField("max_exchange_count", "I", "maxExchangeCount"),
    ValueField("over_max_count", "I", "overMaxCount"),
    ValueField("max_reset_count", "I", "maxResetCount"),
    ValueField("barter_reset_time", "H", "barterResetTime"),
    ValueField("discount_rate", "I", "discountRate"),
    ValueField("add_reset_count", "I", "addResetCount"),
    ValueField("reset_need_count", "I", "resetNeedCount"),
    ValueField("time_discount", "I", "timeDiscount"),
    ValueField("time_discount_limit", "I", "timeDiscountLimit"),
    ValueField("sub_employee_exp", "I", "subEmployeeExp"),
    ValueField("unknown_3c", "I"),
    ValueField("sub_trade_exp", "I", "subTradeExp"),
    *unknown_fields((0x44, "I"), (0x48, "I")),
)
# Layout 4 has no barter_reset_time. Layout 3 has no unknown_48 either.
# Layout 2 ends after add_reset_count and Layout 1 after over_max_count.
_GREAT_SEA_OPTION_LAYOUT_4_FIELDS = without_fields(_GREAT_SEA_OPTION_FIELDS, "barter_reset_time")
_GREAT_SEA_OPTION_LAYOUT_3_FIELDS = without_fields(_GREAT_SEA_OPTION_LAYOUT_4_FIELDS, "unknown_48")
_GREAT_SEA_OPTION_LAYOUT_2_FIELDS = fields_through(_GREAT_SEA_OPTION_LAYOUT_3_FIELDS, "add_reset_count")
_GREAT_SEA_OPTION_LAYOUT_1_FIELDS = fields_through(_GREAT_SEA_OPTION_FIELDS, "over_max_count")


def _great_sea_option(fields: tuple[ValueField, ...], clients: ClientRange) -> ValueTable:
    return ValueTable("greatseaoption.bss", fields, clients=(clients,))


_GREAT_SEA_OPTION = replace(
    _great_sea_option(_GREAT_SEA_OPTION_FIELDS, ClientRange(2717)),
    older_layouts=(
        _great_sea_option(_GREAT_SEA_OPTION_LAYOUT_4_FIELDS, ClientRange(1313, 2709)),
        _great_sea_option(_GREAT_SEA_OPTION_LAYOUT_3_FIELDS, ClientRange(1304, 1311)),
        _great_sea_option(_GREAT_SEA_OPTION_LAYOUT_2_FIELDS, ClientRange(1267, 1292)),
        _great_sea_option(_GREAT_SEA_OPTION_LAYOUT_1_FIELDS, ClientRange(1239, 1261)),
    ),
)


GREAT_SEA_TABLES: tuple[ValueTable, ...] = (
    ValueTable(
        "greatsea.bss",
        (
            MAP_COLOR,
            *unknown_fields((0x03, "B"), (0x04, "3s"), (0x07, "B")),
            ValueField("x", "f", "x"),
            ValueField("y", "f", "y"),
            ValueField("z", "f", "z"),
            ValueField("magnification", "f", "magnification"),
            ValueField(
                "vehicle_types",
                "B",
                "vehicleTypes",
                display=vehicle_type_text,
                is_counted_list=True,
                count_fmt="Q",
            ),
            ValueField("restricted_area_state", "B", "restrictedAreaState"),
            ValueField("wind_impact", "I", "windImpact"),
        ),
        RowCount.COUNTED,
        count_key="mapColors",
    ),
    _GREAT_SEA_OPTION,
    # The Epheria Carracks that can turn back into their Ship License, with
    # the silver fee of ToClient_oceanShipChangeItemFeeMoney().
    with_narrow_keys(
        ValueTable(
            "oceanshipchangeitemstaticstatus.bss",
            (CHARACTER_KEY, ITEM_ID),
            RowCount.COUNTED,
            count_key="ships",
            head=(ValueField("fee_money", "I", "feeMoney"),),
        ),
        2703,
    ),
)
