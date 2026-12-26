"""`CppEnums.ContentsEventType` names: what using an item does (`contents_event_type`).

Member names in value order from `0`, from
`luacscript/x64/include/global_define_cpp_enum.luac` on client 3474, without
the `ContentsType_` prefix (`68` to `70` spell it `ContenteType_`). The enum
ends at `86`; items also store values up to `170`, which show as the bare
number. See itemenchant_dbss.md.
"""

from __future__ import annotations

from collections.abc import Iterable

# contents_event_type on items whose use does nothing.
NO_CONTENTS_EVENT = 171
# The same on client 1096, the oldest one with the file. The value counts the
# types of its client, so it has only grown since.
_FIRST_NO_CONTENTS_EVENT = 77
# Boxes that give each character its own item: param1 is a customizeditem.dbss
# key. See Contents Event in itemenchant_dbss.md.
CONTENTS_EVENT_CUSTOMIZED_ITEM_BOX = 31
# Soul collectors (Marni's Stones): param1 is a characterstatic.dbss
# character_group, param2 the kill count. See Soul Collectors in itemenchant_dbss.md.
CONTENTS_EVENT_SOUL_COLLECT = 59
# Black Spirit's Adventure dice: param1 is a marblegamediceitemgroup.dbss group
# key. See Contents Event in itemenchant_dbss.md.
CONTENTS_EVENT_MARBLE_DICE = 98

CONTENTS_EVENT_TYPE_NAMES: tuple[str, ...] = (
    "Housing",
    "SkillInitialize",
    "NpcWorker",
    "Mail",
    "GuildMark",
    "Campfire",
    "ItemBox",
    "ChangeServantName",
    "ChangeServantSkill",
    "CollectByTool",
    "CarveSeal",
    "ResetSeal",
    "PetRegister",
    "PetFeed",
    "ClearVested",
    "Respawn",
    "OrderToServant",
    "NpcWorkerRecovery",
    "ChangeNickName",
    "ClearServantDeadCount",
    "ClearServantMatingCount",
    "ImprintServant",
    "Roulette",
    "RemoveKnowledge",
    "HelpReward",
    "SummonCharacter",
    "ReleaseImprintServant",
    "HelpEndurance",
    "TransferLifeExperience",
    "ChangeFormServant",
    "ItemChange",
    "CustomizedItemBox",
    "AlchemyStone",
    "ServantSkillExpTraining",
    "ConvertEnchantFailCountToItem",
    "ConvertEnchantFailItemToCount",
    "ForgetServantSkill",
    "Rubbing",
    "ItemExchangeToClass",
    "AddGuildQuestReward",
    "SellWarehouseItemToSystem",
    "PetChangeLook",
    "LanternAttribute",
    "Seal",
    "SkillAwakeningPeriod",
    "Banquet",
    "ChannelBattleExpItem",
    "Warp",
    "ExchangeBattleAndSkillExp",
    "SealItemBox",
    "SealItemBoxKey",
    "InventoryBag",
    "PetPromotion",
    "ClearGuildSkill",
    "Coupon",
    "ServantRespawn",
    "ServantRepairKit",
    "CampingTent",
    "ClearWorkerUpgradePoint",
    "SoulCollect",
    "CampingTentShop",
    "VillaKey",
    "QuestBook___Release",
    "FairyRebirth",
    "FairyRegister",
    "WeakenEnchant",
    "MaidRegister",
    "ServantTransform",
    "SetBeginningLevelServant",
    "Release",
    "Release2",
    "DetectUser",
    "ExchangeCharacterName",
    "Grenade",
    "Emoticon",
    "BattleRoyalePrivateGameTicket",
    "NationSiegeRevivePoint",
    "Reserve3",
    "SavageDefenceDirectJoinItem",
    "SavageDefenceReGameTicket",
    "EmployeeSlot",
    "ChangeBarterInfo",
    "Employee",
    "FairyChangeLook",
    "AddBarterCount",
    "ChangeFairySkill",
    "MusicIncreaseExp",
)


def contents_event_text(contents_event_type: int) -> str:
    """`59 SoulCollect`, or the bare value past the end of the enum."""
    if 0 <= contents_event_type < len(CONTENTS_EVENT_TYPE_NAMES):
        return f"{contents_event_type} {CONTENTS_EVENT_TYPE_NAMES[contents_event_type]}"
    return str(contents_event_type)


def no_contents_event_of(event_types: Iterable[int]) -> int | None:
    """The "none" value of a client, from the types its items store: the highest one.

    None when no item stores a value as high as the first "none" value.
    """
    highest = max(event_types, default=0)
    return highest if highest >= _FIRST_NO_CONTENTS_EVENT else None
