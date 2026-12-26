"""Layouts of the two fuel insertion tables; client 3458 is the last with the files."""

from __future__ import annotations

from _common.character import character_name
from _common.client_versions import ClientRange
from _common.town import town_name
from .guild_names import reward_item_text
from .layout import RowCount, ValueField, ValueTable
from .table_fields import Fields, character, number, with_layouts


_LIST_SEPARATOR = ", "


def _regions_text(region_keys: list[int]) -> str:
    """Each region's LOC name, or its key when LOC has none."""
    return _LIST_SEPARATOR.join(town_name(key) or str(key) for key in region_keys)


def _characters_text(character_keys: list[int]) -> str:
    """Each character's LOC name, or its key when LOC has none."""
    return _LIST_SEPARATOR.join(character_name(key) or str(key) for key in character_keys)


def _character_fields(reward_fmt: str) -> Fields:
    """A row of `fuelinsertcharacterstaticstatus.bss`, whose two rewards client 2726 widened to u32."""
    return (
        number("type", "B", "fuelInsertType"),
        number("success_reward", reward_fmt, "successReward"),
        number("fail_reward", reward_fmt, "failReward"),
        number("max_count", "q", "maxCount"),
        number("expiration_date", "q", "expirationSeconds"),
        character("character_key", "character"),
        number("check_fuel_time", "q", "checkFuelTime"),
        ValueField("check_desert_regions", "H", "desertRegions", is_counted_list=True, list_display=_regions_text),
        ValueField("check_characters", "H", "checkCharacters", is_counted_list=True, list_display=_characters_text),
    )


FUEL_INSERT_TABLES: tuple[ValueTable, ...] = (
    with_layouts(
        "fuelinsertstaticstatus.bss",
        (
            (
                (
                    ValueField("fuels", "Iq", "fuels", display=reward_item_text, is_counted_list=True),
                    character("character_key", "character"),
                ),
                ClientRange(1565, 3458),
            ),
        ),
        RowCount.COUNTED,
    ),
    with_layouts(
        "fuelinsertcharacterstaticstatus.bss",
        ((_character_fields("I"), ClientRange(2726, 3458)), (_character_fields("H"), ClientRange(1565, 2717))),
        RowCount.COUNTED,
    ),
)
