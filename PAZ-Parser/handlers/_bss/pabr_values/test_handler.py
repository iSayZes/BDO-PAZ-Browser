from __future__ import annotations

import json
import math
import re
import contextlib
import struct
from collections.abc import Callable
from dataclasses import replace
from pathlib import Path
from typing import Any

import pytest

from bdo_models import PazEntry
from bdo_preview import set_handler_client
from tests.fixtures import load_binary_fixture
from tests.framework import (
    CaseInput,
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    RangeTest,
    SchemaTest,
    TargetTest,
    case_id,
    header_count,
    run_case,
)

from _common.pa_text import pa_key
from _dbss.cashproduct.parser import parse_cashproductoffset_records
from _dbss.pet.parser import parse_pet_records
from .handler import VALUE_BYTES_FIELD, PabrValuesBssHandler
from .layout import fields_through, without_fields
from .names import ELEMENT_TYPE_NAMES, aura_name, utc_time
from .parser import PABR_VALUES_START, parse_value_rows, parse_value_table
from .rosewar_names import ROSE_WAR_SKILL_TYPES, ROSE_WAR_TEAMS, schedule_text, skill_type_text, team_text
from .tables import VALUE_TABLES, Framing, IconLookup, NameLookup, RowCount, TextRef, ValueField, ValueTable


_U32 = struct.Struct("<I")
_TABLE_START_AT = -8
_TABLES = {value_table.file_name: value_table for value_table in VALUE_TABLES}
_NEWBIE_PRODUCT = "cashproduct_newbieproduct.bss"
_ELEMENTAL_STAT = "elementalstat.bss"
_PET_LEADER_BUFF = "petleaderbuff.bss"
_SOLARE_ETC_OPTION = "solareetcoptionstaticstatus.bss"
_BARTER_RESET = "barterresetoption.bss"
# Stored pet tier of Tier 5, the tier an alpha pet has (petleaderbuff_bss.md).
_TIER_5 = 4
# A cooldown cut on the 1,000,000 = 100% scale.
_FULL_RATE = 1_000_000
_ARCHAEOLOGISTS_MAP = 16019
_ELEMENTAL_SERVER_BUFF = "elementalserverbuff.bss"
_OLVIA_SEASON = "olviaacademyseasonss.bss"
_PET_UPGRADE = "petupgrade.bss"
# Stored pet tier of Tier 4, the tier that trains into Tier 5 (petupgrade_bss.md).
_TIER_4 = 3
_ROYAL_PLUME = 59376
# Packed quest IDs (quest_id << 16 | quest_chain_id) of 2308/1 and 2309/1.
_FIRST_STEPS_IN = 1 << 16 | 2308
_GRADUATION_WITH_HONOR = 1 << 16 | 2309
_EN_LANG = Path(__file__).parent / "lang" / "en.json"
_ROSE_WAR_MONSTER = "rosewarfiercebattlemonsterstaticstatus.bss"
_ROSE_WAR_NODE = "rosewarfiercebattlenodestaticstatus.bss"
_ROSE_WAR_GIMMICK = "rosewargimicfiercebattlebuffstaicstatus.bss"
_ROSE_WAR_STATIC = "rosewarstaticstatus.bss"
_ROSE_WAR_SKILL = "rosewarskillstaticstatus.bss"
_ROSE_WAR_TEAM_NO = "rosewarteamnostaticstatus.bss"
# Faded Relic, the neutral character of sanctum 1, and Mysterious Statue, of the gimmick sanctums.
_FADED_RELIC = 21811
_MYSTERIOUS_STATUE = 21699
_COMMAND_TO_GATHER = 65070
# Tables with keys the client has no name for: vehicletypename.bss
# (31036 NationElephant and 11 more of its 112 rows on client 3482, in no characterstatic.dbss) and
# abyssonecoin.bss (map 4071 on client 3561, in no fieldinfo.bss).
_KEYS_WITHOUT_NAME = frozenset({"vehicletypename.bss", "abyssonecoin.bss"})


def _values_start(value_table: ValueTable) -> int:
    return PABR_VALUES_START if value_table.framing is Framing.PABR else 0


def _row_count_at(value_table: ValueTable) -> int:
    """Where the u32 row count sits: after the fixed-size head fields."""
    head_size = struct.calcsize("<" + "".join(field.fmt for field in value_table.head))
    return _values_start(value_table) + head_size


def _layout_that_reads(data: bytes, value_table: ValueTable) -> ValueTable:
    """The newest layout of `value_table` that reads the file."""
    for layout in value_table.layouts:
        with contextlib.suppress(ValueError):
            parse_value_table(data, replace(layout, older_layouts=()))
            return layout
    raise AssertionError(f"no layout of {value_table.file_name} reads the file")


def _rows_to_table_start(value_table: ValueTable) -> Callable[[CaseInput], int]:
    """The fixed-size rows of `value_table` between the magic and the trailer's `table_start`."""

    def declared(source: CaseInput) -> int:
        layout = _layout_that_reads(source.data, value_table)
        row_size = struct.calcsize("<" + "".join(field.fmt for field in layout.fields))
        (table_start,) = _U32.unpack_from(source.data, _TABLE_START_AT)
        return (table_start - PABR_VALUES_START) // row_size

    return declared


def _lookups(value_table: ValueTable) -> list[NameLookup]:
    """The name lookups of a table: of its key fields, then of its strings."""
    fields = value_table.all_fields
    keys = [field.lookup for field in fields if field.lookup is not None]
    texts = [field.text.lookup for field in fields if field.text is not None and field.text.lookup is not None]
    return keys + texts


def _lookup_fields(value_table: ValueTable) -> list[str]:
    return [lookup.field for lookup in _lookups(value_table)]


