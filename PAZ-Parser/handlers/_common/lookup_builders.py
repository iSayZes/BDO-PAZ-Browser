"""Which lookup indexes exist and how each is built.

Every index is one `IndexSpec`: the tables it reads and the function that turns
them into `{entity_id: value}`. `build_indexes` reads each table once, so specs
that share a source reuse its payload, such as the 194 MB `itemenchant.dbss`
behind both the item icons and the character-to-item links. Builders that need
the same parse of it share that too (`shared_parse.py`).

This lives with the handlers, not in the app core, so a new index needs no
core change: the core only calls `build_indexes()`, installs the result
(`lookup_index.py`) and caches it (`api/bdo_lookup_indexes.py`).

Builders are imported at module level so that the core's cache fingerprint,
which follows this module's imports, reaches every builder and helper that
shapes the result.
"""

from __future__ import annotations

import logging
import struct
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from typing import cast

from _common.icon_index import borrow_icons
from _common.region_spawns import build_character_spawn_index, build_dialog_spawn_index, build_knowledge_quest_spawn_index
from _bss.buffsimply.parser import build_buff_icon_index
from _bss.dropuihuntinggroundinfo.parser import (
    build_character_hunting_ground_index,
    build_hunting_ground_name_kr_index,
)
from _bss.exploration.parser import build_map_node_index, build_node_name_kr_index, build_node_parent_index
from _bss.fieldinfo.parser import build_field_name_index
from _bss.groupcameradata.parser import build_cutscene_icon_index
from _bss.instancefieldmapinfo.parser import build_instance_field_title_index
from _bss.itemexchangesource.parser import build_exchange_name_kr_index
from _bss.lightstoneset.parser import build_lightstone_set_index
from _bss.mansionpartinfo.parser import build_manor_part_icon_index
from _bss.menu.parser import build_menu_icon_index, build_menu_icon_region_index
from _bss.pcgrowthsimply.parser import build_playable_class_index
from _bss.plantexchangegroup.parser import build_production_item_index, build_production_luck_item_index
from _bss.questjournalvideoinfo.parser import build_quest_artwork_index
from _bss.specialenchantitem.parser import build_item_key_icon_index
from _bss.submenu.parser import build_submenu_icon_index, build_submenu_icon_region_index
from _bwp.waypoint.worldmap import WORLDMAP_FILE, build_node_link_index
from _common.lookup_index import IndexKind, LookupValue
from _common.shared_parse import shared_parses
from _dbss.characterobject.parser import build_character_icon_index
from _dbss.characterstatic.parser import (
    build_character_ai_script_index,
    build_character_group_index,
    build_character_name_kr_index,
    build_character_title_kr_index,
    build_knowledge_character_index,
)
from _dbss.buff.parser import build_teleport_buff_index, build_teleport_buff_name_index
from _dbss.detail_dialog.parser import build_character_lease_index, build_dialog_key_index
from _dbss.instancefield.parser import build_instance_field_name_index
from _dbss.itemenchant.parser import (
    build_buff_item_index,
    build_character_item_index,
    build_customized_item_box_index,
    build_enchant_key_item_index,
    build_enhancement_type_item_index,
    build_item_grade_index,
    build_item_icon_index,
    build_item_name_kr_index,
    build_marble_dice_group_item_index,
    build_mesh_key_item_index,
)
from _dbss.detail_dialog.knowledge import build_knowledge_dialog_condition_index, build_knowledge_dialog_index
from _dbss.knowledgelearning.parser import (
    build_knowledge_learning_character_index,
    build_knowledge_learning_item_index,
)
from _dbss.mentalcard.indexes import (
    build_knowledge_card_icon_index,
    build_knowledge_card_name_kr_index,
    build_knowledge_card_position_index,
)
from _dbss.mentaltheme.indexes import (
    build_knowledge_theme_children_index,
    build_knowledge_theme_entries_index,
    build_knowledge_theme_graded_index,
    build_knowledge_theme_index,
    build_knowledge_theme_name_kr_index,
)
from _dbss.quest.indexes import build_knowledge_quest_index, build_knowledge_quest_info_index
from _dbss.quest.parser import build_quest_icon_index
from _dbss.skill.parser import build_skill_buff_index
from _dbss.teleport.parser import build_teleport_nearest_node_index
from _dbss.textbind.parser import build_text_bind_kr_index
from _dbss.skilltype.parser import build_skill_icon_index, build_skill_name_index
from _dbss.worldmapmonster.parser import build_worldmap_marker_icon_index

