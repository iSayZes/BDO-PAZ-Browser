"""Client ranges of multi-layout handlers and the try order they give."""
from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass

import pytest

from bdo_preview import set_handler_client
from _common.client_versions import ClientRange, client_order, parse_with_layouts
from _common.data_deps import CLIENT, client_ranges_dep, client_ranges_digest, recording
from _common.equipskill_roll import LAYOUTS as EQUIPSKILL_ROLL_LAYOUTS
from _common.zodiacsign.parser import LAYOUTS as ZODIACSIGN_LAYOUTS
from _bss.actionverification.parser import LAYOUTS as ACTIONVERIFICATION_LAYOUTS
from _bss.audioinfo.parser import LAYOUTS as AUDIOINFO_LAYOUTS
from _bss.autoquest.parser import LAYOUTS as AUTOQUEST_LAYOUTS
from _bss.barter_normal.parser import LAYOUTS as BARTER_NORMAL_LAYOUTS
from _bss.barter_npclist.parser import LAYOUTS as BARTER_NPCLIST_LAYOUTS
from _bss.barter_special.parser import LAYOUTS as BARTER_SPECIAL_LAYOUTS
from _bss.bartersubgroup.parser import LAYOUTS as BARTERSUBGROUP_LAYOUTS
from _bss.baseobject.parser import LAYOUTS as BASEOBJECT_LAYOUTS
from _bss.bdoservanttitless.parser import LAYOUTS as BDOSERVANTTITLESS_LAYOUTS
from _bss.boss_spawn.parser import LAYOUTS as BOSS_SPAWN_LAYOUTS
from _bss.boss_spawnlevel.parser import LAYOUTS as BOSS_SPAWNLEVEL_LAYOUTS
from _bss.bossinfostaicstatusmanager.parser import LAYOUTS as BOSSINFOSTAICSTATUSMANAGER_LAYOUTS
from _bss.bossmonsterhpsyncstaticstatus.parser import LAYOUTS as BOSSMONSTERHPSYNCSTATICSTATUS_LAYOUTS
from _bss.buffitemautousestaticstatus.parser import LAYOUTS as BUFFITEMAUTOUSESTATICSTATUS_LAYOUTS
from _bss.buffsimply.parser import LAYOUTS as BUFFSIMPLY_LAYOUTS
from _bss.buildingsource.parser import LAYOUTS as BUILDINGSOURCE_LAYOUTS
from _bss.carriagechar.parser import LAYOUTS as CARRIAGECHAR_LAYOUTS
from _bss.cashproductcachedata.parser import LAYOUTS as CASHPRODUCTCACHEDATA_LAYOUTS
from _bss.charactersimply.parser import LAYOUTS as CHARACTERSIMPLY_LAYOUTS
from _bss.charactertrigger.parser import LAYOUTS as CHARACTERTRIGGER_LAYOUTS
from _bss.charactervoice.parser import LAYOUTS as CHARACTERVOICE_LAYOUTS
from _bss.cutscenecharacterdata.parser import LAYOUTS as CUTSCENECHARACTERDATA_LAYOUTS
from _bss.deliverer.parser import LAYOUTS as DELIVERER_LAYOUTS
from _bss.dropuihuntinggroundinfo.parser import LAYOUTS as DROPUIHUNTINGGROUNDINFO_LAYOUTS
from _bss.edaniaetcoptionstaticstatus.parser import LAYOUTS as EDANIAETCOPTIONSTATICSTATUS_LAYOUTS
from _bss.effectfilename.parser import LAYOUTS as EFFECTFILENAME_LAYOUTS
from _bss.elementalmonsterreward.parser import LAYOUTS as ELEMENTALMONSTERREWARD_LAYOUTS
from _bss.elementalmonsterstat.parser import LAYOUTS as ELEMENTALMONSTERSTAT_LAYOUTS
from _bss.employeeexp.parser import LAYOUTS as EMPLOYEEEXP_LAYOUTS
from _bss.employeejobslotstaticstatus.parser import LAYOUTS as EMPLOYEEJOBSLOTSTATICSTATUS_LAYOUTS
from _bss.employeestaticstatus.parser import LAYOUTS as EMPLOYEESTATICSTATUS_LAYOUTS
from _bss.encyclopedia.parser import LAYOUTS as ENCYCLOPEDIA_LAYOUTS
from _bss.eventguidess.parser import LAYOUTS as EVENTGUIDESS_LAYOUTS
from _bss.eventmanagement.parser import LAYOUTS as EVENTMANAGEMENT_LAYOUTS
from _bss.exchangecoin.parser import LAYOUTS as EXCHANGECOIN_LAYOUTS
from _bss.experience.parser import LAYOUTS as EXPERIENCE_LAYOUTS
from _bss.experiencedata.parser import LAYOUTS as EXPERIENCEDATA_LAYOUTS
from _bss.exploration.parser import LAYOUTS as EXPLORATION_LAYOUTS
from _bss.fairyfeedenchantfailcount.parser import LAYOUTS as FAIRYFEEDENCHANTFAILCOUNT_LAYOUTS
from _bss.fairyupgraderate.parser import LAYOUTS as FAIRYUPGRADERATE_LAYOUTS
from _bss.fieldinfo.parser import LAYOUTS as FIELDINFO_LAYOUTS
from _bss.gameoption.layouts import LAYOUTS as GAMEOPTION_LAYOUTS
from _bss.groupcameradata.parser import LAYOUTS as GROUPCAMERADATA_LAYOUTS
from _bss.guildhonorsystem.parser import LAYOUTS as GUILDHONORSYSTEM_LAYOUTS
from _bss.hardcorecharacterstatstaticstatus.parser import LAYOUTS as HARDCORECHARACTERSTATSTATICSTATUS_LAYOUTS
from _bss.hardcorerandomspawncharacterstaticstatusmanager.parser import LAYOUTS as HARDCORERANDOMSPAWNCHARACTERSTATICSTATUSMANAGER_LAYOUTS
from _bss.houseinfo.parser import LAYOUTS as HOUSEINFO_LAYOUTS
from _bss.instancedungeonskillinfo.parser import LAYOUTS as INSTANCEDUNGEONSKILLINFO_LAYOUTS
from _bss.instancefieldcommon.parser import LAYOUTS as INSTANCEFIELDCOMMON_LAYOUTS
from _bss.instancefieldmapinfo.parser import LAYOUTS as INSTANCEFIELDMAPINFO_LAYOUTS
from _bss.instancefieldrank.layouts import LAYOUTS as INSTANCEFIELDRANK_LAYOUTS
from _bss.instancespawninfo.parser import LAYOUTS as INSTANCESPAWNINFO_LAYOUTS
from _bss.intimacyinfo.parser import LAYOUTS as INTIMACYINFO_LAYOUTS
from _bss.itembuildkit.parser import LAYOUTS as ITEMBUILDKIT_LAYOUTS
from _bss.itemchange.parser import LAYOUTS as ITEMCHANGE_LAYOUTS
from _bss.itemeffectgroupstaticstatus.parser import LAYOUTS as ITEMEFFECTGROUPSTATICSTATUS_LAYOUTS
from _bss.itemexchangesource.parser import LAYOUTS as ITEMEXCHANGESOURCE_LAYOUTS
from _bss.itemmaingroup.parser import LAYOUTS as ITEMMAINGROUP_LAYOUTS
from _bss.itemmeshstaticstatus.parser import LAYOUTS as ITEMMESHSTATICSTATUS_LAYOUTS
from _bss.journalinfostaticstatus.parser import LAYOUTS as JOURNALINFOSTATICSTATUS_LAYOUTS
from _bss.knowledgelearningcharacterkey.parser import LAYOUTS as KNOWLEDGELEARNINGCHARACTERKEY_LAYOUTS
from _bss.landscapepaintingdropstaticstatus.parser import LAYOUTS as LANDSCAPEPAINTINGDROPSTATICSTATUS_LAYOUTS
from _bss.letter.parser import LAYOUTS as LETTER_LAYOUTS
from _bss.limiteditemsubgroup.parser import LAYOUTS as LIMITEDITEMSUBGROUP_LAYOUTS
from _bss.majorsiegerewardstaticstatus.parser import LAYOUTS as MAJORSIEGEREWARDSTATICSTATUS_LAYOUTS
from _bss.mansionlandinfo.parser import LAYOUTS as MANSIONLANDINFO_LAYOUTS
from _bss.mansionpartinfo.parser import LAYOUTS as MANSIONPARTINFO_LAYOUTS
from _bss.manufacture.parser import LAYOUTS as MANUFACTURE_LAYOUTS
from _bss.masterlessservantstaticstatus.parser import LAYOUTS as MASTERLESSSERVANTSTATICSTATUS_LAYOUTS
from _bss.masterystatdata.spec import ALCHEMY as ALCHEMY_MASTERY
from _bss.midiinstrument.parser import LAYOUTS as MIDIINSTRUMENT_LAYOUTS
from _bss.minigamefind.parser import LAYOUTS as MINIGAMEFIND_LAYOUTS
from _bss.monsterbuffzonegroup.parser import LAYOUTS as MONSTERBUFFZONEGROUP_LAYOUTS
from _bss.nakmessagerenewelss.parser import LAYOUTS as NAKMESSAGERENEWELSS_LAYOUTS
from _bss.npcsimply.parser import LAYOUTS as NPCSIMPLY_LAYOUTS
from _bss.oceansiegereward.parser import LAYOUTS as OCEANSIEGEREWARD_LAYOUTS
from _bss.palacemanagementstaticstatus.parser import LAYOUTS as PALACEMANAGEMENTSTATICSTATUS_LAYOUTS
from _bss.pcgrowthdefaultcharacterkey.parser import LAYOUTS as PCGROWTHDEFAULTCHARACTERKEY_LAYOUTS
from _bss.pcroommaid.parser import LAYOUTS as PCROOMMAID_LAYOUTS
from _bss.petupgraderesult.parser import LAYOUTS as PETUPGRADERESULT_LAYOUTS
from _bss.plantexchangegroup.parser import LAYOUTS as PLANTEXCHANGEGROUP_LAYOUTS
from _bss.plantworker.parser import LAYOUTS as PLANTWORKER_LAYOUTS
from _bss.plantworkerpassiveskill.parser import LAYOUTS as PLANTWORKERPASSIVESKILL_LAYOUTS
from _bss.plantworkerselect.parser import LAYOUTS as PLANTWORKERSELECT_LAYOUTS
from _bss.playercharacterstatic.parser import LAYOUTS as PLAYERCHARACTERSTATIC_LAYOUTS
from _bss.possiblefusionpet.parser import LAYOUTS as POSSIBLEFUSIONPET_LAYOUTS
from _bss.privateskill.parser import LAYOUTS as PRIVATESKILL_LAYOUTS
from _bss.questnpc.parser import LAYOUTS as QUESTNPC_LAYOUTS
from _bss.regiongroupinfo.parser import LAYOUTS as REGIONGROUPINFO_LAYOUTS
from _bss.regioninfo.layouts import LAYOUTS as REGIONINFO_LAYOUTS
from _bss.regionmapinfo.parser import LAYOUTS as REGIONMAPINFO_LAYOUTS
from _bss.rewardmarket.parser import LAYOUTS as REWARDMARKET_LAYOUTS
from _bss.rosewarrevivepositionstaticstatus.parser import LAYOUTS as ROSEWARREVIVEPOSITIONSTATICSTATUS_LAYOUTS
from _bss.rosewarrewardstaticstatus.parser import LAYOUTS as ROSEWARREWARDSTATICSTATUS_LAYOUTS
from _bss.sequencedatatable.parser import LAYOUTS as SEQUENCEDATATABLE_LAYOUTS
from _bss.sequencetriggerdata.parser import LAYOUTS as SEQUENCETRIGGERDATA_LAYOUTS
from _bss.servant.parser import LAYOUTS as SERVANT_LAYOUTS
from _bss.servantexperiencemaxlevel.parser import LAYOUTS as SERVANTEXPERIENCEMAXLEVEL_LAYOUTS
from _bss.servantmating.parser import LAYOUTS as SERVANTMATING_LAYOUTS
from _bss.sessionleveloption.parser import LAYOUTS as SESSIONLEVELOPTION_LAYOUTS
from _bss.shadowarenaskin.parser import LAYOUTS as SHADOWARENASKIN_LAYOUTS
from _bss.siegeupgradedata.parser import LAYOUTS as SIEGEUPGRADEDATA_LAYOUTS
from _bss.skillawakeningability2.parser import LAYOUTS as SKILLAWAKENINGABILITY2_LAYOUTS
from _bss.skillclasstypelist.parser import LAYOUTS as SKILLCLASSTYPELIST_LAYOUTS
from _bss.solareoptionstaticstatusmanager.parser import LAYOUTS as SOLAREOPTIONSTATICSTATUSMANAGER_LAYOUTS
from _bss.spawnplacementfieldgrid.parser import LAYOUTS as SPAWNPLACEMENTFIELDGRID_LAYOUTS
from _bss.specialenchantitem.parser import LAYOUTS as SPECIALENCHANTITEM_LAYOUTS
from _bss.specialpass.parser import LAYOUTS as SPECIALPASS_LAYOUTS
from _bss.stringtable.parser import LAYOUTS as STRINGTABLE_LAYOUTS
from _bss.territoryinfo.parser import LAYOUTS as TERRITORYINFO_LAYOUTS
from _bss.tutorial.parser import LAYOUTS as TUTORIAL_LAYOUTS
from _bss.tutorial_startevent.parser import LAYOUTS as TUTORIAL_STARTEVENT_LAYOUTS
from _bss.ui_skillgroup.parser import LAYOUTS as UI_SKILLGROUP_LAYOUTS
from _bss.uiskilltreelayout.parser import LAYOUTS as UISKILLTREELAYOUT_LAYOUTS
from _bss.videotriggerdata.parser import LAYOUTS as VIDEOTRIGGERDATA_LAYOUTS
from _bss.weburl.parser import LAYOUTS as WEBURL_LAYOUTS
from _bss.workertrade.rows import LAYOUTS as WORKERTRADE_LAYOUTS
from _bss.workertradeeventnode.parser import LAYOUTS as WORKERTRADEEVENTNODE_LAYOUTS
from _bss.worldmaphousedecostaticstatusmanager.parser import LAYOUTS as WORLDMAPHOUSEDECOSTATICSTATUSMANAGER_LAYOUTS
from _bss.yachtautobubbletextinfo.parser import LAYOUTS as YACHTAUTOBUBBLETEXTINFO_LAYOUTS
from _bss.yachtgameboardinfo.parser import LAYOUTS as YACHTGAMEBOARDINFO_LAYOUTS
from _bss.yachtnpcdiceinfo.parser import LAYOUTS as YACHTNPCDICEINFO_BSS_LAYOUTS
from _dbss.actionexp.parser import LAYOUTS as ACTIONEXP_LAYOUTS
from _dbss.alchemystonechange.parser import LAYOUTS as ALCHEMYSTONECHANGE_LAYOUTS
from _dbss.attendance.parser import LAYOUTS as ATTENDANCE_LAYOUTS
from _dbss.auction.parser import LAYOUTS as AUCTION_LAYOUTS
from _dbss.battletier.parser import LAYOUTS as BATTLETIER_LAYOUTS
from _dbss.base_dialog.parser import LAYOUTS as BASE_DIALOG_LAYOUTS
from _dbss.buff.parser import LAYOUTS as BUFF_LAYOUTS
from _dbss.buildingupgrade.parser import LAYOUTS as BUILDINGUPGRADE_LAYOUTS
from _dbss.cashchoose.parser import LAYOUTS as CASHCHOOSE_LAYOUTS
from _dbss.cashitemmarketsetting.parser import LAYOUTS as CASHITEMMARKETSETTING_LAYOUTS
from _dbss.cashproduct.parser import LAYOUTS as CASHPRODUCT_LAYOUTS
from _dbss.challenge.parser import LAYOUTS as CHALLENGE_LAYOUTS
from _dbss.characteraudioradius.parser import LAYOUTS as CHARACTERAUDIORADIUS_LAYOUTS
from _dbss.characterfunction.layout import LAYOUTS as CHARACTERFUNCTION_LAYOUTS
from _dbss.characterobject.parser import LAYOUTS as CHARACTEROBJECT_LAYOUTS
from _dbss.characterspawntype.parser import LAYOUTS as CHARACTERSPAWNTYPE_LAYOUTS
from _dbss.characterstatic.layouts import LAYOUTS as CHARACTERSTATIC_LAYOUTS
from _dbss.collect.parser import LAYOUTS as COLLECT_LAYOUTS
from _dbss.collectresourcename.parser import LAYOUTS as COLLECTRESOURCENAME_LAYOUTS
from _dbss.commandtooltip.parser import LAYOUTS as COMMANDTOOLTIP_LAYOUTS
from _dbss.cultivationweather.parser import LAYOUTS as CULTIVATIONWEATHER_LAYOUTS
from _dbss.cutscene.parser import LAYOUTS as CUTSCENE_LAYOUTS
from _dbss.detail_dialog.parser import LAYOUTS as DETAIL_DIALOG_LAYOUTS
from _dbss.displayexchangeitemnpc.parser import LAYOUTS as DISPLAYEXCHANGEITEMNPC_LAYOUTS
from _dbss.dyeingpalette.parser import LAYOUTS as DYEINGPALETTE_LAYOUTS
from _dbss.employeecharactership.parser import LAYOUTS as EMPLOYEECHARACTERSHIP_LAYOUTS
from _dbss.employeeclientspawn.parser import LAYOUTS as EMPLOYEECLIENTSPAWN_LAYOUTS
from _dbss.employeespawninfo.parser import LAYOUTS as EMPLOYEESPAWNINFO_LAYOUTS
from _dbss.enchantstaticstatus.parser import LAYOUTS as ENCHANTSTATICSTATUS_LAYOUTS
from _dbss.fairyfeedingitem.parser import LAYOUTS as FAIRYFEEDINGITEM_LAYOUTS
from _dbss.familyskill.parser import LAYOUTS as FAMILYSKILL_LAYOUTS
from _dbss.fieldboss.parser import LAYOUTS as FIELDBOSS_LAYOUTS
from _dbss.findpartycategory.parser import LAYOUTS as FINDPARTYCATEGORY_LAYOUTS
from _dbss.floatfishing.parser import LAYOUTS as FLOATFISHING_LAYOUTS
from _dbss.floatfishingpoint.parser import LAYOUTS as FLOATFISHINGPOINT_LAYOUTS
from _dbss.form.parser import LAYOUTS as FORM_LAYOUTS
from _dbss.growthpasscategory.parser import LAYOUTS as GROWTHPASSCATEGORY_LAYOUTS
from _dbss.growthpasstotalreward.parser import LAYOUTS as GROWTHPASSTOTALREWARD_LAYOUTS
from _dbss.guildboss.parser import LAYOUTS as GUILDBOSS_LAYOUTS
from _dbss.guildhouseinfo.parser import LAYOUTS as GUILDHOUSEINFO_LAYOUTS
from _dbss.guildmanufacture.parser import LAYOUTS as GUILDMANUFACTURE_LAYOUTS
from _dbss.guildquest.parser import LAYOUTS as GUILDQUEST_LAYOUTS, parse_guildquest_records
from _dbss.houseinforeceipe.parser import LAYOUTS as HOUSEINFORECEIPE_LAYOUTS
from _dbss.houseworking.parser import LAYOUTS as HOUSEWORKING_LAYOUTS
from _dbss.innstaticstatus.parser import LAYOUTS as INNSTATICSTATUS_LAYOUTS
from _dbss.instancedungeonpc.parser import LAYOUTS as INSTANCEDUNGEONPC_LAYOUTS
from _dbss.instancedungeonskillstatic.parser import LAYOUTS as INSTANCEDUNGEONSKILLSTATIC_LAYOUTS
from _dbss.instancefieldreward.parser import LAYOUTS as INSTANCEFIELDREWARD_LAYOUTS
from _dbss.instancefieldscript.parser import LAYOUTS as INSTANCEFIELDSCRIPT_LAYOUTS
from _dbss.interiorrelationpoint.parser import LAYOUTS as INTERIORRELATIONPOINT_LAYOUTS
from _dbss.intimacyrelation.parser import LAYOUTS as INTIMACYRELATION_LAYOUTS
from _dbss.itemeffectchange.parser import LAYOUTS as ITEMEFFECTCHANGE_LAYOUTS
from _dbss.itemenchant.layouts import LAYOUTS as ITEMENCHANT_LAYOUTS
from _dbss.itemenchantbackend.layout import LAYOUTS as ITEMENCHANTBACKEND_LAYOUTS
from _dbss.itemenchantbackendtest.parser import LAYOUTS as ITEMENCHANTBACKENDTEST_LAYOUTS
from _dbss.itemimprovement.parser import GEAR_LAYOUTS as ITEMIMPROVEMENT_LAYOUTS, SOURCE_LAYOUTS as ITEMIMPROVEMENTSOURCE_LAYOUTS
from _dbss.itemmesh.parser import LAYOUTS as ITEMMESH_LAYOUTS
from _dbss.itemscore.parser import LAYOUTS as ITEMSCORE_LAYOUTS
from _dbss.itemsubgroup.parser import LAYOUTS as ITEMSUBGROUP_LAYOUTS
from _dbss.itemtrade.parser import LAYOUTS as ITEMTRADE_LAYOUTS
from _dbss.itemtradegrouptonpc.parser import LAYOUTS as ITEMTRADEGROUPTONPC_LAYOUTS
from _dbss.journalquest.parser import LAYOUTS as JOURNALQUEST_LAYOUTS
from _dbss.maid.parser import LAYOUTS as MAID_LAYOUTS
from _dbss.maincategory.parser import LAYOUTS as MAINCATEGORY_LAYOUTS
from _dbss.mansiondata.parser import LAYOUTS as MANSIONDATA_LAYOUTS
from _dbss.mentalcard.parser import LAYOUTS as MENTALCARD_LAYOUTS
from _dbss.minigamefindtool.parser import LAYOUTS as MINIGAMEFINDTOOL_LAYOUTS
from _dbss.minigamereward.parser import LAYOUTS as MINIGAMEREWARD_LAYOUTS
from _dbss.monstergroup.parser import LAYOUTS as MONSTERGROUP_LAYOUTS
from _dbss.moonblessingss.parser import LAYOUTS as MOONBLESSINGSS_LAYOUTS
from _dbss.npcgift.parser import LAYOUTS as NPCGIFT_LAYOUTS
from _dbss.npcpersonality.parser import LAYOUTS as NPCPERSONALITY_LAYOUTS
from _dbss.pcgrowth.parser import LAYOUTS as PCGROWTH_LAYOUTS
from _dbss.personalmonster.parser import LAYOUTS as PERSONALMONSTER_LAYOUTS
from _dbss.personalmonsterposition.parser import LAYOUTS as PERSONALMONSTERPOSITION_LAYOUTS
from _dbss.pet.grade_parser import LAYOUTS as PETGRADE_LAYOUTS
from _dbss.pet.parser import PET_LAYOUTS
from _dbss.petaction.parser import LAYOUTS as PETACTION_LAYOUTS
from _dbss.petchangelook.parser import LAYOUTS as PETCHANGELOOK_LAYOUTS
from _dbss.petexp.parser import LAYOUTS as PETEXP_LAYOUTS
from _dbss.petfusionnew.parser import LAYOUTS as PETFUSIONNEW_LAYOUTS
from _dbss.petoldfusion.parser import LAYOUTS as PETOLDFUSION_LAYOUTS
from _dbss.petpcroom.parser import LAYOUTS as PETPCROOM_LAYOUTS
from _dbss.petskill.parser import LAYOUTS as PETSKILL_LAYOUTS
from _dbss.plantzone.parser import LAYOUTS as PLANTZONE_LAYOUTS
from _dbss.producttool.parser import LAYOUTS as PRODUCTTOOL_LAYOUTS
from _dbss.profiling.parser import LAYOUTS as PROFILING_LAYOUTS
from _dbss.quest.layouts import LAYOUTS as QUEST_LAYOUTS
from _dbss.racecourse.parser import LAYOUTS as RACECOURSE_LAYOUTS
from _dbss.restrictcontentsregion.parser import LAYOUTS as RESTRICTCONTENTSREGION_LAYOUTS
from _dbss.seasonpass.parser import LAYOUTS as SEASONPASS_LAYOUTS
from _dbss.servantbuff.parser import LAYOUTS as SERVANTBUFF_LAYOUTS
from _dbss.servantexperience.parser import LAYOUTS as SERVANTEXPERIENCE_LAYOUTS
from _dbss.servantinteraction.parser import LAYOUTS as SERVANTINTERACTION_LAYOUTS
from _dbss.servanttransformdata.parser import LAYOUTS as SERVANTTRANSFORMDATA_LAYOUTS
from _dbss.servantupgrade.parser import LAYOUTS as SERVANTUPGRADE_LAYOUTS
from _dbss.skill.parser import LAYOUTS as SKILL_LAYOUTS
from _dbss.skillawakeningability.parser import LAYOUTS as SKILLAWAKENINGABILITY_LAYOUTS
from _dbss.skillcommand.parser import LAYOUTS as SKILLCOMMAND_LAYOUTS
from _dbss.skillsimply.parser import LAYOUTS as SKILLSIMPLY_LAYOUTS
from _dbss.skilltype.parser import LAYOUTS as SKILLTYPE_LAYOUTS
from _dbss.socialaction.parser import LAYOUTS as SOCIALACTION_LAYOUTS
from _dbss.specialemployeeinfostaticstatus.parser import LAYOUTS as SPECIALEMPLOYEEINFOSTATICSTATUS_LAYOUTS
from _dbss.territorypointexp.parser import EXPLORE_POINT, SUPPORT_POINT
from _dbss.title.parser import LAYOUTS as TITLE_LAYOUTS
from _dbss.tooltiptable.parser import LAYOUTS as TOOLTIPTABLE_LAYOUTS
from _dbss.trainingvehicle.parser import LAYOUTS as TRAININGVEHICLE_LAYOUTS
from _dbss.vehicleskill.parser import LAYOUTS as VEHICLESKILL_LAYOUTS
from _dbss.vehicleskillowner.parser import LAYOUTS as VEHICLESKILLOWNER_LAYOUTS
from _dbss.weatheractor.parser import LAYOUTS as WEATHERACTOR_LAYOUTS
from _dbss.worldmapdeco.parser import LAYOUTS as WORLDMAPDECO_LAYOUTS
from _dbss.worldmaphousedeco.parser import LAYOUTS as WORLDMAPHOUSEDECO_LAYOUTS
from _dbss.yachtnpcdiceinfo.parser import LAYOUTS as YACHTNPCDICEINFO_LAYOUTS
from _paac.layouts import LAYOUTS as PAAC_LAYOUTS