def _required_keys(value_table: ValueTable) -> list[str]:
    keys = [field.name for field in value_table.all_fields] + _lookup_fields(value_table)
    keys += [pa_key(lookup.field) for lookup in _lookups(value_table) if lookup.is_tagged]
    keys += [field.icon.field for field in value_table.all_fields if field.icon is not None]
    keys += [field.text.field for field in value_table.all_fields if field.text is not None]
    if not value_table.has_named_field:
        keys.append(VALUE_BYTES_FIELD)
    return keys


def _count_tests(value_table: ValueTable) -> list[Any]:
    if value_table.rows is RowCount.COUNTED:
        return [DeclaredCountTest(declared=header_count(offset=_row_count_at(value_table)))]
    if value_table.rows is RowCount.TO_TABLE_START:
        return [DeclaredCountTest(declared=_rows_to_table_start(value_table))]
    return [DeclaredCountTest(declared=lambda _source: 1)]


# Identity anchors: keys and the LOC names they resolve to.
_TARGETS: dict[str, list[TargetTest]] = {
    _ELEMENTAL_STAT: [
        TargetTest(col="element_type", value=0, expected={"aura": "Sun Aura"}),
        TargetTest(col="element_type", value=1, expected={"aura": "Moon Aura"}),
        TargetTest(col="element_type", value=2, expected={"aura": "Earth Aura"}),
    ],
    "interaction.bss": [
        # InteractionType_Awake (CppEnums.InteractionType 61) on both Offin characters.
        TargetTest(col="character_key", value=23751, expected={"interaction_type": 61, "character_name": "Mirumok Watcher Offin"}),
        TargetTest(col="character_key", value=23767, expected={"interaction_type": 61, "character_name": "Mirumok Destroyer Offin"}),
    ],
    "householdlist.bss": [
        # A guild house and a villa, which houseinfo.bss does not hold.
        TargetTest(col="character_key", value=2110, expected={"character_name": "Velia Guild House"}),
        TargetTest(col="character_key", value=3371, expected={"character_name": "Kunid's Villa"}),
    ],
    "othertownnotmovableitem.bss": [
        TargetTest(col="item_id", value=_ARCHAEOLOGISTS_MAP, expected={"item_name": "Archaeologist's Map"}),
    ],
    _PET_LEADER_BUFF: [TargetTest(col="pet_tier", value=_TIER_5, expected={"pet_tier": _TIER_5})],
    "servantchecktitle.bss": [
        TargetTest(
            col="title_id",
            value=2705,
            expected={"title_name": "Captain Epheria", "character_key": 31020, "character_name": "Epheria Galleon"},
        ),
    ],
    "timeattackranking.bss": [
        TargetTest(col="character_key", value=23751, expected={"character_name": "Mirumok Watcher Offin"}),
        TargetTest(col="character_key", value=24385, expected={"character_name": "Transcended Kzarka"}),
    ],
    "vehicletrainingskill.bss": [
        TargetTest(col="skill_key", value=49, expected={"skill_name": "Skill"}),
        TargetTest(col="skill_key", value=50, expected={"skill_name": "Elegance"}),
        TargetTest(col="skill_key", value=51, expected={"skill_name": "Strength"}),
    ],
    "voxelregionskillstaticstatusmanager.bss": [
        # skill_no 42501 and 42502, level 1.
        TargetTest(col="skill_key", value=0xA6050001, expected={"skill_name": "All-Consuming Heat"}),
        TargetTest(col="skill_key", value=0xA6060001, expected={"skill_name": "Dead Soul's Chill"}),
    ],
    _OLVIA_SEASON: [
        TargetTest(
            col="enter_quest",
            value=_FIRST_STEPS_IN,
            expected={
                "enter_quest_title": "[Olvia Academy] Your First Steps In",
                "graduation_quest": _GRADUATION_WITH_HONOR,
                "graduation_quest_title": "[Olvia Academy] Graduation with Honor",
            },
        ),
    ],
    _PET_UPGRADE: [
        TargetTest(col="pet_tier", value=_TIER_4, expected={"item_id": _ROYAL_PLUME, "item_name": "Royal Plume"}),
    ],
    _ROSE_WAR_MONSTER: [
        TargetTest(
            col="fierce_battle_key",
            value=1,
            expected={"name_kr": "오네트 제1성소", "neutral_character_key": _FADED_RELIC, "neutral_character_name": "Faded Relic"},
        ),
    ],
    _ROSE_WAR_GIMMICK: [
        TargetTest(col="gimmick_character_key", value=_MYSTERIOUS_STATUE, expected={"gimmick_character_name": "Mysterious Statue"}),
    ],
    "rosewarkillnamescoretagstaticstatus.bss": [
        TargetTest(col="title_key", value="LUA_ROSEWAR_CHARTITLE_RANK_6", expected={"title": "Champion"}),
        TargetTest(col="title_key", value="LUA_ROSEWAR_CHARTITLE_RANK_3", expected={"title": "Hero"}),
    ],
    "rosewarnodemonsterinfostaicstatus.bss": [
        TargetTest(
            col="character_key",
            value=_FADED_RELIC,
            expected={
                "image_path": "UI_Artwork/ElfWar_Kama_N1.dds",
                "tooltip_image_path": "UI_Artwork/ElfWar_Kama_Neutral_Tooltip.dds",
            },
        ),
    ],
    _ROSE_WAR_SKILL: [
        # __eRoseWarSkillType_Bombard: King Griffon for Kamasylvia, Fugitive Khalk for O'dyllita.
        TargetTest(
            col="skill_type",
            value=3,
            expected={"kamasylvia_skill_no": 15282, "odyllita_skill_no": 15286, "kamasylvia_skill_name": "Powerful Attack"},
        ),
    ],
    _ROSE_WAR_STATIC: [
        TargetTest(
            col="kamasylvia_boss_character_key",
            value=21871,
            expected={"kamasylvia_boss_character_name": "Narchillan", "odyllita_boss_character_name": "Sephir"},
        ),
    ],
    _ROSE_WAR_TEAM_NO: [
        TargetTest(col="character_key", value=27356, expected={"character_name": "Lemoria Guards", "team_no": 0}),
        TargetTest(col="character_key", value=27351, expected={"character_name": "Ahib Spearmaiden", "team_no": 1}),
    ],
    # The first guild skill with a grade list on every client (GuildSpecialSkillRight_Table, client 1784).
    "guildspecialskillright.bss": [
        TargetTest(col="guild_skill_no", value=_COMMAND_TO_GATHER, expected={"skill_name": "Command to Gather"}),
    ],
    "guildmatchrank.bss": [TargetTest(col="rank", value=1, expected={"rank": 1})],
    # The Carrack the servant list offers the change for (Type_Carrack) and its Ship License.
    "oceanshipchangeitemstaticstatus.bss": [
        TargetTest(
            col="character_key",
            value=31045,
            expected={"character_name": "Epheria Carrack", "item_id": 49021, "item_name": "Ship License: Epheria Carrack"},
        ),
    ],
    # A storage town and the Abyssal Vein knowledge of its area.
    "abyssonewarehouse.bss": [
        TargetTest(
            col="region_key",
            value=32,
            expected={"region_name": "Heidel", "knowledge_key": 11347, "knowledge_name": "Abyssal Veins - Serendia"},
        ),
    ],
    # The first Edania castle (__eEdaniaRegion_Aetherion) and its node.
    "edanacastleinfostaicstatusmanager.bss": [
        TargetTest(
            col="node_key",
            value=2002,
            expected={"node_name": "Aetherion Castle", "mark_texture": "territorymark_Jordine_large"},
        ),
    ],
    # Level 1 of the Ancient Relic Crystal Summon Scroll, keyed level << 24 | item key.
    "bdobatchsummonmonsterss.bss": [
        TargetTest(
            col="summon_key",
            value=1 << 24 | 41583,
            expected={"item_key": 41583, "summon_level": 1, "item_name": "Ancient Relic Crystal Summon Scroll"},
        ),
    ],
    # The treasure guidebook's map and its GAME sheet description key.
    "treasureinfostaicstatusmanager.bss": [
        TargetTest(
            col="item_enchant_key",
            value=_ARCHAEOLOGISTS_MAP,
            expected={"item_name": "Archaeologist's Map", "desc_key": "LUA_TREASURE_GUIDEBOOK_ITEMDESC_MAP"},
        ),
    ],
    # The Balenos destination: Velia's node and Velia's knowledge card.
    "magnuseasyteleport.bss": [
        TargetTest(
            col="waypoint_key",
            value=1,
            expected={"node_name": "Velia", "name_key": "LUA_WORLDMAP_TERRITORYSTRING_0", "knowledge_name": "Velia"},
        ),
    ],
    # The first class character of the lobby (CharacterLobby_Table, client 1784).
    "characterlobby.bss": [TargetTest(col="character_key", value=1, expected={"character_name": "Warrior"})],
    # The ServantFantasy_Table row of client 1784: Arduanatt and Arduanatt make Mythical Arduanatt.
    "servantfantasymix.bss": [
        TargetTest(
            col="female_character_key",
            value=9889,
            expected={"male_character_name": "Arduanatt", "upgrade_character_key": 31539, "upgrade_character_name": "Mythical Arduanatt"},
        ),
    ],
    # The Pearl Shop shows Horse outfits on character 9909 (ServantKind 0).
    "delegateservant.bss": [TargetTest(col="index", value=0, expected={"character_key": 9909, "character_name": "Horse"})],
    "vehicletraining.bss": [
        TargetTest(col="item_key", value=50808, expected={"item_name": "Rainbow Gem Fruit", "skill_key": 49, "skill_name": "Skill"}),
    ],
    "vehicletypename.bss": [
        TargetTest(col="character_key", value=29805, expected={"character_name": "Ogre", "vehicle_type_name": "MonsterRideOgre"}),
    ],
    # The Enchant_Protect row of client 1784 (ItemKey 45077, ProtectType 1).
    "itemprotector.dbss": [TargetTest(col="item_key", value=45077, expected={"item_name": "J's Hammer of Loyalty"})],
    # Auto_Warehouse_Order_Filter row 3 of client 1784: ContentsEvent items, Vehicle classify, PetFeed.
    "itemmovedata.bss": [
        TargetTest(
            col="index",
            value=3,
            expected={"item_type": 10, "item_classify": 11, "contents_event_type": 13, "filter_name": "Exclude Pet Feed"},
        ),
    ],
    "autousebuffitemcategoryinfo.bss": [TargetTest(col="category_key", value=3, expected={"category_name": "Perfumes"})],
    "bootyitemlist.bss": [TargetTest(col="territory_key", value=0, expected={"territory_name": "Balenos"})],
    "marketsearchlist.bss": [
        TargetTest(col="item_key", value=44195, expected={"item_name": "Memory Fragment", "item_name_kr": "기억의 파편"}),
    ],
    # The Enchant_BlackStoneStack sheet of client 1784 keys its steps by Black Stone 16001.
    "enchant_blackstonestack.bss": [TargetTest(col="need_stack_item_key", value=16001, expected={"item_name": "Black Stone"})],
    # The first weekly group of the August 2021 Pearl spending event, also on client 1784.
    "pearlusedchallengegroup.bss": [
        TargetTest(
            col="main_challenge_key",
            value=2984,
            expected={"main_challenge_name": "[Event] Use 20,000 Pearls", "challenge_keys": [2981, 2982, 2983, 2984]},
        ),
    ],
}

