from __future__ import annotations

from bdo_preview import register_handler

from _common.empty_table import EmptyTableHandler

from .actionverification.handler import ActionVerificationBssHandler
from .allquestlist.handler import AllQuestListBssHandler
from .allquestlist.olvia_academy import LIST_PLACES as OLVIA_LIST_PLACES
from .abyssoneaudioinfo.handler import AbyssOneAudioInfoBssHandler
from .audioinfo.handler import AudioInfoBssHandler
from .autoquest.handler import AutoQuestBssHandler
from .autoseasonclosechangeitemstaticstatus.handler import AutoSeasonCloseChangeItemHandler
from .barter_normal.handler import BarterNormalBssHandler
from .barter_npclist.handler import BarterNpcListBssHandler
from .barter_special.handler import BarterSpecialBssHandler
from .barterlifelevelinfo.handler import BarterLifeLevelInfoBssHandler
from .bartersubgroup.handler import BarterSubGroupBssHandler
from .baseobject.handler import BaseObjectBssHandler
from .bdoservanttitless.handler import BdoServantTitlesBssHandler
from .binkaudioinfo.handler import BinkAudioInfoBssHandler
from .blizzardregioninfo.handler import BlizzardRegionInfoBssHandler
from .branchquest.handler import BranchQuestBssHandler
from .buffitemautousestaticstatus.handler import BuffItemAutoUseBssHandler
from .buffsimply.handler import BuffSimplyBssHandler
from .buildingsource.handler import BuildingSourceBssHandler
from .carriagechar.handler import CarriageCharBssHandler
from .cashproduct_grouplist.handler import CashProductGroupListHandler
from .cashproduct_instant.handler import CashProductInstantHandler
from .cashproductcachedata.handler import CashProductCacheDataHandler
from .challengerewardlist.handler import ChallengeRewardListHandler
from .charactersimply.handler import CharacterSimplyBssHandler
from .charactertrigger.handler import CharacterTriggerBssHandler
from .classcooltimeuilist.handler import ClassCoolTimeUiListBssHandler
from .classinputdata.handler import ClassInputDataBssHandler
from .classskilllist.handler import ClassSkillListBssHandler
from .commonlifestatdata.handler import CommonLifeStatDataBssHandler
from .contentsgroupoptionstaticstatusmanager.handler import ContentsGroupOptionBssHandler
from .cronenchant.handler import CronEnchantBssHandler
from .cutscenecharacterdata.handler import CutsceneCharacterDataBssHandler
from .deliverer.handler import DelivererBssHandler
from .dropuihuntinggroundinfo.handler import DropUiHuntingGroundInfoBssHandler
from .dropuimaincategoryinfo.handler import DropUiMainCategoryInfoBssHandler
from .dropuisubcategoryinfo.handler import DropUiSubCategoryInfoBssHandler
from .dropuitaginfo.handler import DropUiTagInfoBssHandler
from .edaniaetcoptionstaticstatus.handler import EdaniaEtcOptionBssHandler
from .edaniapvpdayoptionstaticstatus.handler import EdaniaPvpDayOptionBssHandler
from .edaniaregioninfo.handler import EdaniaRegionInfoBssHandler
from .effectfilename.handler import EffectFileNameBssHandler
from .elementalmonsterreward.handler import ElementalMonsterRewardBssHandler
from .elementalmonsterstat.handler import ElementalMonsterStatBssHandler
from .empty_tables.parser import parse_empty_pabr_table
from .empty_tables.tables import EMPTY_PABR_TABLES
from .employeeexp.handler import EmployeeExpBssHandler
from .encyclopedia.handler import EncyclopediaBssHandler
from .employeestaticstatus.handler import EmployeeStaticStatusBssHandler
from .enchantfailcountexpstaticstatus.handler import EnchantFailCountExpBssHandler
from .entercondition.handler import EnterConditionHandler
from .equipitemchanage.handler import EquipItemChanageBssHandler
from .experience.handler import ExperienceBssHandler
from .exploration.handler import ExplorationBssHandler
from .explorepointexperiencenew.handler import ExplorePointExperienceBssHandler
from .familyskillcommon.handler import FamilySkillCommonBssHandler
from .fairyequipskill.handler import FairyEquipSkillBssHandler
from .fairyfeedenchantfailcount.handler import (
    FairyFeedEnchantFailCountHandler,
    fairy_feed_enchant_fail_count_offset_handler,
)
from .fairyupgraderate.handler import FairyUpgradeRateBssHandler
from .familyworkoption.handler import FamilyWorkOptionHandler
from .feverquestdatatable.handler import FeverQuestDataTableBssHandler
from .fevertimeskill.handler import FeverTimeSkillBssHandler
from .fieldinfo.handler import FieldInfoBssHandler
from .fishcompetition.handler import FishCompetitionBssHandler
from .fitnessmaxlevel.handler import FitnessMaxLevelBssHandler
from .funtitureiteminfo.handler import FuntitureItemInfoBssHandler
from .gameoption.handler import GameOptionBssHandler
from .groupcameradata.handler import GroupCameraDataBssHandler
from .growthpasslinkdata.handler import GrowthPassLinkDataBssHandler
from .guildhousecraftskillreverselinklist.handler import GuildHouseCraftSkillReverseLinkListBssHandler
from .guildrightnewstaticstatus.handler import GuildRightNewStaticStatusBssHandler
from .guildskill.handler import GuildSkillBssHandler
from .hardcorecharacterstatstaticstatus.handler import HardcoreCharacterStatBssHandler
from .hardcorerandomspawncharacterstaticstatusmanager.handler import (
    HardcoreRandomSpawnCharacterStaticStatusManagerBssHandler,
)
from .houseinfo.handler import HouseInfoBssHandler
from .instancefieldmapinfo.handler import InstanceFieldMapInfoBssHandler
from .intimacyinfo.handler import IntimacyInfoBssHandler
from .inventorycategorysort.handler import InventoryCategorySortBssHandler
from .bossinfostaicstatusmanager.handler import BossInfoStaicStatusManagerBssHandler
from .boss_spawn.handler import BossSpawnBssHandler
from .boss_spawnlevel.handler import BossSpawnLevelBssHandler
from .bossmonsterhpsyncstaticstatus.handler import BossMonsterHpSyncStaticStatusBssHandler
from .itembuildkit.handler import ItemBuildKitBssHandler
from .itemchange.handler import ItemChangeBssHandler
from .itemeffectgroupstaticstatus.handler import ItemEffectGroupBssHandler
from .itemequipgroup.handler import ItemEquipGroupBssHandler
from .itemexchangesource.handler import ItemExchangeSourceBssHandler
from .itemgroupingstaticstatus.handler import ItemGroupingBssHandler
from .itemlinkprice.handler import ItemLinkPriceHandler
from .journalinfostaticstatusv2.handler import JournalInfoV2Handler
from .remotequestlist.handler import RemoteQuestListHandler
from .selectbox.handler import SelectBoxBssHandler
from .enchantactiveskillitem.handler import EnchantActiveSkillItemHandler
from .extractblackstone.handler import ExtractBlackStoneHandler
from .instancefieldcommonlimitentertime.handler import InstanceFieldCommonLimitEnterTimeHandler
from .monsterbuffzone.handler import MonsterBuffZoneHandler
from .sequentialqueststaticstatusmanager.handler import SequentialQuestHandler
from .simplesequence.handler import SimpleSequenceHandler
from .sequence_scripts.registration import register_sequence_script_handlers
from .guildbossfieldinfo.handler import GuildBossFieldInfoHandler
from .guildhonorsystem.handler import GuildHonorSystemHandler
from .itemexchangetoclassmapkey.handler import ItemExchangeToClassMapKeyBssHandler
from .itemimprovementdefaultdisplaylist.handler import ItemImprovementDefaultDisplayListBssHandler
from .itemmaingroup.handler import ItemMainGroupBssHandler
from .itemmeshstaticstatus.handler import ItemMeshStaticStatusBssHandler
from .itemmarketcategory.handler import ItemMarketCategoryBssHandler
from .itemtradeetc.handler import ItemTradeEtcBssHandler
from .itemviewstackenchantgroupss.handler import ItemViewStackEnchantGroupSsBssHandler
from .jewelgroupstaticstatus.handler import JewelGroupStaticStatusBssHandler
from .jewelspecialslotsgroupstaticstatus.handler import JewelSpecialSlotsGroupStaticStatusBssHandler
from .knowledgelearningcharacterkey.handler import KnowledgeLearningCharacterKeyBssHandler
from .landscapepaintingdropstaticstatus.handler import LandscapePaintingDropBssHandler
from .letter.handler import LetterBssHandler
from .lifeequipitemstaticstatusmanager.handler import LifeEquipItemStaticStatusManagerBssHandler
from .lifeexpmaxlevel.handler import LifeExpMaxLevelBssHandler
from .lightstoneset.handler import LightstoneSetBssHandler
from .limiteditemsubgroup.handler import LimitedItemSubGroupBssHandler
from .majorsiegerewardstaticstatus.handler import MajorSiegeRewardBssHandler
from .manufacture.handler import ManufactureBssHandler
from .manufactureitemnaminginfo.handler import ManufactureItemNamingInfoBssHandler
from .mansionlandinfo.handler import MansionLandInfoBssHandler
from .mansionpartinfo.handler import MansionPartInfoBssHandler
from .masterlessservantstaticstatus.handler import MasterlessServantStaticStatusBssHandler
from .masterystatdata.handler import MasteryStatDataBssHandler
from .masterystatdata.spec import MASTERY_TABLES
from .menu.handler import MenuBssHandler
from .midiinstrument.handler import MidiInstrumentBssHandler
from .minigamefind.handler import MiniGameFindBssHandler
from .multiplequest.handler import MultipleQuestBssHandler
from .nakmessagerenewelss.handler import NakMessageRenewelBssHandler
from .swapcharactersequence.handler import SwapCharacterSequenceHandler
from .tutorial.handler import TutorialHandler
from .beginnerroadmapdata.handler import BeginnerRoadmapHandler
from .journalinfostaticstatus.handler import JournalInfoHandler
from .eventguidess.handler import EventGuideHandler
from .eventmanagement.handler import EventManagementHandler
from .nodeexperience.handler import NodeExperienceBssHandler
from .npcgiftetc.handler import NpcGiftEtcBssHandler
from .npcsimply.handler import NpcSimplyBssHandler
from .oceansiegereviveposition.handler import OceanSiegeRevivePositionBssHandler
from .oceansiegereward.handler import OceanSiegeRewardBssHandler
from .olviaacademycurriculumss.handler import OlviaAcademyCurriculumBssHandler
from .olviaacademypassstaticstatusmanager.handler import OlviaAcademyPassBssHandler
from .pabr_values.handler import PabrValuesBssHandler
from .palacemanagementstaticstatus.handler import PalaceManagementBssHandler
from .pabr_values.tables import VALUE_TABLES
from .pcgrowthdefaultcharacterkey.handler import PcGrowthDefaultCharacterKeyBssHandler
from .pcgrowthsimply.handler import PcGrowthSimplyBssHandler
from .pcroommaid.handler import PcRoomMaidBssHandler
from .personalnotifyitemlist.handler import PersonalNotifyItemListBssHandler
from .petequipskill.handler import PetEquipSkillBssHandler
from .petupgraderesult.handler import PetUpgradeResultBssHandler
from .possiblefusionpet.handler import PossibleFusionPetBssHandler
from .plantexchangegroup.handler import PlantExchangeGroupBssHandler
from .plantworker.handler import PlantWorkerBssHandler
from .plantworkerpassiveskill.handler import PlantWorkerPassiveSkillBssHandler
from .plantworkerselect.handler import PlantWorkerSelectBssHandler
from .planttown.handler import PlantTownBssHandler
from .plantupgradeparam.handler import PlantUpgradeParamBssHandler
from .plantupgraderesource.handler import PlantUpgradeResourceBssHandler
from .privateskill.handler import PrivateSkillHandler
from .publicskill.handler import PublicSkillHandler
from .questjournalvideoinfo.handler import QuestJournalVideoInfoBssHandler
from .questlist.handler import EVENT_PERIOD_LISTS, QUEST_LIST_LOC_TYPES, QuestListBssHandler
from .questnpc.handler import QuestNpcBssHandler
from .questprogressgroup.handler import QuestProgressGroupBssHandler
from .questrandomgroup.handler import QuestRandomGroupBssHandler
from .regiongroupinfo.handler import RegionGroupInfoBssHandler
from .regioninfo.handler import RegionInfoBssHandler
from .regioninfo_linkandcheckvalid2.handler import RegionLinkBssHandler
from .regionmapinfo.handler import RegionMapInfoBssHandler
from .rosewarrevivepositionstaticstatus.handler import RoseWarRevivePositionStaticStatusBssHandler
from .rosewarrewardstaticstatus.handler import RoseWarRewardStaticStatusBssHandler
from .servant.handler import ServantBssHandler, servant_offset_handler
from .servantexperiencemaxlevel.handler import ServantExperienceMaxLevelBssHandler
from .servantmating.handler import ServantMatingBssHandler, servant_mating_offset_handler
from .siege2024revivepositionstaticstatus.parser import (
    parse_revive_position_records as parse_siege2024_revive_positions,
)
from .sessionleveloption.handler import SessionLevelOptionBssHandler
from .shadowarenaattendance.handler import ShadowArenaAttendanceBssHandler
from .shadowarenaskin.handler import ShadowArenaSkinBssHandler
from .siegerewarddata.handler import SiegeRewardDataBssHandler
from .siegeupgradedata.handler import SiegeUpgradeDataBssHandler
from .skillexperiencemaxlevel.handler import SkillExperienceMaxLevelBssHandler
from .skillgroup.handler import SkillGroupBssHandler
from .snowboard.handler import SnowboardBssHandler
from .specialenchantitem.handler import SpecialEnchantItemBssHandler
from .specialpass.handler import SpecialPassHandler
from .specialquestinfo.handler import SpecialQuestInfoBssHandler
from .stringtable.handler import StringTableBssHandler
from .submenu.handler import SubmenuBssHandler
from .tax.handler import TaxBssHandler
from .territoryinfo.handler import TerritoryInfoBssHandler
from .titlecategory.handler import TitleCategoryBssHandler
from .totalquestcount.handler import TotalQuestCountBssHandler
from .totalquestcount.tables import QUEST_COUNT_TABLES
from .tradeexperiencess.handler import TradeExperienceSsBssHandler
from .traininglevelskillstat.handler import TrainingLevelSkillStatBssHandler
from .ui_skillgroup.handler import UiSkillGroupBssHandler
from .uigrowthpasslayout.handler import UiGrowthPassLayoutBssHandler
from .usernpc.handler import UserNpcBssHandler
from .weburl.handler import WebUrlBssHandler
from .workertradeevent.handler import WorkerTradeEventBssHandler
from .workertradeeventnode.handler import WorkerTradeEventNodeBssHandler
from .workertradeitem.handler import WorkerTradeItemBssHandler
from .workertrademainnode.handler import WorkerTradeMainNodeBssHandler
from .worldmapdecostaticstatusmanager.handler import WorldmapDecoBssHandler
from .worldmapgrid.handler import WorldMapGridHandler
from .worldmapgrid.kinds import GRID_KINDS
from .worldmaphousedecostaticstatusmanager.handler import WorldmapHouseDecoBssHandler
from .yachtautobubbletextinfo.handler import YachtAutoBubbleTextInfoHandler
from .yachtgameboardinfo.handler import YachtGameBoardInfoHandler
from .yachthandrank.handler import YachtHandRankHandler
from .yachtnpcdiceinfo.handler import YachtNpcDiceInfoBssHandler
from .zodiacsignindex.handler import ZodiacSignIndexHandler
from .blackspiritchangeformcondition.handler import BlackSpiritChangeFormConditionBssHandler
from .charactervoice.handler import CharacterVoiceBssHandler
from .duelcharacter.handler import DuelCharacterBssHandler
from .exchangecoin.handler import ExchangeCoinHandler
from .playercharacterstatic.handler import PlayerCharacterStaticBssHandler
from .instancedungeonskillinfo.handler import InstanceDungeonSkillInfoBssHandler
from .rewardmarket.handler import RewardMarketHandler
from .skillawakeningability2.handler import SkillAwakeningAbility2Handler
from .skillclasstypelist.handler import SkillClassTypeListHandler
from .pcactionpackagename.handler import PcActionPackageNameBssHandler
from .skillcomboguide.handler import SkillComboGuideBssHandler
from .skillfusionslotlist.handler import SkillFusionSlotListBssHandler
from .skillquickslotinfo.handler import SkillQuickSlotInfoBssHandler
from .uipracticeskilltreelayout.handler import UiPracticeSkillTreeLayoutBssHandler
from .uiskilltreelayout.handler import UiSkillTreeLayoutBssHandler
from .uiskilltreelayout.parser import SKILL_TREE_FILES
from .contentsschedulerss.handler import ContentsSchedulerHandler
from .employeejobslotstaticstatus.handler import EmployeeJobSlotHandler
from .instancefieldcommon.handler import InstanceFieldCommonHandler
from .instancefieldrank.handler import InstanceFieldRankHandler
from .instancefieldranking.handler import InstanceFieldRankingHandler
from .instancefieldrankingmanage.handler import InstanceFieldRankingManageHandler
from .instancespawninfo.handler import InstanceSpawnInfoHandler
from .monsterbuffzonegroup.handler import MonsterBuffZoneGroupHandler
from .solareoptionstaticstatusmanager.handler import SolareOptionHandler
from .spawnplacementfieldgrid.handler import FieldGridInfoHandler, FileInfoHandler, SpawnGridCellHandler
from .spawnplacementfieldgrid.parser import CELL_FILE_KEY, FIELDGRIDINFO_FILE, FILEINFO_FILE