_BINARY = "gamecommondata/binary"
ITEMENCHANT = f"{_BINARY}/itemenchant.dbss"
ITEMENCHANT_OFFSET = f"{_BINARY}/itemenchantoffset.dbss"
QUEST = f"{_BINARY}/quest.dbss"
CHARACTEROBJECT = f"{_BINARY}/characterobject.dbss"
CHARACTEROBJECT_OFFSET = f"{_BINARY}/characterobjectoffset.dbss"
CHARACTERSTATIC = f"{_BINARY}/characterstatic.dbss"
CHARACTERSTATIC_OFFSET = f"{_BINARY}/characterstaticoffset.dbss"
KNOWLEDGELEARNING = f"{_BINARY}/knowledgelearning.dbss"
KNOWLEDGELEARNING_OFFSET = f"{_BINARY}/knowledgelearningoffset.dbss"
MENTALTHEME = f"{_BINARY}/mentaltheme.dbss"
MENTALTHEME_OFFSET = f"{_BINARY}/mentalthemeoffset.dbss"
MENTALCARD = f"{_BINARY}/mentalcard.dbss"
MENTALCARD_OFFSET = f"{_BINARY}/mentalcardoffset.dbss"
DETAIL_DIALOG = f"{_BINARY}/detail_dialog.dbss"
DETAIL_DIALOG_OFFSET = f"{_BINARY}/detail_dialogoffset.dbss"
REGIONCLIENTDATA = "gamecommondata/regionclientdata_en_.xml"
SKILL = f"{_BINARY}/skill.dbss"
SKILL_OFFSET = f"{_BINARY}/skilloffset.dbss"
SKILLTYPE = f"{_BINARY}/skilltype.dbss"
SKILLTYPE_OFFSET = f"{_BINARY}/skilltypeoffset.dbss"
BUFFSIMPLY = f"{_BINARY}/buffsimply.bss"
PCGROWTHSIMPLY = f"{_BINARY}/pcgrowthsimply.bss"
SPECIALENCHANTITEM = f"{_BINARY}/specialenchantitem.bss"
QUESTJOURNALVIDEOINFO = f"{_BINARY}/questjournalvideoinfo.bss"
MANSIONPARTINFO = f"{_BINARY}/mansionpartinfo.bss"
GROUPCAMERADATA = f"{_BINARY}/groupcameradata.bss"
WORLDMAPMONSTER_MANAGER = f"{_BINARY}/worldmapmonsterstaticstatusmanager.bss"
# WORLDMAPMONSTER_MANAGER up to client 3483, in Layout 2 with an offset file.
WORLDMAPMONSTER = f"{_BINARY}/worldmapmonster.dbss"
WORLDMAPMONSTER_OFFSET = f"{_BINARY}/worldmapmonsteroffset.dbss"
MENU = f"{_BINARY}/menu.bss"
SUBMENU = f"{_BINARY}/submenu.bss"
PLANTEXCHANGEGROUP = f"{_BINARY}/plantexchangegroup.bss"
ITEMEXCHANGESOURCE = f"{_BINARY}/itemexchangesource.bss"
ITEMMAINGROUP = f"{_BINARY}/itemmaingroup.bss"
ITEMSUBGROUP = f"{_BINARY}/itemsubgroup.dbss"
ITEMSUBGROUP_OFFSET = f"{_BINARY}/itemsubgroupoffset.dbss"
EXPLORATION = f"{_BINARY}/exploration.bss"
BUFF = f"{_BINARY}/buff.dbss"
BUFF_OFFSET = f"{_BINARY}/buffoffset.dbss"
TELEPORT = f"{_BINARY}/teleport.dbss"
LIGHTSTONESET = f"{_BINARY}/lightstoneset.bss"
INSTANCEFIELD = f"{_BINARY}/instancefield.dbss"
FIELDINFO = f"{_BINARY}/fieldinfo.bss"
INSTANCEFIELDMAPINFO = f"{_BINARY}/instancefieldmapinfo.bss"
STRINGTABLE = f"{_BINARY}/stringtable.bss"
TEXTBIND_MANAGER = f"{_BINARY}/textbindstaticstatusmanager.bss"
# TEXTBIND_MANAGER up to client 3483, same layout.
TEXTBIND = f"{_BINARY}/textbind.dbss"
DROPUIHUNTINGGROUNDINFO = f"{_BINARY}/dropuihuntinggroundinfo.bss"
WORLDMAP = f"gamecommondata/waypoint_binary/{WORLDMAP_FILE}"