_RANGES: dict[str, list[RangeTest]] = {
    # __eElementalStat_Sun, _Moon, _Land.
    _ELEMENTAL_STAT: [RangeTest(col="element_type", min_val=0, max_val=len(ELEMENT_TYPE_NAMES) - 1)],
    _PET_LEADER_BUFF: [RangeTest(col="leader_buff_rate", min_val=0, max_val=_FULL_RATE)],
    _ELEMENTAL_SERVER_BUFF: [RangeTest(col="earth_blessing_drop_rate", min_val=0, max_val=_FULL_RATE)],
    _ROSE_WAR_SKILL: [RangeTest(col="skill_type", min_val=1, max_val=len(ROSE_WAR_SKILL_TYPES))],
    _ROSE_WAR_TEAM_NO: [RangeTest(col="team_no", min_val=0, max_val=len(ROSE_WAR_TEAMS) - 1)],
    # The two ProtectType values of the Enchant_Protect sheet (client 1784).
    "itemprotector.dbss": [RangeTest(col="protect_type", min_val=0, max_val=1)],
}


def _case(value_table: ValueTable) -> HandlerCase:
    name = value_table.file_name
    lookup_fields = _lookup_fields(value_table)
    return HandlerCase(
        handler_name=name,
        data_file=name,
        companion_files={},
        loc_file="languagedata_en.loc" if lookup_fields else None,
        uses_loc=bool(lookup_fields),
        loc_fields=lookup_fields,
        internal_path=f"gamecommondata/binary/{name}",
        tests=[
            *_count_tests(value_table),
            *_RANGES.get(name, []),
            *_TARGETS.get(name, []),
        ],
    )