def register_bss_handlers() -> None:
    register_handler("actionverification.bss", ActionVerificationBssHandler())
    register_handler("abyssoneaudioinfo.bss", AbyssOneAudioInfoBssHandler())
    register_handler("audioinfo.bss", AudioInfoBssHandler())
    # One layout: PABR, a count and packed quest IDs.
    for name in (
        "allquestlist.bss",
        "doguildquestlist.bss",
        "growthpassquestlist.bss",
        "regionmonsterkillquestlist.bss",
        "seasonpassquestlist.bss",
        "seasonpassquestlistforcash.bss",
        "seasonpassquestlistfornormal.bss",
        "specialquestlist.bss",
        "supplyservantquestlist.bss",
    ):
        register_handler(name, AllQuestListBssHandler())
    # The Olvia Academy lists also show where each quest sits in the academy tables.
    for name, places in OLVIA_LIST_PLACES.items():
        register_handler(name, AllQuestListBssHandler(places))
    register_handler("barter_normal.bss", BarterNormalBssHandler())
    register_handler("barter_npclist.bss", BarterNpcListBssHandler())
    register_handler("barter_special.bss", BarterSpecialBssHandler())
    register_handler("barterlifelevelinfo.bss", BarterLifeLevelInfoBssHandler())
    register_handler("bartersubgroup.bss", BarterSubGroupBssHandler())
    register_handler("baseobject.bss", BaseObjectBssHandler())
    register_handler("bdoservanttitless.bss", BdoServantTitlesBssHandler())
    register_handler("binkaudioinfo.bss", BinkAudioInfoBssHandler())
    register_handler("blizzardregioninfo.bss", BlizzardRegionInfoBssHandler())
    register_handler("branchquest.bss", BranchQuestBssHandler())
    register_handler("buffitemautousestaticstatus.bss", BuffItemAutoUseBssHandler())
    register_handler("buffsimply.bss", BuffSimplyBssHandler())
    register_handler("buildingsource.bss", BuildingSourceBssHandler())
    register_handler("autoquest.bss", AutoQuestBssHandler())
    register_handler("autoseasonclosechangeitemstaticstatus.bss", AutoSeasonCloseChangeItemHandler())
    register_handler("carriagechar.bss", CarriageCharBssHandler())
    register_handler("challengerewardlist.bss", ChallengeRewardListHandler())
    register_handler("charactersimply.bss", CharacterSimplyBssHandler())
    register_handler("charactertrigger.bss", CharacterTriggerBssHandler())
    register_handler("classcooltimeuilist.bss", ClassCoolTimeUiListBssHandler())
    register_handler("classinputdata.bss", ClassInputDataBssHandler())
    register_handler("classskilllist.bss", ClassSkillListBssHandler())
    register_handler("commonlifestatdata.bss", CommonLifeStatDataBssHandler())
    register_handler(
        "contentsgroupoptionstaticstatusmanager.bss",
        ContentsGroupOptionBssHandler(),
    )
    register_handler("cronenchant.bss", CronEnchantBssHandler())
    register_handler("cutscenecharacterdata.bss", CutsceneCharacterDataBssHandler())
    register_handler("deliverer.bss", DelivererBssHandler())
    register_handler(
        "dropuihuntinggroundinfo.bss",
        DropUiHuntingGroundInfoBssHandler(),
    )
    register_handler("dropuimaincategoryinfo.bss", DropUiMainCategoryInfoBssHandler())
    register_handler("dropuisubcategoryinfo.bss", DropUiSubCategoryInfoBssHandler())
    register_handler("dropuitaginfo.bss", DropUiTagInfoBssHandler())
    register_handler("edaniaetcoptionstaticstatus.bss", EdaniaEtcOptionBssHandler())
    register_handler("edaniapvpdayoptionstaticstatus.bss", EdaniaPvpDayOptionBssHandler())
    register_handler("edaniaregioninfo.bss", EdaniaRegionInfoBssHandler())
    register_handler("effectfilename.bss", EffectFileNameBssHandler())
    register_handler("elementalmonsterreward.bss", ElementalMonsterRewardBssHandler())
    register_handler("elementalmonsterstat.bss", ElementalMonsterStatBssHandler())
    register_handler("employeeexp.bss", EmployeeExpBssHandler())
    register_handler("employeestaticstatus.bss", EmployeeStaticStatusBssHandler())
    register_handler("enchantfailcountexpstaticstatus.bss", EnchantFailCountExpBssHandler())
    register_handler("entercondition.bss", EnterConditionHandler())
    register_handler("equipitemchanage.bss", EquipItemChanageBssHandler())
    for name in EMPTY_PABR_TABLES:
        register_handler(name, EmptyTableHandler(name, parse_empty_pabr_table))
    register_handler("encyclopedia.bss", EncyclopediaBssHandler())
    register_handler("experience.bss", ExperienceBssHandler())
    register_handler("exploration.bss", ExplorationBssHandler())
    register_handler("explorepointexperiencenew.bss", ExplorePointExperienceBssHandler())
    register_handler("familyskillcommon.bss", FamilySkillCommonBssHandler())
    register_handler("fairyequipskill.bss", FairyEquipSkillBssHandler())
    for file_name in ("fairyfeedenchantfailcount.bss", "fairyfeedenchantfailcount.dbss"):
        register_handler(file_name, FairyFeedEnchantFailCountHandler(file_name))
    register_handler("fairyfeedenchantfailcountoffset.dbss", fairy_feed_enchant_fail_count_offset_handler())
    register_handler("fairyupgraderate.bss", FairyUpgradeRateBssHandler())
    register_handler("familyworkoption.bss", FamilyWorkOptionHandler())
    register_handler("feverquestdatatable.bss", FeverQuestDataTableBssHandler())
    register_handler("fevertimeskill.bss", FeverTimeSkillBssHandler())
    register_handler("fieldinfo.bss", FieldInfoBssHandler())
    register_handler("fishcompetition.bss", FishCompetitionBssHandler())
    register_handler("fitnessmaxlevel.bss", FitnessMaxLevelBssHandler())
    register_handler("funtitureiteminfo.bss", FuntitureItemInfoBssHandler())
    register_handler("gameoption.bss", GameOptionBssHandler())
    register_handler("groupcameradata.bss", GroupCameraDataBssHandler())
    register_handler("growthpasslinkdata.bss", GrowthPassLinkDataBssHandler())
    register_handler(
        "guildhousecraftskillreverselinklist.bss",
        GuildHouseCraftSkillReverseLinkListBssHandler(),
    )
    register_handler("guildrightnewstaticstatus.bss", GuildRightNewStaticStatusBssHandler())
    register_handler("guildskill.bss", GuildSkillBssHandler())
    register_handler(
        "hardcorecharacterstatstaticstatus.bss",
        HardcoreCharacterStatBssHandler(),
    )
    register_handler(
        "hardcorerandomspawncharacterstaticstatusmanager.bss",
        HardcoreRandomSpawnCharacterStaticStatusManagerBssHandler(),
    )
    register_handler("houseinfo.bss", HouseInfoBssHandler())
    register_handler("instancefieldmapinfo.bss", InstanceFieldMapInfoBssHandler())
    register_handler("intimacyinfo.bss", IntimacyInfoBssHandler())
    register_handler("inventorycategorysort.bss", InventoryCategorySortBssHandler())
    register_handler("bossinfostaicstatusmanager.bss", BossInfoStaicStatusManagerBssHandler())
    register_handler("boss_spawn.bss", BossSpawnBssHandler())
    register_handler("boss_spawnlevel.bss", BossSpawnLevelBssHandler())
    register_handler("bossmonsterhpsyncstaticstatus.bss", BossMonsterHpSyncStaticStatusBssHandler())
    register_handler("enchantactiveskillitem.bss", EnchantActiveSkillItemHandler())
    register_handler("extractblackstone.bss", ExtractBlackStoneHandler())
    register_handler("itembuildkit.bss", ItemBuildKitBssHandler())
    register_handler("itemchange.bss", ItemChangeBssHandler())
    register_handler("itemeffectgroupstaticstatus.bss", ItemEffectGroupBssHandler())
    register_handler("itemequipgroup.bss", ItemEquipGroupBssHandler())
    register_handler("itemexchangesource.bss", ItemExchangeSourceBssHandler())
    register_handler("itemgroupingstaticstatus.bss", ItemGroupingBssHandler())
    register_handler("itemexchangetoclassmapkey.bss", ItemExchangeToClassMapKeyBssHandler())
    register_handler("itemimprovementdefaultdisplaylist.bss", ItemImprovementDefaultDisplayListBssHandler())
    register_handler("itemlinkprice.bss", ItemLinkPriceHandler())
    register_handler("instancefieldcommonlimitentertime.bss", InstanceFieldCommonLimitEnterTimeHandler())
    register_handler("journalinfostaticstatusv2.bss", JournalInfoV2Handler())
    register_handler("monsterbuffzone.bss", MonsterBuffZoneHandler())
    register_handler("remotequestlist.bss", RemoteQuestListHandler())
    register_handler("sequentialqueststaticstatusmanager.bss", SequentialQuestHandler())
    register_handler("simplesequence.bss", SimpleSequenceHandler())
    register_sequence_script_handlers()
    register_handler("guildbossfieldinfo.bss", GuildBossFieldInfoHandler())
    register_handler("guildhonorsystem.bss", GuildHonorSystemHandler())
    register_handler("itemmaingroup.bss", ItemMainGroupBssHandler())
    register_handler("itemmeshstaticstatus.bss", ItemMeshStaticStatusBssHandler())
    register_handler("itemmarketcategory.bss", ItemMarketCategoryBssHandler())
    register_handler("itemtradeetc.bss", ItemTradeEtcBssHandler())
    register_handler("itemviewstackenchantgroupss.bss", ItemViewStackEnchantGroupSsBssHandler())
    register_handler("jewelgroupstaticstatus.bss", JewelGroupStaticStatusBssHandler())
    register_handler(
        "jewelspecialslotsgroupstaticstatus.bss",
        JewelSpecialSlotsGroupStaticStatusBssHandler(),
    )
    register_handler(
        "knowledgelearningcharacterkey.bss",
        KnowledgeLearningCharacterKeyBssHandler(),
    )
    register_handler("landscapepaintingdropstaticstatus.bss", LandscapePaintingDropBssHandler())
    register_handler("letter.bss", LetterBssHandler())
    register_handler("lifeequipitemstaticstatusmanager.bss", LifeEquipItemStaticStatusManagerBssHandler())
    register_handler("lifeexpmaxlevel.bss", LifeExpMaxLevelBssHandler())
    register_handler("lightstoneset.bss", LightstoneSetBssHandler())
    register_handler("limiteditemsubgroup.bss", LimitedItemSubGroupBssHandler())
    register_handler("manufacture.bss", ManufactureBssHandler())
    register_handler("manufactureitemnaminginfo.bss", ManufactureItemNamingInfoBssHandler())
    register_handler("mansionlandinfo.bss", MansionLandInfoBssHandler())
    register_handler("mansionpartinfo.bss", MansionPartInfoBssHandler())
    register_handler("masterlessservantstaticstatus.bss", MasterlessServantStaticStatusBssHandler())
    # One layout for the eight life skill mastery tables, each with its own columns.
    for mastery_table in MASTERY_TABLES:
        register_handler(mastery_table.file_name, MasteryStatDataBssHandler(mastery_table))
    register_handler("menu.bss", MenuBssHandler())
    register_handler("midiinstrument.bss", MidiInstrumentBssHandler())
    register_handler("minigamefind.bss", MiniGameFindBssHandler())
    register_handler("multiplequest.bss", MultipleQuestBssHandler())
    register_handler("nakmessagerenewelss.bss", NakMessageRenewelBssHandler())
    register_handler("swapcharactersequence.bss", SwapCharacterSequenceHandler())
    register_handler("tutorial.bss", TutorialHandler())
    register_handler("beginnerroadmapdata.bss", BeginnerRoadmapHandler())
    register_handler("journalinfostaticstatus.bss", JournalInfoHandler())
    register_handler("eventguidess.bss", EventGuideHandler())
    register_handler("eventmanagement.bss", EventManagementHandler())
    register_handler("nodeexperience.bss", NodeExperienceBssHandler())
    register_handler("selectbox.bss", SelectBoxBssHandler())
    # Clients up to 2783 ship these two as a `.dbss` with an offset index.
    for file_name in ("servant.bss", "servant.dbss"):
        register_handler(file_name, ServantBssHandler())
    register_handler("servantoffset.dbss", servant_offset_handler())
    register_handler("servantexperiencemaxlevel.bss", ServantExperienceMaxLevelBssHandler())
    for file_name in ("servantmating.bss", "servantmating.dbss"):
        register_handler(file_name, ServantMatingBssHandler())
    register_handler("servantmatingoffset.dbss", servant_mating_offset_handler())
    register_handler("npcgiftetc.bss", NpcGiftEtcBssHandler())
    register_handler("npcsimply.bss", NpcSimplyBssHandler())
    register_handler("oceansiegereviveposition.bss", OceanSiegeRevivePositionBssHandler())
    register_handler("oceansiegereward.bss", OceanSiegeRewardBssHandler())
    register_handler("olviaacademycurriculumss.bss", OlviaAcademyCurriculumBssHandler())
    register_handler("olviaacademypassstaticstatusmanager.bss", OlviaAcademyPassBssHandler())
    # The land siege tables of the same shapes as the ocean siege ones.
    register_handler("siege2024rewardstaticstatus.bss", OceanSiegeRewardBssHandler("siege2024rewardstaticstatus.bss"))
    register_handler(
        "siege2024revivepositionstaticstatus.bss", OceanSiegeRevivePositionBssHandler(parse_siege2024_revive_positions)
    )
    register_handler("majorsiegerewardstaticstatus.bss", MajorSiegeRewardBssHandler())
    register_handler("sessionleveloption.bss", SessionLevelOptionBssHandler())
    register_handler("shadowarenaattendance.bss", ShadowArenaAttendanceBssHandler())
    register_handler("shadowarenaskin.bss", ShadowArenaSkinBssHandler())
    register_handler("siegerewarddata.bss", SiegeRewardDataBssHandler())
    register_handler("siegeupgradedata.bss", SiegeUpgradeDataBssHandler())
    register_handler("tax.bss", TaxBssHandler())
    # One handler for the small option tables (PABR and bare), each with its own layout.
    for value_table in VALUE_TABLES:
        for file_name in value_table.file_names:
            register_handler(file_name, PabrValuesBssHandler(value_table))
    register_handler("palacemanagementstaticstatus.bss", PalaceManagementBssHandler())
    register_handler("pcgrowthdefaultcharacterkey.bss", PcGrowthDefaultCharacterKeyBssHandler())
    register_handler("pcgrowthsimply.bss", PcGrowthSimplyBssHandler())
    register_handler("pcroommaid.bss", PcRoomMaidBssHandler())
    register_handler("personalnotifyitemlist.bss", PersonalNotifyItemListBssHandler())
    register_handler("petequipskill.bss", PetEquipSkillBssHandler())
    register_handler("petupgraderesult.bss", PetUpgradeResultBssHandler())
    register_handler("possiblefusionpet.bss", PossibleFusionPetBssHandler())
    register_handler("plantexchangegroup.bss", PlantExchangeGroupBssHandler())
    register_handler("plantworker.bss", PlantWorkerBssHandler())
    register_handler(
        "plantworkerpassiveskill.bss",
        PlantWorkerPassiveSkillBssHandler(),
    )
    register_handler("plantworkerselect.bss", PlantWorkerSelectBssHandler())
    register_handler("planttown.bss", PlantTownBssHandler())
    register_handler("plantupgradeparam.bss", PlantUpgradeParamBssHandler())
    register_handler("plantupgraderesource.bss", PlantUpgradeResourceBssHandler())
    register_handler("privateskill.bss", PrivateSkillHandler())
    register_handler("publicskill.bss", PublicSkillHandler())
    register_handler("questjournalvideoinfo.bss", QuestJournalVideoInfoBssHandler())
    register_handler("questprogressgroup.bss", QuestProgressGroupBssHandler())
    register_handler("questrandomgroup.bss", QuestRandomGroupBssHandler())
    # One layout for the four quest lists, each with its own LOC type.
    for name, loc_type in QUEST_LIST_LOC_TYPES.items():
        register_handler(name, QuestListBssHandler(loc_type, has_event_period=name in EVENT_PERIOD_LISTS))
    # One layout for the NPC dialog that gives and that takes each quest.
    for name in ("acceptquest.bss", "completequest.bss"):
        register_handler(name, QuestNpcBssHandler(name))
    register_handler("regiongroupinfo.bss", RegionGroupInfoBssHandler())
    register_handler("regioninfo.bss", RegionInfoBssHandler())
    register_handler("regioninfo_linkandcheckvalid2.bss", RegionLinkBssHandler())
    register_handler("regionmapinfo.bss", RegionMapInfoBssHandler())
    register_handler("rosewarrevivepositionstaticstatus.bss", RoseWarRevivePositionStaticStatusBssHandler())
    register_handler("rosewarrewardstaticstatus.bss", RoseWarRewardStaticStatusBssHandler())
    # One layout for the combat skill point and guild point max levels.
    for name in ("skillexperiencemaxlevel.bss", "guildskillexperiencemaxlevel.bss"):
        register_handler(name, SkillExperienceMaxLevelBssHandler())
    register_handler("skillgroup.bss", SkillGroupBssHandler())
    register_handler("snowboard.bss", SnowboardBssHandler())
    register_handler("specialenchantitem.bss", SpecialEnchantItemBssHandler())
    register_handler("specialpass.bss", SpecialPassHandler())
    register_handler("specialquestinfo.bss", SpecialQuestInfoBssHandler())
    register_handler("stringtable.bss", StringTableBssHandler())
    register_handler("submenu.bss", SubmenuBssHandler())
    register_handler("territoryinfo.bss", TerritoryInfoBssHandler())
    register_handler("titlecategory.bss", TitleCategoryBssHandler())
    # One layout for the quests per region and per quest type.
    for quest_table in QUEST_COUNT_TABLES:
        register_handler(quest_table.file_name, TotalQuestCountBssHandler(quest_table))
    register_handler("tradeexperiencess.bss", TradeExperienceSsBssHandler())
    register_handler("traininglevelskillstat.bss", TrainingLevelSkillStatBssHandler())
    # One layout for the three skill windows.
    for window in ("combat", "awakening", "succession"):
        register_handler(f"ui_skillgroup_{window}.bss", UiSkillGroupBssHandler())
    register_handler("uigrowthpasslayout.bss", UiGrowthPassLayoutBssHandler())
    register_handler("usernpc.bss", UserNpcBssHandler())
    register_handler("weburl.bss", WebUrlBssHandler())
    # Client 3537 renamed weburl.bss and widened its insert lists (Layout 3).
    register_handler("weburlstaticstatusmanager.bss", WebUrlBssHandler())
    register_handler("workertradeevent.bss", WorkerTradeEventBssHandler())
    register_handler("workertradeeventnode.bss", WorkerTradeEventNodeBssHandler())
    register_handler("workertradeitem.bss", WorkerTradeItemBssHandler())
    register_handler("workertrademainnode.bss", WorkerTradeMainNodeBssHandler())
    register_handler("worldmapdecostaticstatusmanager.bss", WorldmapDecoBssHandler())
    register_handler("worldmaphousedecostaticstatusmanager.bss", WorldmapHouseDecoBssHandler())
    register_handler("yachtautobubbletextinfo.bss", YachtAutoBubbleTextInfoHandler())
    register_handler("yachtgameboardinfo.bss", YachtGameBoardInfoHandler())
    register_handler("yachthandrank.bss", YachtHandRankHandler())
    register_handler("yachtnpcdiceinfo.bss", YachtNpcDiceInfoBssHandler())
    register_handler("zodiacsignindex.bss", ZodiacSignIndexHandler())
    register_handler("blackspiritchangeformcondition.bss", BlackSpiritChangeFormConditionBssHandler())
    register_handler("charactervoice.bss", CharacterVoiceBssHandler())
    register_handler("duelcharacter.bss", DuelCharacterBssHandler())
    register_handler("playercharacterstatic.bss", PlayerCharacterStaticBssHandler())
    register_handler("cashproduct_grouplist.bss", CashProductGroupListHandler())
    register_handler("cashproduct_instant.bss", CashProductInstantHandler())
    register_handler("cashproductcachedata.bss", CashProductCacheDataHandler())
    register_handler("exchangecoin.bss", ExchangeCoinHandler())
    register_handler("instancedungeonskillinfo.bss", InstanceDungeonSkillInfoBssHandler())
    register_handler("rewardmarket.bss", RewardMarketHandler())
    register_handler("skillawakeningability2.bss", SkillAwakeningAbility2Handler())
    register_handler("skillclasstypelist.bss", SkillClassTypeListHandler())
    register_handler("pcactionpackagename.bss", PcActionPackageNameBssHandler())
    register_handler("skillcomboguide.bss", SkillComboGuideBssHandler())
    register_handler("skillfusionslotlist.bss", SkillFusionSlotListBssHandler())
    register_handler("skillquickslotinfo.bss", SkillQuickSlotInfoBssHandler())
    register_handler("uipracticeskilltreelayout.bss", UiPracticeSkillTreeLayoutBssHandler())
    # One grid layout for the guild, fusion, life skill and territory policy trees.
    for name in SKILL_TREE_FILES:
        register_handler(name, UiSkillTreeLayoutBssHandler())
    register_handler("contentsschedulerss.bss", ContentsSchedulerHandler())
    register_handler("employeejobslotstaticstatus.bss", EmployeeJobSlotHandler())
    register_handler("instancefieldcommon.bss", InstanceFieldCommonHandler())
    register_handler("instancefieldrank.bss", InstanceFieldRankHandler())
    register_handler("instancefieldranking.bss", InstanceFieldRankingHandler())
    register_handler("instancefieldrankingmanage.bss", InstanceFieldRankingManageHandler())
    register_handler("instancespawninfo.bss", InstanceSpawnInfoHandler())
    register_handler("monsterbuffzonegroup.bss", MonsterBuffZoneGroupHandler())
    register_handler("solareoptionstaticstatusmanager.bss", SolareOptionHandler())
    # One handler for the seven world map grids; each kind joins its cell values.
    for grid_kind in GRID_KINDS:
        register_handler(grid_kind.file_name, WorldMapGridHandler(grid_kind))
    # Every `<x>_<y>.bss` spawn grid cell reads under the one grid cell key.
    register_handler(CELL_FILE_KEY, SpawnGridCellHandler())
    register_handler(FIELDGRIDINFO_FILE, FieldGridInfoHandler())
    register_handler(FILEINFO_FILE, FileInfoHandler())
