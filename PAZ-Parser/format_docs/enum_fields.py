"""The fields that get a list of named values in the Edit tab, and the doc table each list comes from.

A field is listed by hand: many docs also have a table of example values, row
counts or slots under a field, which are no names. An enum the client numbered
differently over time needs a range of layouts per table, or stays out
(`map_type` of `regionmapinfo.bss`, `collect_tool_types` of `collect.dbss`).
"""
from __future__ import annotations

import os
import re
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

from .markdown import numbered_lines, sections, tables

_VALUE = re.compile(r"^`?(\d+)`?$")
_LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
_NO_NAMES = frozenset({"", "-", "none"})
_HEADING_LEVELS = (2, 3, 4)


@dataclass(frozen=True)
class EnumField:
    file: str
    field: str
    # The doc, its heading, and the table column that holds the names. The values are in the first column.
    doc: str
    heading: str
    column: str
    first_layout: int = 1
    last_layout: int | None = None


ENUM_FIELDS: tuple[EnumField, ...] = (
    EnumField("alchemycharge.dbss", "stone_type", "alchemycharge_dbss", "Stone Types", "Stone"),
    EnumField("alchemyupgrade.dbss", "stone_type", "alchemyupgrade_dbss", "Stone Types", "Stone"),
    EnumField("attendance.dbss", "user_connection_type", "attendance_dbss", "User Connection Types", "Players"),
    EnumField("auction.dbss", "auction_type", "auction_dbss", "Auction Types", "Name (client 3474)"),
    EnumField("baseobject.bss", "installation_type", "baseobject_bss", "Installation Types", "Enum name"),
    EnumField("baseobject.bss", "object_kind", "characterobject_dbss", "Object Kinds", "Name"),
    EnumField("bossinfostaicstatusmanager.bss", "boss_info_type", "bossinfostaicstatusmanager_bss", "Boss Info Types", "Tab"),
    EnumField("challenge.dbss", "challenge_type", "challenge_dbss", "Challenge Types", "Name"),
    EnumField("challenge.dbss", "complete_condition_type", "challenge_dbss", "Completion Types", "Name"),
    EnumField("challenge.dbss", "reset_type", "challenge_dbss", "Reset Types", "Name"),
    EnumField("characterfunction.dbss", "shop_type", "characterfunction_dbss", "Shop Types", "Name"),
    EnumField("characterobject.dbss", "installation_type", "baseobject_bss", "Installation Types", "Enum name"),
    EnumField("characterobject.dbss", "object_kind", "characterobject_dbss", "Object Kinds", "Name"),
    EnumField("characterstatic.dbss", "npc_kind", "characterstatic_dbss", "`npc_kind` Values", "`gc::CharacterKind`"),
    EnumField("collect.dbss", "product_data_type", "collect_dbss", "Product Data Types", "Name"),
    EnumField("deliverer.bss", "deliverer_type", "deliverer_bss", "Deliverer Type", "Name"),
    EnumField("dropuihuntinggroundinfo.bss", "tribe_type", "dropuihuntinggroundinfo_bss", "`tribe_type` Values", "Label"),
    EnumField("elementalstat.bss", "element_type", "elementalstat_bss", "Element Types", "Name (LOC, client 3474)"),
    EnumField("employeeloyalismitem.dbss", "loyalism_type", "employeeloyalismitem_dbss", "Loyalism Type", "Lua name"),
    EnumField("encyclopedia.bss", "category", "encyclopedia_bss", "Categories", "Tab"),
    EnumField("fairypotion.dbss", "potion_type", "fairypotion_dbss", "Potion Types", "Resource"),
    EnumField("fieldinfo.bss", "field_type", "fieldinfo_bss", "Field Types", "2016 name"),
    EnumField("funtitureiteminfo.bss", "installation_type", "baseobject_bss", "Installation Types", "Enum name"),
    EnumField("growthpasslinkdata.bss", "service_resource_type", "growthpasslinkdata_bss", "Service Resource Types", "Lua name"),
    EnumField("guildmanufacture.dbss", "category", "guildmanufacture_dbss", "Categories", "Title (client 3474)"),
    EnumField("guildquest.dbss", "guild_quest_type", "guildquest_dbss", "Mission Types", "Tab name"),
    EnumField("houseinforeceipe.dbss", "house_use_type", "houseinforeceipe_dbss", "House Use Type", "eHouseUseType"),
    EnumField("houseinfoviewposition.dbss", "house_group_type", "houseinforeceipe_dbss", "House Use Type", "eHouseUseType"),
    EnumField("houseinfoviewposition.dbss", "house_group_type", "houseinfoviewposition_dbss", "House Use Types", "`eHouseUseType`"),
    EnumField("intimacyinfo.bss", "type_index", "intimacyinfo_bss", "Type Index", "Name"),
    EnumField("itemenchant.dbss", "enchant_difficulty", "itemenchantbackend_dbss", "Enchant Difficulty", "Name"),
    EnumField("itemenchant.dbss", "season_item_type", "itemenchant_dbss", "After the Icon", "Lua value"),
    EnumField("itemenchantbackend.dbss", "enchant_difficulty", "itemenchantbackend_dbss", "Enchant Difficulty", "Name"),
    EnumField("itemexchangesource.bss", "exchange_type", "itemexchangesource_bss", "Exchange Types", "2016 name"),
    EnumField("itemexchangesource.bss", "product_category", "itemexchangesource_bss", "Product Categories", "Lua name"),
    EnumField("itemexchangesource.bss", "work_ani_type", "itemexchangesource_bss", "Work Animations", "2016 name"),
    EnumField("itemtradegrouptonpc.dbss", "commerce_type", "itemtradegrouptonpc_dbss", "Commerce Types", "English"),
    EnumField("lifeexp.dbss", "life_skill", "lifeexp_dbss", "Life Skills", "English"),
    EnumField("limiteditemsubgroup.bss", "reset_type", "limiteditemsubgroup_bss", "Reset Types", "Sheet `ResetType`"),
    EnumField("maincategory.dbss", "category_type", "maincategory_dbss", "Category Type", "Member"),
    EnumField("manufacture.bss", "action_index", "manufacture_bss", "Actions", "Action name"),
    EnumField("personalmonster.dbss", "difficulty", "personalmonster_dbss", "Difficulty", "LOC English"),
    EnumField("petskill.dbss", "skill_type", "petskill_dbss", "Skill Types", "English text"),
    EnumField("purchaselimitgroup.dbss", "purchase_type", "purchaselimitgroup_dbss", "Limit Types", "Name"),
    EnumField(
        "quest.dbss", "quest_category", "totalquestcountregion_bss", "Quest Types Before Client 2498", "Name", last_layout=8,
    ),
    EnumField("quest.dbss", "quest_category", "quest_dbss", "Quest Category", "Quest type", first_layout=9),
    EnumField("quest.dbss", "reward_type", "quest_dbss", "Reward Types", "Script call"),
    EnumField("skilltype.dbss", "kind", "skilltype_dbss", "`kind`", "Meaning"),
    EnumField("specialenchantitem.bss", "display_level", "specialenchantitem_bss", "Display Level", "Grade"),
    EnumField("specialpass.bss", "content_type", "specialpass_bss", "Content Types", "Lua enum"),
    EnumField("submenu.bss", "tag", "submenu_bss", "Tags", "Badge"),
    EnumField("ui_skillgroup_awakening.bss", "types", "ui_skillgroup_bss", "Cell Types", "Enum"),
    EnumField("ui_skillgroup_combat.bss", "types", "ui_skillgroup_bss", "Cell Types", "Enum"),
    EnumField("ui_skillgroup_succession.bss", "types", "ui_skillgroup_bss", "Cell Types", "Enum"),
    EnumField("uigrowthpasslayout.bss", "cell_type", "uigrowthpasslayout_bss", "Cell Types", "Name"),
    EnumField("weatheractor.dbss", "weather_type", "weatheractor_dbss", "Weather Types", "Name"),
)