# A table the live client no longer ships has no fixture. Its own test module builds the bytes.
_LIVE_TABLES = [value_table for value_table in VALUE_TABLES if value_table.is_live]
CASES = {value_table.file_name: _case(value_table) for value_table in _LIVE_TABLES}
_RESULTS: dict[str, HandlerResult] = {}


def _result(name: str) -> HandlerResult:
    if name not in _RESULTS:
        _RESULTS[name] = run_case(replace(CASES[name], tests=[]))
    return _RESULTS[name]


def _render_table(value_table: ValueTable, records: list[dict]) -> str:
    handler = PabrValuesBssHandler(value_table)
    handler.lang = "en"
    return handler.render_records_page(records, 0, len(records))


def _render(name: str, records: list[dict]) -> str:
    return _render_table(_TABLES[name], records)


@pytest.mark.parametrize(
    ("name", "spec"),
    [pytest.param(name, spec, id=f"{name}-{case_id(spec)}") for name, case in CASES.items() for spec in case.tests],
)
def test_pabr_values(name: str, spec: Any) -> None:
    _result(name).check(spec)


@pytest.mark.parametrize("name", CASES)
def test_each_record_has_every_field_of_its_layout(name: str) -> None:
    result = _result(name)
    layout = _layout_that_reads(result.source.data, _TABLES[name])
    result.check(SchemaTest(required_keys=_required_keys(layout)))


def _named_values(value_table: ValueTable) -> list[tuple[str, NameLookup]]:
    """(record key of the looked-up value, its lookup) of every name lookup."""
    pairs = [(field.name, field.lookup) for field in value_table.all_fields if field.lookup is not None]
    pairs += [
        (field.text.field, field.text.lookup)
        for field in value_table.all_fields
        if field.text is not None and field.text.lookup is not None
    ]
    return pairs


@pytest.mark.parametrize(
    "name", [name for name in CASES if _lookup_fields(_TABLES[name]) and name not in _KEYS_WITHOUT_NAME]
)
def test_every_key_has_a_loc_name(name: str) -> None:
    """Every key but `0` (no character on a gimmick sanctum) has a name."""
    for record in _result(name).records:
        for value_field, lookup in _named_values(_TABLES[name]):
            if record.get(value_field):
                assert record[lookup.field], f"{name}: no LOC name for {record}"


def test_every_table_has_its_labels() -> None:
    strings = json.loads(_EN_LANG.read_text(encoding="utf-8"))
    for value_table in VALUE_TABLES:
        assert value_table.count_key in strings["meta"], value_table.file_name
        assert value_table.index_column in (None, *strings["columns"]), value_table.file_name
        for field in value_table.all_fields:
            columns = [field.column, *(lookup.column for lookup in (field.lookup, field.icon) if lookup is not None)]
            if field.text is not None:
                columns += [field.text.column, field.text.lookup.column if field.text.lookup is not None else None]
            assert all(column in strings["columns"] for column in columns if column is not None), field.name


def test_the_newbie_product_is_a_cash_product() -> None:
    (record,) = _result(_NEWBIE_PRODUCT).records
    product_ids = {row["product_id"] for row in parse_cashproductoffset_records(load_binary_fixture("cashproductoffset.dbss"))}
    assert record["product_id"] in product_ids


def test_cultivation_event_types_are_unique() -> None:
    types = [record["cultivation_event_type"] for record in _result("cultivationevent.bss").records]
    assert len(types) == len(set(types))


def test_each_aura_row_repeats_its_key() -> None:
    for record in _result(_ELEMENTAL_STAT).records:
        assert record["element_type_dup"] == record["element_type"]


def test_each_aura_has_one_row() -> None:
    types = [record["element_type"] for record in _result(_ELEMENTAL_STAT).records]
    assert len(types) == len(set(types))


def test_an_aura_type_outside_the_enum_shows_its_value() -> None:
    assert aura_name(7) == "7"


def test_every_pet_tier_is_a_pet_dbss_tier() -> None:
    pets = parse_pet_records(load_binary_fixture("pet.dbss"), load_binary_fixture("petoffset.dbss"))
    pet_tiers = {pet["tier"] for pet in pets}
    assert {record["pet_tier"] for record in _result(_PET_LEADER_BUFF).records} <= pet_tiers


