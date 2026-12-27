"""Layouts of the small option tables, one entry per file.

The layout types are in `layout.py`. Each file's doc is
`docs/file-formats/bss/<stem>_bss.md`; field names follow the doc, and
`unknown_*` fields get no column.
"""

from __future__ import annotations

from dataclasses import replace

from _common.client_versions import ClientRange
from _common.item_key import item_name_tagged
from _common.rate import rate_percent
from _common.town import town_name
from .fields import CHARACTER_KEY, ITEM_ID, MAP_COLOR_DUP, MAP_COLOR_KEY, TITLE_ID, with_narrow_keys
from .layout import Framing, IconLookup, NameLookup, RowCount, TextRef, ValueField, ValueTable, unknown_fields
from .names import (
    aura_name,
    calamity_number,
    cooldown_cut,
    duration_seconds,
    item_icon_path,
    packed_quest_text,
    packed_quest_title,
    rate_bonus,
    skill_key_name,
    utc_time,
    vehicle_skill_name,
)
from .abyssone_tables import ABYSS_ONE_TABLES
from .autochess_tables import AUTO_CHESS_TABLES
from .battleroyale_tables import BATTLE_ROYALE_TABLES
from .client_tables import CLIENT_TABLES
from .edania_tables import EDANIA_TABLES
from .enchantshop_tables import ENCHANT_SHOP_TABLES
from .fuelinsert_tables import FUEL_INSERT_TABLES
from .greatsea_tables import GREAT_SEA_TABLES
from .guild_tables import GUILD_TABLES
from .hardcore_tables import HARDCORE_TABLES
from .instancefield_tables import INSTANCE_FIELD_TABLES
from .item_tables import ITEM_TABLES
from .lifeskill_tables import LIFE_SKILL_TABLES
from .majorsiege_tables import MAJOR_SIEGE_TABLES
from .oceansiege_tables import OCEAN_SIEGE_TABLES
from .older_client_tables import OLDER_CLIENT_TABLES
from .personalmonster_tables import PERSONAL_MONSTER_TABLES
from .pvp_tables import PVP_TABLES
from .rosewar_tables import ROSE_WAR_TABLES
from .scene_tables import SCENE_TABLES
from .server_tables import SERVER_TABLES
from .servant_tables import SERVANT_TABLES
from .shadowarena_tables import SHADOW_ARENA_TABLES
from .siege_tables import SIEGE_TABLES
from .siegeobject_tables import SIEGE_OBJECT_TABLES
from .siegeoption_tables import SIEGE_OPTION_TABLES
from .ui_tables import UI_TABLES
from .workertrade_tables import WORKER_TRADE_TABLES
from .world_tables import WORLD_TABLES

__all__ = [
    "VALUE_TABLES",
    "SIEGE_STAGE_COUNT",
    "Framing",
    "IconLookup",
    "NameLookup",
    "RowCount",
    "TextRef",
    "ValueField",
    "ValueTable",
]


# The SiegeStage_0 to SiegeStage_6 columns of siegemercenarylimitcount.bss.
SIEGE_STAGE_COUNT = 7


# musicoption_bss.md: Layout 2 adds unknown_08 after the distance.
_MUSIC_OPTION_LAYOUT_1 = ValueTable(
    "musicoption.bss",
    (ValueField("playable_distance", "f", "playableDistance"),),
    clients=(ClientRange(1348, 2372),),
)
_MUSIC_OPTION = replace(
    _MUSIC_OPTION_LAYOUT_1,
    fields=(*_MUSIC_OPTION_LAYOUT_1.fields, ValueField("unknown_08", "8s")),
    clients=(ClientRange(2378),),
    older_layouts=(_MUSIC_OPTION_LAYOUT_1,),
)


# plundergamestaticstatus_bss.md: the silver price of taking a dislike vote back, 0 on every client, in a bare file up to client 794.
_PLUNDER_GAME = ValueTable(
    "plundergamestaticstatus.bss",
    (ValueField("decreased_dislike_price", "q", "decreasedDislikePrice"),),
    clients=(ClientRange(805, 2468),),
)


# interaction_bss.md: Layout 1 is Layout 2 without the PABR frame.
_INTERACTION_PABR = with_narrow_keys(
    ValueTable(
        "interaction.bss",
        (
            ValueField("interaction_type", "B", "interactionType"),
            ValueField("condition", "I"),
            # The item the interaction uses; interaction_bss.md Notes.
            ValueField(
                "execute",
                "I",
                "execute",
                NameLookup("item_name", "item", item_name_tagged, is_tagged=True),
                IconLookup("icon_path", "icon", item_icon_path),
            ),
            CHARACTER_KEY,
        ),
        RowCount.COUNTED,
    ),
    805,
)
_INTERACTION = replace(
    _INTERACTION_PABR,
    older_layouts=(
        *_INTERACTION_PABR.older_layouts,
        replace(_INTERACTION_PABR.older_layouts[0], framing=Framing.BARE, clients=(ClientRange(517, 794),)),
    ),
)

