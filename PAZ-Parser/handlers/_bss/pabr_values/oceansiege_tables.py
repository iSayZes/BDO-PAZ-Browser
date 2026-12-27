"""Layouts of the ocean siege (Blue Battlefield) tables that fit the PABR value tables.

`oceansiegereward.bss` and `oceansiegereviveposition.bss` nest their lists
and have their own handlers.
"""

from __future__ import annotations

from dataclasses import replace

from _common.client_versions import ClientRange
from .fields import MAP_COLORS
from .layout import RowCount, ValueField, ValueTable, unknown_fields, without_fields
from .oceansiege_names import siege_days_text
from .rosewar_names import region_text
from .siege_fields import limit_member_count_fields, stat_limit_fields, territory_key_field


# Where the limit block starts in the row, after the three territory keys.
_STAT_LIMITS_AT = 0x06

_TERRITORY_OPTION = ValueTable(
    "oceansiegeterritoryoption.bss",
    (
        territory_key_field("territory_key_1", "territory1"),
        territory_key_field("territory_key_2", "territory2"),
        territory_key_field("console_territory_key", "consoleTerritory"),
        *stat_limit_fields(_STAT_LIMITS_AT),
        *unknown_fields(
            *((offset, "f") for offset in range(0x32, 0x3E, 4)),
            *((offset, "I") for offset in range(0x3E, 0x4E, 4)),
            (0x4E, "34s"),
            (0x70, "I"),
            (0x74, "I"),
            *((offset, "f") for offset in range(0x78, 0x88, 4)),
        ),
        *limit_member_count_fields(),
        ValueField("start_days", "I", "startDays", is_counted_list=True, list_display=siege_days_text),
    ),
    RowCount.COUNTED,
    count_key="oceanSiegeGroups",
    clients=(ClientRange(3342),),
)
# Layout 1 has one territory key.
_TERRITORY_OPTION = replace(
    _TERRITORY_OPTION,
    older_layouts=(
        replace(
            _TERRITORY_OPTION,
            fields=without_fields(_TERRITORY_OPTION.fields, "territory_key_2", "console_territory_key"),
            clients=(ClientRange(3125, 3335),),
        ),
    ),
)


OCEAN_SIEGE_TABLES: tuple[ValueTable, ...] = (
    ValueTable(
        "oceansiegeinfo.bss",
        (
            *MAP_COLORS,
            ValueField("region_keys", "H", "regionKeys", display=region_text, is_counted_list=True),
            # The value the worldmapoceansiegeregionforconquest.bss grid cells store (worldmapgrid_bss.md).
            ValueField("area_number", "H", "areaNumber"),
        ),
        RowCount.COUNTED,
        count_key="mapColors",
    ),
    _TERRITORY_OPTION,
)