def test_the_loot_cooldown_shows_as_a_cut() -> None:
    record = {"pet_tier": _TIER_5, "unknown_01": _TIER_5, "leader_buff_rate": 150_000}
    assert '<td class="num">-15%</td>' in _render(_PET_LEADER_BUFF, [record])


def test_solare_values_are_finite_floats() -> None:
    (record,) = _result(_SOLARE_ETC_OPTION).records
    floats = [value for key, value in record.items() if key.startswith("unknown_")]
    assert floats and all(isinstance(value, float) and math.isfinite(value) for value in floats)


def test_solare_value_bytes_hold_the_whole_file() -> None:
    (record,) = _result(_SOLARE_ETC_OPTION).records
    assert bytes.fromhex(record[VALUE_BYTES_FIELD]) == _result(_SOLARE_ETC_OPTION).source.data


def test_each_barter_list_holds_its_count() -> None:
    (record,) = _result(_BARTER_RESET).records
    data = _result(_BARTER_RESET).source.data
    general_count = _U32.unpack_from(data, PABR_VALUES_START)[0]
    material_at = PABR_VALUES_START + _U32.size * (1 + general_count)
    assert len(record["general_barter"]) == general_count
    assert len(record["material_barter"]) == _U32.unpack_from(data, material_at)[0]


def test_a_barter_list_shows_its_values_in_order() -> None:
    record = {"general_barter": [20, 40, 50], "material_barter": []}
    html = _render(_BARTER_RESET, [record])
    assert '<td class="num">20, 40, 50</td>' in html
    assert '<td class="num">-</td>' in html


def test_the_academy_class_title_names_its_class() -> None:
    (record,) = _result(_OLVIA_SEASON).records
    assert record["title_name"] == f"Olvia Academy Class {record['season_no']}"


def test_enrollment_closes_before_graduation_opens() -> None:
    (record,) = _result(_OLVIA_SEASON).records
    assert record["start_time"] <= record["close_time"] < record["graduation_time"] <= record["end_time"]


def test_the_academy_cells_show_dates_and_quest_ids() -> None:
    record = {
        "season_no": 3,
        "start_time": 1_785_402_000,
        "graduation_time": 0,
        "close_time": 0,
        "end_time": 1_794_474_000,
        "enter_quest": _FIRST_STEPS_IN,
        "graduation_quest": _GRADUATION_WITH_HONOR,
        "title_id": 3687,
        "enter_quest_title": "",
        "graduation_quest_title": "",
        "title_name": "",
    }
    html = _render(_OLVIA_SEASON, [record])
    assert '<td class="num">2026-07-30 09:00 UTC</td>' in html
    assert '<td class="num">2026-11-12 09:00 UTC</td>' in html
    assert '<td class="num">2308/1</td>' in html
    assert '<td class="num">2309/1</td>' in html


@pytest.mark.parametrize(
    ("seconds", "text"),
    [
        (0, "1970-01-01 00:00 UTC"),
        (1_709_251_199, "2024-02-29 23:59 UTC"),
    ],
)
def test_utc_time_adds_the_zone(seconds: int, text: str) -> None:
    assert utc_time(seconds) == text


def test_each_pet_upgrade_row_repeats_its_tier() -> None:
    for record in _result(_PET_UPGRADE).records:
        assert record["pet_tier_dup"] == record["pet_tier"]


def test_every_pet_upgrade_tier_is_a_pet_dbss_tier() -> None:
    pets = parse_pet_records(load_binary_fixture("pet.dbss"), load_binary_fixture("petoffset.dbss"))
    pet_tiers = {pet["tier"] for pet in pets}
    assert {record["pet_tier"] for record in _result(_PET_UPGRADE).records} <= pet_tiers


def test_each_blessing_row_repeats_its_key() -> None:
    records = _result(_ELEMENTAL_SERVER_BUFF).records
    assert all(record["calamity_level_dup"] == record["calamity_level"] for record in records)
    assert len({record["calamity_level"] for record in records}) == len(records)


def test_the_blessing_cells_show_a_bonus_and_a_duration() -> None:
    record = {
        "calamity_level": 9,
        "calamity_level_dup": 9,
        "sun_blessing_ap": 1.0,
        "moon_blessing_dp": 1.0,
        "earth_blessing_drop_rate": 200_000,
        "buff_duration": 10_800,
        "unknown_12": 0,
    }
    html = _render(_ELEMENTAL_SERVER_BUFF, [record])
    assert '<td class="num">+20%</td>' in html
    assert '<td class="num">3h</td>' in html
    # Stored level 9 is Calamity 10.
    assert '<td class="num">10</td>' in html
    assert '<td class="num">1</td>' in html


# Synthetic files: PABR, the values, an empty string table and the trailer.
def _pabr(values: bytes) -> bytes:
    table_start = PABR_VALUES_START + len(values)
    return b"PABR" + values + _U32.pack(0) + _U32.pack(table_start) + _U32.pack(0)


_ONE = ValueTable("one.bss", (ValueField("a", "I", "productId"), ValueField("unknown_04", "2s")))
_COUNTED = ValueTable("counted.bss", (ValueField("key", "B", "skillId"),), RowCount.COUNTED)
_COUNTED_PAIRS = ValueTable("pairs.bss", (ValueField("unknown_00", "B"), ValueField("unknown_01", "B")), RowCount.COUNTED)
_ROWS = ValueTable("rows.bss", (ValueField("a", "H", "regionKey"), ValueField("b", "H")), RowCount.TO_TABLE_START)
_LISTS = ValueTable(
    "lists.bss",
    (ValueField("a", "I", "generalBarter", is_counted_list=True), ValueField("b", "I", "materialBarter", is_counted_list=True)),
)
_BARE_ONE = ValueTable("bare.bss", (ValueField("a", "Q", "statResetCost"), ValueField("unknown_08", "B")), framing=Framing.BARE)
_BARE_COUNTED = ValueTable(
    "bare_counted.bss",
    (ValueField("key", "B", "elementType"), ValueField("value", "I", "apPerOrb")),
    RowCount.COUNTED,
    Framing.BARE,
)