_OLD = (ClientRange(1194, 1261),)
_LIVE = (ClientRange(1267),)
# Newest first, as handlers list them.
_LAYOUTS = (("Layout 2", _LIVE), ("Layout 1", _OLD))


@dataclass(frozen=True)
class _TriedLayout:
    number: int
    clients: tuple[ClientRange, ...]


_TRIED_LAYOUTS = (_TriedLayout(3, _LIVE), _TriedLayout(2, _OLD), _TriedLayout(1, ()))
_HANDLER_LAYOUTS = {
    "acceptquest.bss": QUESTNPC_LAYOUTS,
    "actionverification.bss": ACTIONVERIFICATION_LAYOUTS,
    "alchemystatdata.bss": ALCHEMY_MASTERY.layouts,
    "audioinfo.bss": AUDIOINFO_LAYOUTS,
    "autoquest.bss": AUTOQUEST_LAYOUTS,
    "barter_normal.bss": BARTER_NORMAL_LAYOUTS,
    "barter_npclist.bss": BARTER_NPCLIST_LAYOUTS,
    "barter_special.bss": BARTER_SPECIAL_LAYOUTS,
    "bartersubgroup.bss": BARTERSUBGROUP_LAYOUTS,
    "battletier.dbss": BATTLETIER_LAYOUTS,
    "baseobject.bss": BASEOBJECT_LAYOUTS,
    "bdoservanttitless.bss": BDOSERVANTTITLESS_LAYOUTS,
    "boss_spawn.bss": BOSS_SPAWN_LAYOUTS,
    "boss_spawnlevel.bss": BOSS_SPAWNLEVEL_LAYOUTS,
    "bossinfostaicstatusmanager.bss": BOSSINFOSTAICSTATUSMANAGER_LAYOUTS,
    "bossmonsterhpsyncstaticstatus.bss": BOSSMONSTERHPSYNCSTATICSTATUS_LAYOUTS,
    "buffitemautousestaticstatus.bss": BUFFITEMAUTOUSESTATICSTATUS_LAYOUTS,
    "buffsimply.bss": BUFFSIMPLY_LAYOUTS,
    "buildingsource.bss": BUILDINGSOURCE_LAYOUTS,
    "carriagechar.bss": CARRIAGECHAR_LAYOUTS,
    "cashproduct.dbss": CASHPRODUCT_LAYOUTS,
    "cashproductcachedata.bss": CASHPRODUCTCACHEDATA_LAYOUTS,
    "charactersimply.bss": CHARACTERSIMPLY_LAYOUTS,
    "charactertrigger.bss": CHARACTERTRIGGER_LAYOUTS,
    "charactervoice.bss": CHARACTERVOICE_LAYOUTS,
    "cutscenecharacterdata.bss": CUTSCENECHARACTERDATA_LAYOUTS,
    "deliverer.bss": DELIVERER_LAYOUTS,
    "dropuihuntinggroundinfo.bss": DROPUIHUNTINGGROUNDINFO_LAYOUTS,
    "edaniaetcoptionstaticstatus.bss": EDANIAETCOPTIONSTATICSTATUS_LAYOUTS,
    "effectfilename.bss": EFFECTFILENAME_LAYOUTS,
    "elementalmonsterreward.bss": ELEMENTALMONSTERREWARD_LAYOUTS,
    "elementalmonsterstat.bss": ELEMENTALMONSTERSTAT_LAYOUTS,
    "employeeexp.bss": EMPLOYEEEXP_LAYOUTS,
    "employeejobslotstaticstatus.bss": EMPLOYEEJOBSLOTSTATICSTATUS_LAYOUTS,
    "employeestaticstatus.bss": EMPLOYEESTATICSTATUS_LAYOUTS,
    "encyclopedia.bss": ENCYCLOPEDIA_LAYOUTS,
    "eventguidess.bss": EVENTGUIDESS_LAYOUTS,
    "eventmanagement.bss": EVENTMANAGEMENT_LAYOUTS,
    "exchangecoin.bss": EXCHANGECOIN_LAYOUTS,
    "experience.bss": EXPERIENCE_LAYOUTS,
    "experiencedata.bss": EXPERIENCEDATA_LAYOUTS,
    "exploration.bss": EXPLORATION_LAYOUTS,
    "fairyfeedenchantfailcount.bss": FAIRYFEEDENCHANTFAILCOUNT_LAYOUTS,
    "fairyupgraderate.bss": FAIRYUPGRADERATE_LAYOUTS,
    "fieldinfo.bss": FIELDINFO_LAYOUTS,
    "gameoption.bss": GAMEOPTION_LAYOUTS,
    "groupcameradata.bss": GROUPCAMERADATA_LAYOUTS,
    "guildhonorsystem.bss": GUILDHONORSYSTEM_LAYOUTS,
    "hardcorecharacterstatstaticstatus.bss": HARDCORECHARACTERSTATSTATICSTATUS_LAYOUTS,
    "hardcorerandomspawncharacterstaticstatusmanager.bss": HARDCORERANDOMSPAWNCHARACTERSTATICSTATUSMANAGER_LAYOUTS,
    "houseinfo.bss": HOUSEINFO_LAYOUTS,
    "instancedungeonskillinfo.bss": INSTANCEDUNGEONSKILLINFO_LAYOUTS,
    "instancefieldcommon.bss": INSTANCEFIELDCOMMON_LAYOUTS,
    "instancefieldmapinfo.bss": INSTANCEFIELDMAPINFO_LAYOUTS,
    "instancefieldrank.bss": INSTANCEFIELDRANK_LAYOUTS,
    "instancespawninfo.bss": INSTANCESPAWNINFO_LAYOUTS,
    "intimacyinfo.bss": INTIMACYINFO_LAYOUTS,
    "itembuildkit.bss": ITEMBUILDKIT_LAYOUTS,
    "itemchange.bss": ITEMCHANGE_LAYOUTS,
    "itemeffectgroupstaticstatus.bss": ITEMEFFECTGROUPSTATICSTATUS_LAYOUTS,
    "itemexchangesource.bss": ITEMEXCHANGESOURCE_LAYOUTS,
    "itemmaingroup.bss": ITEMMAINGROUP_LAYOUTS,
    "buildingupgrade.dbss": BUILDINGUPGRADE_LAYOUTS,
    "cashchoose.dbss": CASHCHOOSE_LAYOUTS,
    "cashitemmarketsetting.dbss": CASHITEMMARKETSETTING_LAYOUTS,
    "characteraudioradius.dbss": CHARACTERAUDIORADIUS_LAYOUTS,
    "characterobject.dbss": CHARACTEROBJECT_LAYOUTS,
    "collectresourcename.dbss": COLLECTRESOURCENAME_LAYOUTS,
    "commandtooltip.dbss": COMMANDTOOLTIP_LAYOUTS,
    "cutscene.dbss": CUTSCENE_LAYOUTS,
    "employeeclientspawn.dbss": EMPLOYEECLIENTSPAWN_LAYOUTS,
    "employeespawninfo.dbss": EMPLOYEESPAWNINFO_LAYOUTS,
    "floatfishingpoint.dbss": FLOATFISHINGPOINT_LAYOUTS,
    "guildboss.dbss": GUILDBOSS_LAYOUTS,
    "guildhouseinfo.dbss": GUILDHOUSEINFO_LAYOUTS,
    "innstaticstatus.dbss": INNSTATICSTATUS_LAYOUTS,
    "interiorrelationpoint.dbss": INTERIORRELATIONPOINT_LAYOUTS,
    "itemscore.dbss": ITEMSCORE_LAYOUTS,
    "itemmeshstaticstatus.bss": ITEMMESHSTATICSTATUS_LAYOUTS,
    "journalinfostaticstatus.bss": JOURNALINFOSTATICSTATUS_LAYOUTS,
    "knowledgelearningcharacterkey.bss": KNOWLEDGELEARNINGCHARACTERKEY_LAYOUTS,
    "landscapepaintingdropstaticstatus.bss": LANDSCAPEPAINTINGDROPSTATICSTATUS_LAYOUTS,
    "letter.bss": LETTER_LAYOUTS,
    "limiteditemsubgroup.bss": LIMITEDITEMSUBGROUP_LAYOUTS,
    "majorsiegerewardstaticstatus.bss": MAJORSIEGEREWARDSTATICSTATUS_LAYOUTS,
    "mansionlandinfo.bss": MANSIONLANDINFO_LAYOUTS,
    "mansionpartinfo.bss": MANSIONPARTINFO_LAYOUTS,
    "manufacture.bss": MANUFACTURE_LAYOUTS,
    "masterlessservantstaticstatus.bss": MASTERLESSSERVANTSTATICSTATUS_LAYOUTS,
    "midiinstrument.bss": MIDIINSTRUMENT_LAYOUTS,
    "minigamefind.bss": MINIGAMEFIND_LAYOUTS,
    "monsterbuffzonegroup.bss": MONSTERBUFFZONEGROUP_LAYOUTS,
    "nakmessagerenewelss.bss": NAKMESSAGERENEWELSS_LAYOUTS,
    "npcsimply.bss": NPCSIMPLY_LAYOUTS,
    "oceansiegereward.bss": OCEANSIEGEREWARD_LAYOUTS,
    "palacemanagementstaticstatus.bss": PALACEMANAGEMENTSTATICSTATUS_LAYOUTS,
    "pcgrowthdefaultcharacterkey.bss": PCGROWTHDEFAULTCHARACTERKEY_LAYOUTS,
    "pcroommaid.bss": PCROOMMAID_LAYOUTS,
    "petupgraderesult.bss": PETUPGRADERESULT_LAYOUTS,
    "plantexchangegroup.bss": PLANTEXCHANGEGROUP_LAYOUTS,
    "plantworker.bss": PLANTWORKER_LAYOUTS,
    "plantworkerpassiveskill.bss": PLANTWORKERPASSIVESKILL_LAYOUTS,
    "plantworkerselect.bss": PLANTWORKERSELECT_LAYOUTS,
    "playercharacterstatic.bss": PLAYERCHARACTERSTATIC_LAYOUTS,
    "possiblefusionpet.bss": POSSIBLEFUSIONPET_LAYOUTS,
    "privateskill.bss": PRIVATESKILL_LAYOUTS,
    "regiongroupinfo.bss": REGIONGROUPINFO_LAYOUTS,
    "regioninfo.bss": REGIONINFO_LAYOUTS,
    "regionmapinfo.bss": REGIONMAPINFO_LAYOUTS,
    "rewardmarket.bss": REWARDMARKET_LAYOUTS,
    "rosewarrevivepositionstaticstatus.bss": ROSEWARREVIVEPOSITIONSTATICSTATUS_LAYOUTS,
    "rosewarrewardstaticstatus.bss": ROSEWARREWARDSTATICSTATUS_LAYOUTS,
    "sequencedatatable.bss": SEQUENCEDATATABLE_LAYOUTS,
    "sequencetriggerdata.bss": SEQUENCETRIGGERDATA_LAYOUTS,
    "servant.bss": SERVANT_LAYOUTS,
    "servantexperiencemaxlevel.bss": SERVANTEXPERIENCEMAXLEVEL_LAYOUTS,
    "servantmating.bss": SERVANTMATING_LAYOUTS,
    "sessionleveloption.bss": SESSIONLEVELOPTION_LAYOUTS,
    "siegeupgradedata.bss": SIEGEUPGRADEDATA_LAYOUTS,
    "skillawakeningability2.bss": SKILLAWAKENINGABILITY2_LAYOUTS,
    "skillclasstypelist.bss": SKILLCLASSTYPELIST_LAYOUTS,
    "specialenchantitem.bss": SPECIALENCHANTITEM_LAYOUTS,
    "specialpass.bss": SPECIALPASS_LAYOUTS,
    "territoryinfo.bss": TERRITORYINFO_LAYOUTS,
    "tutorial.bss": TUTORIAL_LAYOUTS,
    "tutorial_startevent.bss": TUTORIAL_STARTEVENT_LAYOUTS,
    "ui_skillgroup_combat.bss": UI_SKILLGROUP_LAYOUTS,
    "uiguildskilltreelayout.bss": UISKILLTREELAYOUT_LAYOUTS,
    "videotriggerdata.bss": VIDEOTRIGGERDATA_LAYOUTS,
    "workertradeevent.bss": WORKERTRADE_LAYOUTS,
    "workertradeeventnode.bss": WORKERTRADEEVENTNODE_LAYOUTS,
    "workertradeitem.bss": WORKERTRADE_LAYOUTS,
    "workertrademainnode.bss": WORKERTRADE_LAYOUTS,
    "worldmaphousedecostaticstatusmanager.bss": WORLDMAPHOUSEDECOSTATICSTATUSMANAGER_LAYOUTS,
    "yachtautobubbletextinfo.bss": YACHTAUTOBUBBLETEXTINFO_LAYOUTS,
    "yachtgameboardinfo.bss": YACHTGAMEBOARDINFO_LAYOUTS,
    "yachtnpcdiceinfo.bss": YACHTNPCDICEINFO_BSS_LAYOUTS,
    "{x}_{y}.bss": SPAWNPLACEMENTFIELDGRID_LAYOUTS,
    "actionexp.dbss": ACTIONEXP_LAYOUTS,
    "alchemystonechange.dbss": ALCHEMYSTONECHANGE_LAYOUTS,
    "attendance.dbss": ATTENDANCE_LAYOUTS,
    "auction.dbss": AUCTION_LAYOUTS,
    "base_dialog.dbss": BASE_DIALOG_LAYOUTS,
    "buff.dbss": BUFF_LAYOUTS,
    "challenge.dbss": CHALLENGE_LAYOUTS,
    "characterfunction.dbss": CHARACTERFUNCTION_LAYOUTS,
    "characterspawntype.dbss": CHARACTERSPAWNTYPE_LAYOUTS,
    "characterstatic.dbss": CHARACTERSTATIC_LAYOUTS,
    "collect.dbss": COLLECT_LAYOUTS,
    "cultivationweather.dbss": CULTIVATIONWEATHER_LAYOUTS,
    "detail_dialog.dbss": DETAIL_DIALOG_LAYOUTS,
    "displayexchangeitemnpc.dbss": DISPLAYEXCHANGEITEMNPC_LAYOUTS,
    "dyeingpalette.dbss": DYEINGPALETTE_LAYOUTS,
    "employeecharactership.dbss": EMPLOYEECHARACTERSHIP_LAYOUTS,
    "enchantstaticstatus.dbss": ENCHANTSTATICSTATUS_LAYOUTS,
    "fairyequipskillaquire.dbss": EQUIPSKILL_ROLL_LAYOUTS,
    "fairyfeedingitem.dbss": FAIRYFEEDINGITEM_LAYOUTS,
    "familyskill.dbss": FAMILYSKILL_LAYOUTS,
    "explorepointexperience.dbss": EXPLORE_POINT.layouts,
    "fieldboss.dbss": FIELDBOSS_LAYOUTS,
    "findpartymaincategory.dbss": FINDPARTYCATEGORY_LAYOUTS,
    "floatfishing.dbss": FLOATFISHING_LAYOUTS,
    "form.dbss": FORM_LAYOUTS,
    "growthpasscategory.dbss": GROWTHPASSCATEGORY_LAYOUTS,
    "growthpasstotalreward.dbss": GROWTHPASSTOTALREWARD_LAYOUTS,
    "guildmanufacture.dbss": GUILDMANUFACTURE_LAYOUTS,
    "guildquest.dbss": GUILDQUEST_LAYOUTS,
    "houseinforeceipe.dbss": HOUSEINFORECEIPE_LAYOUTS,
    "houseworking.dbss": HOUSEWORKING_LAYOUTS,
    "instancedungeonpc.dbss": INSTANCEDUNGEONPC_LAYOUTS,
    "instancefieldreward.dbss": INSTANCEFIELDREWARD_LAYOUTS,
    "instancefieldscript.dbss": INSTANCEFIELDSCRIPT_LAYOUTS,
    "intimacyrelation.dbss": INTIMACYRELATION_LAYOUTS,
    "itemenchant.dbss": ITEMENCHANT_LAYOUTS,
    "itemenchantbackend.dbss": ITEMENCHANTBACKEND_LAYOUTS,
    "itemenchantbackendtest.dbss": ITEMENCHANTBACKENDTEST_LAYOUTS,
    "itemimprovement.dbss": ITEMIMPROVEMENT_LAYOUTS,
    "itemimprovementsource.dbss": ITEMIMPROVEMENTSOURCE_LAYOUTS,
    "itemmesh.dbss": ITEMMESH_LAYOUTS,
    "itemsubgroup.dbss": ITEMSUBGROUP_LAYOUTS,
    "itemtrade.dbss": ITEMTRADE_LAYOUTS,
    "itemtradegrouptonpc.dbss": ITEMTRADEGROUPTONPC_LAYOUTS,
    "journalquest.dbss": JOURNALQUEST_LAYOUTS,
    "maid.dbss": MAID_LAYOUTS,
    "maincategory.dbss": MAINCATEGORY_LAYOUTS,
    "mansiondata.dbss": MANSIONDATA_LAYOUTS,
    "mentalcard.dbss": MENTALCARD_LAYOUTS,
    "minigamefindtool.dbss": MINIGAMEFINDTOOL_LAYOUTS,
    "minigamereward.dbss": MINIGAMEREWARD_LAYOUTS,
    "monstergroup.dbss": MONSTERGROUP_LAYOUTS,
    "moonblessingss.dbss": MOONBLESSINGSS_LAYOUTS,
    "npcgift.dbss": NPCGIFT_LAYOUTS,
    "npcpersonality.dbss": NPCPERSONALITY_LAYOUTS,
    "pcgrowth.dbss": PCGROWTH_LAYOUTS,
    "personalmonster.dbss": PERSONALMONSTER_LAYOUTS,
    "personalmonsterposition.dbss": PERSONALMONSTERPOSITION_LAYOUTS,
    "pet.dbss": PET_LAYOUTS,
    "petaction.dbss": PETACTION_LAYOUTS,
    "petchangelook.dbss": PETCHANGELOOK_LAYOUTS,
    "petequipskillaquire.dbss": EQUIPSKILL_ROLL_LAYOUTS,
    "petexp.dbss": PETEXP_LAYOUTS,
    "petfusionnew.dbss": PETFUSIONNEW_LAYOUTS,
    "petgrade.dbss": PETGRADE_LAYOUTS,
    "petoldfusion.dbss": PETOLDFUSION_LAYOUTS,
    "petpcroom.dbss": PETPCROOM_LAYOUTS,
    "petskill.dbss": PETSKILL_LAYOUTS,
    "plantzone.dbss": PLANTZONE_LAYOUTS,
    "producttool.dbss": PRODUCTTOOL_LAYOUTS,
    "profiling.dbss": PROFILING_LAYOUTS,
    "quest.dbss": QUEST_LAYOUTS,
    "racecourse.dbss": RACECOURSE_LAYOUTS,
    "seasonpass.dbss": SEASONPASS_LAYOUTS,
    "servantbuff.dbss": SERVANTBUFF_LAYOUTS,
    "servantexperience.dbss": SERVANTEXPERIENCE_LAYOUTS,
    "servantinteraction.dbss": SERVANTINTERACTION_LAYOUTS,
    "servanttransformdata.dbss": SERVANTTRANSFORMDATA_LAYOUTS,
    "servantupgrade.dbss": SERVANTUPGRADE_LAYOUTS,
    "instancedungeonskillstatic.dbss": INSTANCEDUNGEONSKILLSTATIC_LAYOUTS,
    "itemeffectchange.dbss": ITEMEFFECTCHANGE_LAYOUTS,
    "restrictcontentsregion.dbss": RESTRICTCONTENTSREGION_LAYOUTS,
    "skill.dbss": SKILL_LAYOUTS,
    "skillawakeningability.dbss": SKILLAWAKENINGABILITY_LAYOUTS,
    "skillsimply.dbss": SKILLSIMPLY_LAYOUTS,
    "skilltype.dbss": SKILLTYPE_LAYOUTS,
    "socialaction.dbss": SOCIALACTION_LAYOUTS,
    "specialemployeeinfostaticstatus.dbss": SPECIALEMPLOYEEINFOSTATICSTATUS_LAYOUTS,
    "supportpointexperience.dbss": SUPPORT_POINT.layouts,
    "title.dbss": TITLE_LAYOUTS,
    "tooltiptable.dbss": TOOLTIPTABLE_LAYOUTS,
    "trainingvehicle.dbss": TRAININGVEHICLE_LAYOUTS,
    "skillcommand.dbss": SKILLCOMMAND_LAYOUTS,
    "vehicleskill.dbss": VEHICLESKILL_LAYOUTS,
    "vehicleskillowner.dbss": VEHICLESKILLOWNER_LAYOUTS,
    "weatheractor.dbss": WEATHERACTOR_LAYOUTS,
    "worldmapdeco.dbss": WORLDMAPDECO_LAYOUTS,
    "worldmaphousedeco.dbss": WORLDMAPHOUSEDECO_LAYOUTS,
    "yachtnpcdiceinfo.dbss": YACHTNPCDICEINFO_LAYOUTS,
    "*.paac": PAAC_LAYOUTS,
    "shadowarenaskin.bss": SHADOWARENASKIN_LAYOUTS,
    "solareoptionstaticstatusmanager.bss": SOLAREOPTIONSTATICSTATUSMANAGER_LAYOUTS,
    "stringtable.bss": STRINGTABLE_LAYOUTS,
    "weburl.bss": WEBURL_LAYOUTS,
    "zodiacsign.dbss": ZODIACSIGN_LAYOUTS,
}