# plantexchangegroup.bss, then its exchanges, then the drop group tables.
_PRODUCTION_SOURCES = (PLANTEXCHANGEGROUP, ITEMEXCHANGESOURCE, ITEMMAINGROUP, ITEMSUBGROUP, ITEMSUBGROUP_OFFSET)

# Every built index, keyed by `IndexKind.value`.
BuiltIndexes = dict[str, Mapping[int, LookupValue]]


@dataclass(frozen=True)
class IndexSpec:
    """One index: `build` receives the payloads of `sources`, in that order.

    `older_sources` are the same files under the names older clients ship
    them as, read when one of `sources` is missing.
    """

    kind: IndexKind
    sources: tuple[str, ...]
    build: Callable[..., Mapping[int, LookupValue]]
    older_sources: tuple[str, ...] = ()


# Adding an index is one entry here plus its `IndexKind` member.
INDEX_SPECS: tuple[IndexSpec, ...] = (
    IndexSpec(IndexKind.ITEM_ICON, (ITEMENCHANT, ITEMENCHANT_OFFSET), build_item_icon_index),
    IndexSpec(IndexKind.ITEM_GRADE, (ITEMENCHANT, ITEMENCHANT_OFFSET), build_item_grade_index),
    IndexSpec(IndexKind.ITEM_NAME_KR, (ITEMENCHANT, ITEMENCHANT_OFFSET), build_item_name_kr_index),
    # enchantstaticstatus.dbss key -> the items that enhance with it.
    IndexSpec(IndexKind.ENCHANT_KEY_ITEMS, (ITEMENCHANT, ITEMENCHANT_OFFSET), build_enchant_key_item_index),
    # Enhancement type -> its items, for the guaranteeenchantss.dbss Items column.
    IndexSpec(
        IndexKind.ENHANCEMENT_TYPE_ITEMS,
        (ITEMENCHANT, ITEMENCHANT_OFFSET),
        build_enhancement_type_item_index,
    ),
    # marblegamediceitemgroup.dbss group -> the items that grant it.
    IndexSpec(
        IndexKind.MARBLE_DICE_GROUP_ITEMS,
        (ITEMENCHANT, ITEMENCHANT_OFFSET),
        build_marble_dice_group_item_index,
    ),
    # customizeditem.dbss key -> the box items that open it.
    IndexSpec(
        IndexKind.CUSTOMIZED_ITEM_BOXES,
        (ITEMENCHANT, ITEMENCHANT_OFFSET),
        build_customized_item_box_index,
    ),
    # Item mesh key -> the items that wear it, for the itemeffectchange.dbss Items column.
    IndexSpec(IndexKind.MESH_KEY_ITEMS, (ITEMENCHANT, ITEMENCHANT_OFFSET), build_mesh_key_item_index),
    IndexSpec(IndexKind.QUEST_ICON, (QUEST,), build_quest_icon_index),
    IndexSpec(
        IndexKind.CHARACTER_ICON,
        (CHARACTEROBJECT, CHARACTEROBJECT_OFFSET),
        build_character_icon_index,
    ),
    IndexSpec(
        IndexKind.CHARACTER_ITEM,
        (ITEMENCHANT, ITEMENCHANT_OFFSET),
        build_character_item_index,
    ),
    IndexSpec(
        IndexKind.KNOWLEDGE_CHARACTERS,
        (CHARACTERSTATIC, CHARACTERSTATIC_OFFSET),
        build_knowledge_character_index,
    ),
    # Character -> its AI script, for the "Used by" list of an .ai file.
    IndexSpec(
        IndexKind.CHARACTER_AI_SCRIPT,
        (CHARACTERSTATIC, CHARACTERSTATIC_OFFSET),
        build_character_ai_script_index,
    ),
    # Character -> Korean name, the fallback of character_name() without a LOC name.
    IndexSpec(
        IndexKind.CHARACTER_NAME_KR,
        (CHARACTERSTATIC, CHARACTERSTATIC_OFFSET),
        build_character_name_kr_index,
    ),
    # Character -> Korean title, the fallback of character_title() without a LOC title.
    IndexSpec(
        IndexKind.CHARACTER_TITLE_KR,
        (CHARACTERSTATIC, CHARACTERSTATIC_OFFSET),
        build_character_title_kr_index,
    ),
    # character_group -> its characters, for killMonsterGroup and the soul collectors.
    IndexSpec(
        IndexKind.CHARACTER_GROUP_MEMBERS,
        (CHARACTERSTATIC, CHARACTERSTATIC_OFFSET),
        build_character_group_index,
    ),
    IndexSpec(
        IndexKind.KNOWLEDGE_LEARNING_CHARACTERS,
        (KNOWLEDGELEARNING, KNOWLEDGELEARNING_OFFSET),
        build_knowledge_learning_character_index,
    ),
    IndexSpec(
        IndexKind.KNOWLEDGE_LEARNING_ITEMS,
        (KNOWLEDGELEARNING, KNOWLEDGELEARNING_OFFSET),
        build_knowledge_learning_item_index,
    ),
    # The Knowledge view's tree (knowledge_tree.py): themes, their cards and child themes.
    IndexSpec(IndexKind.KNOWLEDGE_THEME, (MENTALTHEME, MENTALTHEME_OFFSET), build_knowledge_theme_index),
    IndexSpec(
        IndexKind.KNOWLEDGE_THEME_ENTRIES,
        (MENTALTHEME, MENTALTHEME_OFFSET),
        build_knowledge_theme_entries_index,
    ),
    IndexSpec(
        IndexKind.KNOWLEDGE_THEME_CHILDREN,
        (MENTALTHEME, MENTALTHEME_OFFSET),
        build_knowledge_theme_children_index,
    ),
    IndexSpec(
        IndexKind.KNOWLEDGE_THEME_GRADED,
        (MENTALTHEME, MENTALTHEME_OFFSET),
        build_knowledge_theme_graded_index,
    ),
    IndexSpec(
        IndexKind.KNOWLEDGE_THEME_NAME_KR,
        (MENTALTHEME, MENTALTHEME_OFFSET),
        build_knowledge_theme_name_kr_index,
    ),
    IndexSpec(
        IndexKind.KNOWLEDGE_CARD_NAME_KR,
        (MENTALCARD, MENTALCARD_OFFSET),
        build_knowledge_card_name_kr_index,
    ),
    IndexSpec(IndexKind.KNOWLEDGE_CARD_ICON, (MENTALCARD, MENTALCARD_OFFSET), build_knowledge_card_icon_index),
    IndexSpec(
        IndexKind.KNOWLEDGE_CARD_POSITION,
        (MENTALCARD, MENTALCARD_OFFSET),
        build_knowledge_card_position_index,
    ),
    IndexSpec(IndexKind.KNOWLEDGE_DIALOGS, (DETAIL_DIALOG, DETAIL_DIALOG_OFFSET), build_knowledge_dialog_index),
    IndexSpec(
        IndexKind.KNOWLEDGE_DIALOG_CONDITIONS,
        (DETAIL_DIALOG, DETAIL_DIALOG_OFFSET),
        build_knowledge_dialog_condition_index,
    ),
    IndexSpec(IndexKind.DIALOG_SPAWN, (REGIONCLIENTDATA, DETAIL_DIALOG_OFFSET), build_dialog_spawn_index),
    IndexSpec(IndexKind.CHARACTER_SPAWN, (REGIONCLIENTDATA,), build_character_spawn_index),
    IndexSpec(IndexKind.KNOWLEDGE_QUESTS, (QUEST,), build_knowledge_quest_index),
    IndexSpec(IndexKind.KNOWLEDGE_QUEST_INFO, (QUEST,), build_knowledge_quest_info_index),
    IndexSpec(IndexKind.KNOWLEDGE_QUEST_SPAWN, (REGIONCLIENTDATA, QUEST), build_knowledge_quest_spawn_index),
    IndexSpec(
        IndexKind.CHARACTER_LEASES,
        (DETAIL_DIALOG, DETAIL_DIALOG_OFFSET),
        build_character_lease_index,
    ),
    # Which quest dialog keys open a detail_dialog.dbss row.
    IndexSpec(IndexKind.DIALOG_KEYS, (DETAIL_DIALOG_OFFSET,), build_dialog_key_index),
    IndexSpec(IndexKind.SKILL_ICON, (SKILLTYPE, SKILLTYPE_OFFSET), build_skill_icon_index),
    IndexSpec(IndexKind.SKILL_NAME_KR, (SKILLTYPE, SKILLTYPE_OFFSET), build_skill_name_index),
    # Records follow the count back to back, so the offset companion is not needed.
    IndexSpec(IndexKind.TEXT_BIND_KR, (TEXTBIND_MANAGER,), build_text_bind_kr_index, (TEXTBIND,)),
    # buffsimply.bss holds the buff.dbss icon paths in fixed rows, 1.4 MB against 12 MB.
    IndexSpec(IndexKind.BUFF_ICON, (BUFFSIMPLY,), build_buff_icon_index),
    # The client's own playable classes for the class labels, one 10-byte row per class type.
    IndexSpec(IndexKind.PLAYABLE_CLASSES, (PCGROWTHSIMPLY,), build_playable_class_index),
    # The per-level icons of itemenchant.dbss for the items that change icon, 175 KB.
    IndexSpec(IndexKind.ITEM_KEY_ICON, (SPECIALENCHANTITEM,), build_item_key_icon_index),
    # Icons only their own tables show today, a few KB each, indexed for later use.
    IndexSpec(IndexKind.QUEST_ARTWORK_ICON, (QUESTJOURNALVIDEOINFO,), build_quest_artwork_index),
    IndexSpec(IndexKind.MANOR_PART_ICON, (MANSIONPARTINFO,), build_manor_part_icon_index),
    IndexSpec(IndexKind.CUTSCENE_ICON, (GROUPCAMERADATA,), build_cutscene_icon_index),
    # The build reads Layout 3 from the one new source, Layout 2 from the two older ones.
    IndexSpec(
        IndexKind.WORLDMAP_MARKER_ICON,
        (WORLDMAPMONSTER_MANAGER,),
        build_worldmap_marker_icon_index,
        (WORLDMAPMONSTER, WORLDMAPMONSTER_OFFSET),
    ),
    IndexSpec(IndexKind.MENU_ICON, (MENU,), build_menu_icon_index),
    IndexSpec(IndexKind.MENU_ICON_REGION, (MENU,), build_menu_icon_region_index),
    IndexSpec(IndexKind.SUBMENU_ICON, (SUBMENU,), build_submenu_icon_index),
    IndexSpec(IndexKind.SUBMENU_ICON_REGION, (SUBMENU,), build_submenu_icon_region_index),
    # The few hundred production exchanges out of the 3 MB itemexchangesource.bss
    # and their drop groups out of the 13 MB itemsubgroup.dbss.
    IndexSpec(IndexKind.PRODUCTION_ITEMS, _PRODUCTION_SOURCES, build_production_item_index),
    IndexSpec(IndexKind.PRODUCTION_LUCK_ITEMS, _PRODUCTION_SOURCES, build_production_luck_item_index),
    # Exchange key -> Korean name, for the tables that store an exchange key.
    IndexSpec(IndexKind.EXCHANGE_NAME_KR, (ITEMEXCHANGESOURCE,), build_exchange_name_kr_index),
    IndexSpec(IndexKind.SKILL_BUFFS, (SKILL, SKILL_OFFSET), build_skill_buff_index),
    # The item to buff link: itemenchant.dbss skill keys -> skill.dbss buff_ids.
    IndexSpec(
        IndexKind.BUFF_ITEMS,
        (ITEMENCHANT, ITEMENCHANT_OFFSET, SKILL, SKILL_OFFSET),
        build_buff_item_index,
    ),
    # Sub-node -> parent node, so a sub-node reads `Bambu Valley - Mining`.
    IndexSpec(IndexKind.NODE_PARENT, (EXPLORATION, WORLDMAP), build_node_parent_index),
    # The Map view's node layer (map_nodes.py): kind and waypoint position per node.
    IndexSpec(IndexKind.MAP_NODE, (EXPLORATION, WORLDMAP), build_map_node_index),
    IndexSpec(IndexKind.NODE_NAME_KR, (EXPLORATION,), build_node_name_kr_index),
    IndexSpec(IndexKind.NODE_LINKS, (WORLDMAP,), build_node_link_index),
    # The 654 teleport buffs out of the 12 MB buff.dbss, to name teleport.dbss points.
    IndexSpec(IndexKind.TELEPORT_BUFFS, (BUFF, BUFF_OFFSET), build_teleport_buff_index),
    IndexSpec(IndexKind.TELEPORT_BUFF_NAME_KR, (BUFF, BUFF_OFFSET), build_teleport_buff_name_index),
    # Where a teleport buff goes, for its Effect text: the 11 KB teleport.dbss
    # against the worldmap graph.
    IndexSpec(IndexKind.TELEPORT_NEAREST_NODE, (TELEPORT, WORLDMAP), build_teleport_nearest_node_index),
    # Lightstone item -> its sets, for the itemenchant.dbss Lightstone Sets column.
    IndexSpec(IndexKind.LIGHTSTONE_SETS, (LIGHTSTONESET,), build_lightstone_set_index),
    # Instance field key -> name, for the buff.dbss Effect text of type 176.
    IndexSpec(IndexKind.INSTANCE_FIELD_NAME, (INSTANCEFIELD,), build_instance_field_name_index),
    # Instance field key -> GAME sheet hash of its title, read in the loaded LOC language.
    IndexSpec(
        IndexKind.INSTANCE_FIELD_TITLE,
        (INSTANCEFIELDMAPINFO, STRINGTABLE),
        build_instance_field_title_index,
    ),
    # Field number -> name, for the instancefield.dbss and instancedungeoninfo.dbss Field columns.
    IndexSpec(IndexKind.FIELD_NAME, (FIELDINFO,), build_field_name_index),
    # Monster -> the drop window hunting grounds that list it, for the monstergroup.dbss
    # Hunting Grounds column; the names fall back to Korean like the other *_NAME_KR kinds.
    IndexSpec(
        IndexKind.CHARACTER_HUNTING_GROUNDS,
        (DROPUIHUNTINGGROUNDINFO,),
        build_character_hunting_ground_index,
    ),
    IndexSpec(
        IndexKind.HUNTING_GROUND_NAME_KR,
        (DROPUIHUNTINGGROUNDINFO,),
        build_hunting_ground_name_kr_index,
    ),
)