def test_one_value_set_reads_one_record_with_hex_bytes() -> None:
    data = _pabr(_U32.pack(7) + b"\x01\x0a")
    assert parse_value_table(data, _ONE) == [{"a": 7, "unknown_04": "01 0a"}]


def test_a_counted_list_reads_one_record_per_entry() -> None:
    data = _pabr(_U32.pack(3) + bytes([49, 50, 51]))
    assert parse_value_table(data, _COUNTED) == [{"key": 49}, {"key": 50}, {"key": 51}]


def test_row_bytes_split_a_counted_list_into_rows() -> None:
    data = _pabr(_U32.pack(2) + bytes([1, 2, 3, 4]))
    assert [raw for _, raw in parse_value_rows(data, _COUNTED_PAIRS)] == ["01 02", "03 04"]


def test_row_bytes_of_one_value_set_hold_every_value_byte() -> None:
    data = _pabr(_U32.pack(7) + bytes([1, 10]))
    assert [raw for _, raw in parse_value_rows(data, _ONE)] == ["07 00 00 00 01 0a"]


def test_value_rows_carry_the_same_records_as_the_table() -> None:
    data = _pabr(_U32.pack(2) + bytes([1, 2, 3, 4]))
    assert [record for record, _ in parse_value_rows(data, _COUNTED_PAIRS)] == parse_value_table(data, _COUNTED_PAIRS)


def test_rows_run_up_to_the_string_table() -> None:
    data = _pabr(struct.pack("<HHHH", 1176, 1, 1484, 2))
    assert parse_value_table(data, _ROWS) == [{"a": 1176, "b": 1}, {"a": 1484, "b": 2}]


def test_counted_list_fields_read_one_after_the_other() -> None:
    data = _pabr(struct.pack("<IIII", 2, 20, 40, 1) + _U32.pack(10))
    assert parse_value_table(data, _LISTS) == [{"a": [20, 40], "b": [10]}]


def test_a_bare_file_is_the_values_alone() -> None:
    assert parse_value_table(struct.pack("<QB", 1 << 40, 5), _BARE_ONE) == [{"a": 1 << 40, "unknown_08": 5}]


def test_a_bare_count_opens_the_file() -> None:
    data = _U32.pack(2) + struct.pack("<BIBI", 1, 50, 0, 7)
    assert parse_value_table(data, _BARE_COUNTED) == [{"key": 1, "value": 50}, {"key": 0, "value": 7}]


def test_a_count_past_the_string_table_raises() -> None:
    data = _pabr(_U32.pack(4) + bytes([49, 50, 51]))
    with pytest.raises(ValueError, match="string table starts"):
        parse_value_table(data, _COUNTED)


def test_a_list_count_past_the_string_table_raises() -> None:
    data = _pabr(struct.pack("<III", 3, 20, 40))
    with pytest.raises(ValueError, match="a count 3 runs past"):
        parse_value_table(data, _LISTS)


def test_values_that_stop_short_of_the_string_table_raise() -> None:
    data = _pabr(_U32.pack(7) + b"\x01\x0a\x00")
    with pytest.raises(ValueError, match="string table starts"):
        parse_value_table(data, _ONE)


def test_rows_that_split_at_the_string_table_raise() -> None:
    data = _pabr(struct.pack("<HHH", 1176, 1, 1484))
    with pytest.raises(ValueError, match="not whole 4-byte rows"):
        parse_value_table(data, _ROWS)


def test_a_bad_magic_raises() -> None:
    with pytest.raises(ValueError, match="invalid magic"):
        parse_value_table(b"XXXX" + _pabr(_U32.pack(7) + b"\x01\x0a")[4:], _ONE)


@pytest.mark.parametrize("size", [8, 10, 0])
def test_a_bare_file_of_another_size_raises(size: int) -> None:
    with pytest.raises(ValueError, match="the file ends"):
        parse_value_table(bytes(size), _BARE_ONE)


@pytest.mark.parametrize(
    "data",
    [b"\x01\x00", _U32.pack(1) + bytes(4), _U32.pack(1) + bytes(6), _U32.pack(2) + bytes(5)],
    ids=["short_count", "short_row", "extra_bytes", "missing_row"],
)
def test_a_bare_count_that_does_not_fill_the_file_raises(data: bytes) -> None:
    with pytest.raises(ValueError, match="the file ends"):
        parse_value_table(data, _BARE_COUNTED)


def test_rows_up_to_the_string_table_take_no_counted_list() -> None:
    with pytest.raises(ValueError, match="fixed row size"):
        ValueTable("bad.bss", (ValueField("a", "I", "productId", is_counted_list=True),), RowCount.TO_TABLE_START)


def test_a_counted_list_takes_no_lookup() -> None:
    with pytest.raises(ValueError, match="no name or icon lookup"):
        ValueField("a", "I", "skillId", NameLookup("name", "skill", str), is_counted_list=True)


def test_the_strings_of_a_list_take_no_lookup() -> None:
    with pytest.raises(ValueError, match="no name lookup"):
        ValueField("a", "I", text=TextRef("a_kr", lookup=NameLookup("name", "skill", str)), is_counted_list=True)


def test_every_sanctum_link_points_both_ways() -> None:
    """A sanctum on another's O'dyllita side has that one on its Kamasylvia side, and back."""
    records = {record["fierce_battle_key"]: record for record in _result(_ROSE_WAR_NODE).records}
    for key, record in records.items():
        for other in record["odyllita_side_keys"]:
            assert key in records[other]["kamasylvia_side_keys"], (key, other)
        for other in record["kamasylvia_side_keys"]:
            assert key in records[other]["odyllita_side_keys"], (key, other)


