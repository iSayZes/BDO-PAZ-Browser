"""Layouts of the mount tables that fit the PABR value tables.

Each file's doc is `docs/file-formats/bss/<stem>_bss.md`. The names follow the
sheets of the version 1784 server datasheets:
`HorseRace_CourseSpeed` (`horsemap.bss`), `ServantFantasy_Table`
(`servantfantasymix.bss`), `VehicleTrainingSkill_Item_Table`
(`vehicletraining.bss`) and `VehicleTypeName_Table` (`vehicletypename.bss`).
`delegateservant.bss` has no sheet; its view follows the Pearl Shop getter
`getDelegateServantKey(servantKind)` of the client Lua.
"""

from __future__ import annotations

from dataclasses import replace

from _common.character import character_name
from _common.character_key import WIDE_KEY_CLIENT
from _common.client_versions import ClientRange
from _common.rate import rate_percent
from .fields import CHARACTER_KEY, CHARACTER_NAME, ITEM_KEY, MAP_COLORS, item_field, with_narrow_keys
from .layout import NameLookup, RowCount, TextRef, ValueField, ValueTable
from .names import vehicle_skill_name
from .servant_names import servant_kind_text


def _character_key(prefix: str, column: str) -> ValueField:
    """A character key with its LOC name, as `<prefix>_character_key`."""
    return ValueField(
        f"{prefix}_character_key",
        "I",
        f"{column}Id",
        NameLookup(f"{prefix}_character_name", column, character_name),
    )


_FANTASY_PARENTS = (_character_key("male", "maleCharacter"), _character_key("female", "femaleCharacter"))
_FANTASY_RESULT = (
    ValueField("result_character_count", "I", "resultCharacterCount"),
    _character_key("upgrade", "upgradeCharacter"),
    ValueField("upgrade_rate", "I", "upgradeRate", display=rate_percent),
)
# Layout 2 with its u32 character keys, and Layout 1 with u16 ones.
_FANTASY_MIX_WITHOUT_ITEM = with_narrow_keys(
    ValueTable(
        "servantfantasymix.bss",
        (*_FANTASY_PARENTS, *_FANTASY_RESULT),
        RowCount.COUNTED,
        count_key="fantasyMixPairs",
    ),
    1433, "male_character_key", "female_character_key", "upgrade_character_key",
)
# Client 3569 added the item a pair costs, and the portrait of each character after the rows.
# The portraits are one list for the whole file, so they get no column in the table of pairs.
_FANTASY_MIX = replace(
    _FANTASY_MIX_WITHOUT_ITEM,
    fields=(
        *_FANTASY_PARENTS,
        item_field("need_item_key"),
        ValueField("need_item_max_count", "q", "itemCount"),
        *_FANTASY_RESULT,
    ),
    tail=(ValueField("portraits", "II", is_counted_list=True, text=TextRef("portrait_texture_ids")),),
    clients=(ClientRange(3569),),
    older_layouts=(
        replace(_FANTASY_MIX_WITHOUT_ITEM, clients=(ClientRange(WIDE_KEY_CLIENT, 3561),), older_layouts=()),
        *_FANTASY_MIX_WITHOUT_ITEM.older_layouts,
    ),
)

SERVANT_TABLES: tuple[ValueTable, ...] = (
    ValueTable(
        "horsemap.bss",
        (
            *MAP_COLORS,
            ValueField("horse_speed_apply_rate", "I", "horseSpeedApplyRate", display=rate_percent),
        ),
        RowCount.COUNTED,
        count_key="mapColors",
    ),
    _FANTASY_MIX,
    with_narrow_keys(
        ValueTable(
            "delegateservant.bss",
            (CHARACTER_KEY,),
            RowCount.TO_TABLE_START,
            count_key="servantKinds",
            index_column="servantKind",
            index_display=servant_kind_text,
        ),
        1230,
    ),
    ValueTable(
        "vehicletraining.bss",
        (
            ITEM_KEY,
            ValueField("item_key_dup", "I"),
            ValueField("skill_key", "B", "skillId", NameLookup("skill_name", "skill", vehicle_skill_name)),
            ValueField("experience", "I", "experience"),
            ValueField("desc_ref", "I", text=TextRef("desc_kr", "description")),
            ValueField("unknown_11", "I"),
        ),
        RowCount.COUNTED,
        count_key="trainingItems",
    ),
    ValueTable(
        "vehicletypename.bss",
        (
            ValueField("character_key", "I", "characterId", CHARACTER_NAME),
            ValueField("vehicle_type_name_ref", "I", text=TextRef("vehicle_type_name", "vehicleTypeName")),
        ),
        RowCount.COUNTED,
        count_key="vehicleCharacters",
    ),
)