def _names(layouts: Sequence[tuple[str, tuple[ClientRange, ...]]]) -> list[str]:
    return [name for name, _clients in client_order(layouts, lambda layout: layout[1])]


def _ranges(clients: tuple[ClientRange, ...]) -> tuple[tuple[int, int | None], ...]:
    return tuple((span.first, span.last) for span in clients)


def test_a_range_covers_its_ends_and_an_open_range_every_later_client() -> None:
    assert ClientRange(1194, 1261).covers(1194) and ClientRange(1194, 1261).covers(1261)
    assert not ClientRange(1194, 1261).covers(1262)
    assert ClientRange(1267).covers(9999) and not ClientRange(1267).covers(1266)


def test_without_a_client_the_newest_layout_goes_first() -> None:
    assert _names(_LAYOUTS) == ["Layout 2", "Layout 1"]


def test_the_layout_covering_the_client_goes_first() -> None:
    set_handler_client(1200)
    assert _names(_LAYOUTS) == ["Layout 1", "Layout 2"]

    set_handler_client(1100)  # covered by no layout
    assert _names(_LAYOUTS) == ["Layout 2", "Layout 1"]


def test_ordering_records_the_ranges_not_the_raw_client() -> None:
    with recording() as deps:
        _names(_LAYOUTS)

    assert deps == {client_ranges_dep([_ranges(_LIVE), _ranges(_OLD)])}
    assert CLIENT not in deps