def test_every_node_key_is_a_monster_sanctum() -> None:
    sanctums = {record["fierce_battle_key"] for record in _result(_ROSE_WAR_MONSTER).records}
    for record in _result(_ROSE_WAR_NODE).records:
        listed = {record["fierce_battle_key"], *record["kamasylvia_side_keys"], *record["odyllita_side_keys"]}
        listed |= {*record["unknown_list_3"], *record["unknown_list_4"]}
        assert listed <= sanctums, record


def test_every_gimmick_character_guards_a_sanctum() -> None:
    neutral = {record["neutral_character_key"] for record in _result(_ROSE_WAR_MONSTER).records}
    assert {record["gimmick_character_key"] for record in _result(_ROSE_WAR_GIMMICK).records} <= neutral


def test_each_team_region_is_a_rose_war_region() -> None:
    (record,) = _result(_ROSE_WAR_STATIC).records
    assert {record["kamasylvia_region_key"], record["odyllita_region_key"]} <= set(record["region_keys"])


_SCHEDULE_VALUES = 25
_DAYS_PER_WEEK = 7
_HOURS_PER_DAY = 24
_MINUTES_PER_HOUR = 60


def test_schedule_entries_hold_days_hours_and_minutes() -> None:
    (record,) = _result(_ROSE_WAR_STATIC).records
    assert record["schedules"]
    for entry in record["schedules"]:
        assert len(entry) == _SCHEDULE_VALUES
        times = entry[1:]
        assert all(0 <= day < _DAYS_PER_WEEK for day in times[0::3])
        assert all(0 <= hour < _HOURS_PER_DAY for hour in times[1::3])
        assert all(0 <= minute < _MINUTES_PER_HOUR for minute in times[2::3])


def test_rose_war_enum_cells_show_value_and_name() -> None:
    assert skill_type_text(3) == "3 Bombard"
    assert skill_type_text(9) == "9"
    assert team_text(1) == "1 Odyllita"
    assert team_text(2) == "2"


def test_a_schedule_entry_shows_each_day_and_time() -> None:
    assert schedule_text([1, 0, 15, 0, 5, 23, 10]) == "1: 0 15:00, 5 23:10"


_U64_LISTS = ValueTable(
    "u64.bss",
    (ValueField("a", "H", "regionKey", is_counted_list=True, count_fmt="Q"), ValueField("key", "H", "skillId")),
    RowCount.COUNTED,
    first_fields=("key",),
)
_ENTRY_LISTS = ValueTable("entries.bss", (ValueField("a", "BI", "schedules", is_counted_list=True),))
_TEXT = ValueTable(
    "text.bss",
    (ValueField("key", "B", "skillId"), ValueField("name_ref", "I", text=TextRef("name_kr", "sanctum"))),
    RowCount.COUNTED,
)


def _pabr_with_strings(values: bytes, strings: list[str]) -> bytes:
    """PABR, the values, a string table of wide strings and the trailer."""
    table = _U32.pack(len(strings))
    for text in strings:
        encoded = text.encode("utf-16-le")
        table += b"\x01" + _U32.pack(len(encoded)) + encoded
    table_start = PABR_VALUES_START + len(values)
    return b"PABR" + values + table + _U32.pack(table_start) + _U32.pack(0)


def test_a_u64_count_opens_a_list() -> None:
    data = _pabr(_U32.pack(1) + struct.pack("<QHHH", 2, 3, 4, 9))
    assert parse_value_table(data, _U64_LISTS) == [{"a": [3, 4], "key": 9}]


def test_an_entry_of_several_values_reads_as_a_list() -> None:
    data = _pabr(_U32.pack(2) + struct.pack("<BIBI", 1, 50, 0, 7))
    assert parse_value_table(data, _ENTRY_LISTS) == [{"a": [[1, 50], [0, 7]]}]


def test_a_string_index_stores_its_string() -> None:
    data = _pabr_with_strings(_U32.pack(2) + struct.pack("<BIBI", 1, 1, 2, 0), ["a", "b"])
    expected = [{"key": 1, "name_ref": 1, "name_kr": "b"}, {"key": 2, "name_ref": 0, "name_kr": "a"}]
    assert parse_value_table(data, _TEXT) == expected


def test_a_list_of_string_indexes_stores_its_strings() -> None:
    fields = (
        ValueField("a", "I", text=TextRef("a_text", "sanctum"), is_counted_list=True),
        ValueField("b", "II", text=TextRef("b_text", "skill"), is_counted_list=True),
    )
    value_table = ValueTable("lists.bss", fields)
    data = _pabr_with_strings(struct.pack("<IIIIII", 2, 1, 0, 1, 9, 1), ["x", "y"])
    (record,) = parse_value_table(data, value_table)
    assert record == {"a": [1, 0], "a_text": ["y", "x"], "b": [[9, 1]], "b_text": ["y"]}
    assert "y | x" in _render_table(value_table, [record])


def test_first_fields_lead_the_columns() -> None:
    assert [field.name for field in _U64_LISTS.shown_fields] == ["key", "a"]


def test_a_bare_file_takes_no_string_index() -> None:
    with pytest.raises(ValueError, match="no string table"):
        ValueTable("bad.bss", (ValueField("a", "I", text=TextRef("a_kr")),), framing=Framing.BARE)


_FIXED_LIST = ValueTable(
    "fixed.bss",
    (ValueField("key", "H", "skillId"), ValueField("a", "qI", "schedules", fixed_count=2), ValueField("b", "I", "productId")),
    RowCount.COUNTED,
)
_INDEXED = ValueTable("indexed.bss", (ValueField("a", "B", "productId"),), RowCount.TO_TABLE_START, index_column="index")