# What a parser raises on a table of another layout: its own ValueError, or the
# error of a read past the end of the file.
_PARSE_ERRORS = (ValueError, struct.error, IndexError)


def build_indexes(
    read: Callable[[str], bytes | None],
    exists: Callable[[str], bool],
    specs: tuple[IndexSpec, ...] = INDEX_SPECS,
    on_skip: Callable[[tuple[str, ...]], None] | None = None,
) -> BuiltIndexes:
    """Build every spec whose sources are all present and parse, keyed by kind value.

    `read` returns a PAZ payload or None; `exists` answers whether a PAZ path
    is shipped, for the character icon borrowing step. A source that does not
    parse (raises one of `_PARSE_ERRORS`) drops its own specs only; each one is logged,
    and the PAZ paths it was read from go to `on_skip`. An old client's table, read as its NA copy
    (`paz/na_copy.py`), can predate the layout the parser reads.
    """
    payloads: dict[str, bytes | None] = {}

    def load(path: str) -> bytes | None:
        if path not in payloads:
            payloads[path] = read(path)
        return payloads[path]

    indexes: BuiltIndexes = {}
    with shared_parses():
        for spec in specs:
            paths = spec.sources
            data = [load(path) for path in paths]
            if any(payload is None for payload in data) and spec.older_sources:
                paths = spec.older_sources
                data = [load(path) for path in paths]
            if any(payload is None for payload in data):
                continue
            try:
                indexes[spec.kind.value] = dict(spec.build(*data))
            except _PARSE_ERRORS as ex:
                logging.warning("Could not build the %s lookup index: %s", spec.kind.value, ex)
                if on_skip is not None:
                    on_skip(paths)

    return _with_borrowed_character_icons(indexes, exists)


