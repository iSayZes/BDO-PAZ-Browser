"""`eConnectUiType` names: the window an item opens when used (`connect_ui`).

Member names in value order from `0`, from `connectui.luac` on client 3561, without
the `eConnectUi_` prefix. `UnKownMail` and `Termian` are the client's spelling.
Client 1784 has the same names up to `28`. See Connect UI in
itemenchantbackend_dbss.md.
"""

from __future__ import annotations

# `eConnectUi_Undefined`: the item opens no window.
NO_CONNECT_UI = -1

CONNECT_UI_NAMES: tuple[str, ...] = (
    "BlackStone",
    "Socket",
    "Beer",
    "Improve",
    "DyePalette",
    "AchievementBook1",
    "AchievementBook2",
    "AchievementBook3",
    "AchievementBook4",
    "AchievementBook5",
    "AchievementBook6",
    "AchievementBook7",
    "AchievementBook8",
    "AchievementBook9",
    "AchievementBook10",
    "TravelBook1",
    "HorseBook1",
    "HorseBook2",
    "Blacksmith",
    "LetterScroll",
    "CrapeScroll",
    "FairyItem",
    "Invitation",
    "Graduation",
    "Season2Graduation",
    "Invitation2",
    "Season3Graduation",
    "Letter",
    "Caphras",
    "LightStone",
    "DrawEvent",
    "UnKownMail",
    "TermianMap1",
    "TermianMap2",
    "TermianMap3",
    "Bromide",
    "AdventurerNote",
    "RepairDekia",
    "ItemSkillOption",
    "AlchemyCharge",
    "AlchemyEvolve",
    "ItemEffectDye",
    "TermianTreasureMap",
)