# The meaning of the values is open, so a layout names them by offset.
_SOLARE_ETC_FIELDS = unknown_fields((0x00, "f"), (0x04, "f"), (0x08, "f"), (0x0C, "f"), (0x10, "f"))


VALUE_TABLES: tuple[ValueTable, ...] = (
    ValueTable(
        "barterresetoption.bss",
        (
            ValueField("general_barter", "I", "generalBarter", is_counted_list=True),
            ValueField("material_barter", "I", "materialBarter", is_counted_list=True),
        ),
    ),
    ValueTable("cashproduct_newbieproduct.bss", (ValueField("product_id", "I", "productId"),)),
    ValueTable(
        "cultivationevent.bss",
        (ValueField("cultivation_event_type", "h", "cultivationEventType"),),
        RowCount.COUNTED,
    ),
    ValueTable(
        "elementalstat.bss",
        (
            ValueField("element_type", "B", "elementType", NameLookup("aura", "aura", aura_name)),
            ValueField("ap_per_orb", "I", "apPerOrb"),
            ValueField("dp_per_orb", "I", "dpPerOrb"),
            ValueField("stat_points_per_orb", "I", "statPointsPerOrb"),
            ValueField("element_type_dup", "B"),
        ),
        RowCount.COUNTED,
        Framing.BARE,
        "blackShrineAuras",
    ),
    # The item slots of the sailor windows, as ToClient_getRecoveryItemCount()
    # and ToClient_getResurrectionItemCount() return them.
    ValueTable(
        "employeeloyalismitemetc.bss",
        (
            ValueField("recovery_item_count", "q", "recoveryItemCount"),
            ValueField("resurrection_item_count", "q", "resurrectionItemCount"),
        ),
    ),
    # Every house character: node houses, guild houses and villas (householdlist_bss.md).
    with_narrow_keys(
        ValueTable("householdlist.bss", (CHARACTER_KEY,), RowCount.COUNTED, count_key="houseCharacters"),
        1096,
    ),
    ValueTable(
        "icefisingregionstaticstatus.bss",
        (
            ValueField("region_key", "H", "regionKey", NameLookup("region_name", "region", town_name)),
            ValueField("mini_game_group_index", "H", "miniGameGroup"),
        ),
        RowCount.TO_TABLE_START,
    ),
    ValueTable("instanceetcoption.bss", (ValueField("unknown_04", "I"), ValueField("unknown_08", "I"))),
    _INTERACTION,
    ValueTable("maidactoroption.bss", (ValueField("unknown_04", "B"), ValueField("unknown_05", "B"))),
    ValueTable(
        "morninglandoption.bss",
        (
            ValueField("stat_reset_cost", "Q", "statResetCost"),
            ValueField("light_orb_reset_cost", "Q", "lightOrbResetCost"),
            ValueField("weekly_clear_limit", "B", "weeklyClearLimit"),
        ),
        framing=Framing.BARE,
    ),
    _MUSIC_OPTION,
    ValueTable(
        "othertownnotmovableitem.bss",
        (
            ITEM_ID,
        ),
        RowCount.COUNTED,
        Framing.BARE,
        "notMovableItems",
    ),
    ValueTable("petfeedcount.bss", (ValueField("feed_item_count", "I", "feedItemCount"),)),
    ValueTable(
        "petleaderbuff.bss",
        (
            ValueField("pet_tier", "B", "petTier"),
            ValueField("unknown_01", "B"),
            ValueField("leader_buff_rate", "I", "lootCooldown", display=cooldown_cut),
        ),
        RowCount.COUNTED,
        Framing.BARE,
        "petTiers",
    ),
    with_narrow_keys(
        ValueTable(
            "servantchecktitle.bss",
            (
                ValueField("unknown_04", "H"),
                TITLE_ID,
                CHARACTER_KEY,
            ),
        ),
        2138,
    ),
    ValueTable("servantwhistledistance.bss", (ValueField("unknown_04", "2s"),)),
    ValueTable(
        "siegemercenarylimitcount.bss",
        tuple(ValueField(f"siege_stage_{stage}", "I", f"siegeStage{stage}") for stage in range(SIEGE_STAGE_COUNT)),
    ),
    ValueTable(
        "snowboardcourseinfo.bss",
        (MAP_COLOR_KEY, *unknown_fields((0x04, "B")), MAP_COLOR_DUP),
        RowCount.COUNTED,
        count_key="mapColors",
    ),
    ValueTable(
        "solareetcoptionstaticstatus.bss",
        _SOLARE_ETC_FIELDS,
        framing=Framing.BARE,
        clients=(ClientRange(3086),),
        older_layouts=(
            ValueTable(
                "solareetcoptionstaticstatus.bss",
                _SOLARE_ETC_FIELDS[:3],
                framing=Framing.BARE,
                clients=(ClientRange(2900, 3062),),
            ),
        ),
    ),
    with_narrow_keys(ValueTable("timeattackranking.bss", (CHARACTER_KEY,), RowCount.COUNTED), 1220),
    ValueTable(
        "vehicletrainingskill.bss",
        (ValueField("skill_key", "B", "skillId", NameLookup("skill_name", "skill", vehicle_skill_name)),),
        RowCount.COUNTED,
    ),
    ValueTable(
        "voxelregionskillstaticstatusmanager.bss",
        (
            ValueField("unknown_00", "B"),
            ValueField("skill_key", "I", "skillId", NameLookup("skill_name", "skill", skill_key_name)),
        ),
        RowCount.COUNTED,
    ),
    ValueTable(
        "elementalserverbuff.bss",
        (
            ValueField("calamity_level", "B", "calamity", display=calamity_number),
            ValueField("calamity_level_dup", "B"),
            ValueField("sun_blessing_ap", "f", "sunBlessingAp"),
            ValueField("moon_blessing_dp", "f", "moonBlessingDp"),
            ValueField("earth_blessing_drop_rate", "I", "earthBlessingDropRate", display=rate_bonus),
            ValueField("buff_duration", "I", "buffDuration", display=duration_seconds),
            ValueField("unknown_12", "I"),
        ),
        RowCount.COUNTED,
        Framing.BARE,
    ),
    ValueTable(
        "olviaacademyseasonss.bss",
        (
            ValueField("season_no", "I", "academyClass"),
            ValueField("start_time", "Q", "startTime", display=utc_time),
            ValueField("graduation_time", "Q", "graduationTime", display=utc_time),
            ValueField("close_time", "Q", "closeTime", display=utc_time),
            ValueField("end_time", "Q", "endTime", display=utc_time),
            ValueField(
                "enter_quest",
                "I",
                "enterQuestId",
                NameLookup("enter_quest_title", "enterQuest", packed_quest_title),
                display=packed_quest_text,
            ),
            ValueField(
                "graduation_quest",
                "I",
                "graduationQuestId",
                NameLookup("graduation_quest_title", "graduationQuest", packed_quest_title),
                display=packed_quest_text,
            ),
            TITLE_ID,
        ),
        framing=Framing.BARE,
        count_key="academyClasses",
    ),
    ValueTable(
        "petupgrade.bss",
        (
            ValueField("pet_tier", "B", "petTier"),
            ITEM_ID,
            ValueField("item_count", "Q", "itemCount"),
            ValueField("success_rate", "I", "successRate", display=rate_percent),
            ValueField("unknown_11", "I"),
            ValueField("pet_tier_dup", "B"),
        ),
        RowCount.COUNTED,
        Framing.BARE,
        "petTiers",
    ),
    *ROSE_WAR_TABLES,
    *GUILD_TABLES,
    *HARDCORE_TABLES,
    *INSTANCE_FIELD_TABLES,
    *PVP_TABLES,
    *OCEAN_SIEGE_TABLES,
    *EDANIA_TABLES,
    *SIEGE_TABLES,
    *MAJOR_SIEGE_TABLES,
    *SIEGE_OBJECT_TABLES,
    *GREAT_SEA_TABLES,
    *ABYSS_ONE_TABLES,
    *WORLD_TABLES,
    *SERVER_TABLES,
    *CLIENT_TABLES,
    *PERSONAL_MONSTER_TABLES,
    *UI_TABLES,
    *SERVANT_TABLES,
    *LIFE_SKILL_TABLES,
    *ITEM_TABLES,
    *ENCHANT_SHOP_TABLES,
    *SCENE_TABLES,
    *SIEGE_OPTION_TABLES,
    *WORKER_TRADE_TABLES,
    *SHADOW_ARENA_TABLES,
    *AUTO_CHESS_TABLES,
    *BATTLE_ROYALE_TABLES,
    *FUEL_INSERT_TABLES,
    replace(
        _PLUNDER_GAME,
        older_layouts=(replace(_PLUNDER_GAME, framing=Framing.BARE, clients=(ClientRange(683, 794),)),),
    ),
    *OLDER_CLIENT_TABLES,
)