def index_sources() -> frozenset[str]:
    """The PAZ path of every table an index is built from."""
    return frozenset(path for spec in INDEX_SPECS for path in (*spec.sources, *spec.older_sources))


def skipped_tables(skipped: list[tuple[str, ...]]) -> str:
    """The file names of the paths `on_skip` got, sorted and comma-separated, for the status line."""
    return ", ".join(sorted({path.rsplit("/", 1)[-1] for paths in skipped for path in paths}))


def _with_borrowed_character_icons(
    indexes: BuiltIndexes,
    exists: Callable[[str], bool],
) -> BuiltIndexes:
    """Give characters without a working icon the icon of their item.

    Fences, crops and pets often store no icon, or one the client does not
    ship, while the item that places or summons them does.
    """
    characters = indexes.get(IndexKind.CHARACTER_ICON.value)
    items = indexes.get(IndexKind.ITEM_ICON.value)
    links = indexes.get(IndexKind.CHARACTER_ITEM.value)
    if characters is None or items is None or links is None:
        return indexes

    # The builders fix the value types: icon kinds hold paths, links hold IDs.
    merged = borrow_icons(
        cast(dict[int, str], characters),
        cast(dict[int, str], items),
        cast(dict[int, int], links),
        exists,
    )
    return {**indexes, IndexKind.CHARACTER_ICON.value: merged}