# (first layout, last layout or None, value -> name)
EnumRange = tuple[int, int | None, dict[str, str]]


def compiled_enums(docs: Path, fields: Sequence[EnumField] = ENUM_FIELDS) -> dict[str, dict[str, list[EnumRange]]]:
    """File name -> field -> its names per range of layouts. Two tables for one range add up."""
    paths = {path.stem: path for path in (docs / "file-formats").rglob("*.md")}
    enums: dict[str, dict[str, list[EnumRange]]] = {}
    for enum in fields:
        path = paths.get(enum.doc)
        if path is None:
            raise ValueError(f"{enum.file} {enum.field}: no doc {enum.doc}.md")
        names = value_names(path.read_text(encoding="utf-8"), enum.heading, enum.column)
        if not names:
            raise ValueError(f"{path.name}: no table with a `{enum.column}` column under `{enum.heading}`, which names {enum.field}")
        ranges = enums.setdefault(enum.file, {}).setdefault(enum.field, [])
        if ranges and ranges[-1][:2] == (enum.first_layout, enum.last_layout):
            names = dict(sorted({**ranges.pop()[2], **names}.items(), key=lambda item: int(item[0])))
        ranges.append((enum.first_layout, enum.last_layout, names))
    return enums


def value_names(text: str, heading: str, column: str) -> dict[str, str]:
    """Value -> name from the first table under `heading` that has a `column`; empty without one.

    A table may repeat its columns side by side.
    """
    lines = numbered_lines(text)
    section = next((found for level in _HEADING_LEVELS for found in sections(lines, level) if found.title == heading), None)
    table = next((found for found in tables(section.body) if column in found.header), None) if section is not None else None
    if table is None:
        return {}
    value_columns = [at for at, header in enumerate(table.header) if header == table.header[0]]
    name_columns = [at for at, header in enumerate(table.header) if header == column]
    names: dict[int, str] = {}
    for _line, cells in table.rows:
        for value_at, name_at in zip(value_columns, name_columns):
            value = _VALUE.match(cells[value_at])
            name = _LINK.sub(r"\1", cells[name_at]).replace("`", "").strip()
            if value and name not in _NO_NAMES and not name.startswith("("):
                names[int(value.group(1))] = name
    prefix = _shared_prefix(list(names.values()))
    return {str(value): name[len(prefix):] for value, name in sorted(names.items())}


def _shared_prefix(names: Sequence[str]) -> str:
    """The enum's own name in front of every member, such as `eChallengeType_`."""
    prefix = os.path.commonprefix(names) if len(names) > 1 else ""
    return prefix[: prefix.rfind("_") + 1]