def test_a_fixed_list_reads_its_entries_with_no_count() -> None:
    data = _pabr(_U32.pack(1) + struct.pack("<HqIqII", 1, 60, 7, 0, 0, 2))
    assert parse_value_table(data, _FIXED_LIST) == [{"key": 1, "a": [[60, 7], [0, 0]], "b": 2}]


def test_an_index_column_stores_each_row_position() -> None:
    data = _pabr(bytes([0, 1, 1]))
    assert parse_value_table(data, _INDEXED) == [{"index": 0, "a": 0}, {"index": 1, "a": 1}, {"index": 2, "a": 1}]


def _joined_name(record: dict) -> str:
    return f"{record['key']}-{record['name_kr']}"


_ROW_LOOKUP = ValueTable(
    "rowlookup.bss",
    (
        ValueField("key", "B", "productId", NameLookup("name", "item", _joined_name, is_row_lookup=True)),
        ValueField("name_ref", "I", text=TextRef("name_kr")),
    ),
    RowCount.COUNTED,
)


def test_a_row_lookup_reads_the_whole_record() -> None:
    data = _pabr_with_strings(_U32.pack(1) + struct.pack("<BI", 7, 0), ["a"])
    entry = PazEntry(
        archive_name="",
        internal_path="gamecommondata/binary/rowlookup.bss",
        offset=0,
        compressed_size=0,
        uncompressed_size=0,
        compression_type=0,
        encryption_type=0,
    )
    (record,) = PabrValuesBssHandler(_ROW_LOOKUP).get_records(data, entry, {})
    assert record["name"] == "7-a"


def test_the_index_column_comes_first() -> None:
    html = _render_table(_INDEXED, [{"index": 4, "a": 1}])
    assert html.index("Index") < html.index("Product ID")


def test_a_list_takes_a_file_count_or_a_fixed_count() -> None:
    with pytest.raises(ValueError, match="not both"):
        ValueField("a", "I", "productId", is_counted_list=True, fixed_count=2)


def test_first_fields_must_be_fields() -> None:
    with pytest.raises(ValueError, match="no field b"):
        ValueTable("bad.bss", (ValueField("a", "I", "productId"),), first_fields=("b",))


# Layout 2 adds a looked-up key, its icon and a string index to every row of Layout 1.
_LAYOUT_1 = ValueTable("layouts.bss", (ValueField("a", "I", "productId"),), RowCount.COUNTED)
_LAYOUT_2 = replace(
    _LAYOUT_1,
    fields=(
        *_LAYOUT_1.fields,
        ValueField("key", "I", "execute", NameLookup("name", "item", str), IconLookup("icon_path", "icon", str)),
        ValueField("name_ref", "I", text=TextRef("name_kr", "skillId")),
    ),
    older_layouts=(_LAYOUT_1,),
)


def test_fields_a_newer_layout_adds_show_empty_on_older_records() -> None:
    """A Layout 1 file reads through Layout 2's older layout; the added fields derive nothing and show `-`."""
    entry = PazEntry(
        archive_name="",
        internal_path="gamecommondata/binary/layouts.bss",
        offset=0,
        compressed_size=0,
        uncompressed_size=0,
        compression_type=0,
        encryption_type=0,
    )
    handler = PabrValuesBssHandler(_LAYOUT_2)
    handler.lang = "en"
    records = handler.get_records(_pabr(_U32.pack(1) + _U32.pack(7)), entry, {})

    assert records == [{"a": 7}]
    html = handler.render_records_page(records, 0, 1)
    # a, then execute, its icon and item name, then the name string.
    assert re.findall(r"<td[^>]*>([^<]*)</td>", html) == ["7", "-", "-", "-", "-"]


def test_older_layouts_take_older_client_ranges() -> None:
    """Each layout of a multi-layout table names its clients, and each range ends before the newer one starts."""
    for value_table in VALUE_TABLES:
        if not value_table.older_layouts:
            continue
        assert all(layout.clients for layout in value_table.layouts), value_table.file_name
        for newer, older in zip(value_table.layouts, value_table.older_layouts):
            newer_first = min(span.first for span in newer.clients)
            assert all(span.last is not None and span.last < newer_first for span in older.clients), value_table.file_name


_ABC = (ValueField("a", "B"), ValueField("b", "B"), ValueField("c", "B"))


def test_an_older_layout_drops_or_ends_at_named_fields() -> None:
    assert [field.name for field in without_fields(_ABC, "b")] == ["a", "c"]
    assert [field.name for field in fields_through(_ABC, "b")] == ["a", "b"]
    with pytest.raises(ValueError, match="no field d"):
        without_fields(_ABC, "d")
    with pytest.raises(ValueError, match="no field d"):
        fields_through(_ABC, "d")


@pytest.mark.parametrize("client", [787, None], ids=["client", "no client"])
def test_interaction_layout_1_is_the_rows_without_a_pabr_frame(client: int | None) -> None:
    table = next(table for table in VALUE_TABLES if table.file_name == "interaction.bss")
    data = struct.pack("<I", 2) + struct.pack("<BIIH", 61, 0, 40414, 23751) + struct.pack("<BIIH", 61, 0, 40414, 23767)
    if client:
        set_handler_client(client)
    records = parse_value_table(data, table)
    assert [(record["interaction_type"], record["execute"], record["character_key"]) for record in records] == [
        (61, 40414, 23751),
        (61, 40414, 23767),
    ]


def test_a_convert_takes_one_value() -> None:
    assert ValueField("a", "I", convert=str).convert is str
    with pytest.raises(ValueError, match="convert takes one value"):
        ValueField("a", "I", convert=str, is_counted_list=True)


def test_an_older_solare_option_file_has_three_values() -> None:
    table = _TABLES[_SOLARE_ETC_OPTION]
    assert parse_value_table(struct.pack("<3f", 1, 3, 20), table) == [
        {"unknown_00": 1, "unknown_04": 3, "unknown_08": 20}
    ]