def test_the_ranges_digest_changes_only_when_the_client_leaves_its_range() -> None:
    name = client_ranges_dep([_ranges(_LIVE), _ranges(_OLD)])

    assert client_ranges_digest(name, 3483) == client_ranges_digest(name, 3484)
    assert client_ranges_digest(name, 1200) != client_ranges_digest(name, 3483)
    assert client_ranges_digest(name, 1100) == client_ranges_digest(name, None)


@pytest.mark.parametrize("file_name", sorted(_HANDLER_LAYOUTS))
def test_no_client_falls_in_two_layouts_of_one_handler(file_name: str) -> None:
    spans = sorted(
        (span.first, span.last if span.last is not None else 10**9, layout.number)
        for layout in _HANDLER_LAYOUTS[file_name]
        for span in layout.clients
    )
    for (first, last, number), (next_first, _next_last, next_number) in zip(spans, spans[1:]):
        assert last < next_first, f"{file_name}: Layout {number} and Layout {next_number} share clients"


def test_a_handler_tries_the_layout_of_its_client_first() -> None:
    set_handler_client(1784)  # guildquest Layout 1 covers 1598 to 2545

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 1: .*; Layout 2: "):
        parse_guildquest_records(b"\x01\x00")


def _parse_fitting(fitting: set[int], tried: list[int]) -> Callable[[_TriedLayout], str]:
    def parse(layout: _TriedLayout) -> str:
        tried.append(layout.number)
        if layout.number not in fitting:
            raise ValueError(f"rows end before 0x{layout.number:X}")
        return f"read as Layout {layout.number}"

    return parse


def test_parse_with_layouts_keeps_the_first_layout_that_fits() -> None:
    tried: list[int] = []

    assert parse_with_layouts(_TRIED_LAYOUTS, "table.bss", _parse_fitting({2, 1}, tried)) == "read as Layout 2"
    assert tried == [3, 2]


def test_parse_with_layouts_tries_the_layout_of_the_client_first() -> None:
    set_handler_client(1200)  # Layout 2 covers 1194 to 1261
    tried: list[int] = []

    assert parse_with_layouts(_TRIED_LAYOUTS, "table.bss", _parse_fitting({3, 2, 1}, tried)) == "read as Layout 2"
    assert tried == [2]


def test_parse_with_layouts_names_every_layout_break_in_try_order() -> None:
    set_handler_client(1200)

    with pytest.raises(ValueError) as raised:
        parse_with_layouts(_TRIED_LAYOUTS, "table.bss", _parse_fitting(set(), []))

    assert str(raised.value) == (
        "table.bss fits no known layout (Layout 2: rows end before 0x2; "
        "Layout 3: rows end before 0x3; Layout 1: rows end before 0x1)"
    )
