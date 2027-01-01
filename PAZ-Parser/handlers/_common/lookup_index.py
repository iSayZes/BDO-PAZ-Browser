"""Cached `entity ID -> value` lookups built from big source tables.

Some joins need a table far too large to open as a companion on every preview,
such as the 194 MB `itemenchant.dbss`. The app builds each lookup once per PAZ
folder, caches it on disk, and injects it here, the same way `loc.py` receives
LOC data. Handlers then read it by kind and ID and show a dash when the index is
not loaded.

`icon_index.py` layers overrides and ID derivation on top of the icon kinds.
"""

from __future__ import annotations

from collections.abc import Mapping
from enum import Enum

from _common.data_deps import index_dep, note_read

# An icon path, one linked ID, or several linked IDs.
LookupValue = int | str | tuple[int, ...]


class IndexKind(Enum):
    """Every lookup index the app can build.

    Values double as disk-cache keys, so renaming one orphans its cached data
    until the next rebuild.
    """

    ITEM_ICON = "item_icon"
    QUEST_ICON = "quest_icon"
    CHARACTER_ICON = "character_icon"
    CHARACTER_ITEM = "character_item"
    # Characters whose getknowledge() action script grants a card.
    KNOWLEDGE_CHARACTERS = "knowledge_characters"
    # Characters that teach a card through knowledgelearning.dbss (monsters, nodes).
    KNOWLEDGE_LEARNING_CHARACTERS = "knowledge_learning_characters"
    # Items that teach a card through knowledgelearning.dbss.
    KNOWLEDGE_LEARNING_ITEMS = "knowledge_learning_items"
    # (parent_id, increase_wp, need_count, increase_wp_2, need_count_2) of each
    # mentaltheme.dbss theme, parent 0 for a root, for the Knowledge view's tree.
    KNOWLEDGE_THEME = "knowledge_theme"
    # Card IDs and child theme IDs of each theme, in stored order.
    KNOWLEDGE_THEME_ENTRIES = "knowledge_theme_entries"
    KNOWLEDGE_THEME_CHILDREN = "knowledge_theme_children"
    # 1 for each theme whose cards get a grade (C to S).
    KNOWLEDGE_THEME_GRADED = "knowledge_theme_graded"
    # Korean mentaltheme.dbss and mentalcard.dbss names, the fallbacks when LOC
    # type 9 or 34 has none.
    KNOWLEDGE_THEME_NAME_KR = "knowledge_theme_name_kr"
    KNOWLEDGE_CARD_NAME_KR = "knowledge_card_name_kr"
    KNOWLEDGE_CARD_ICON = "knowledge_card_icon"
    # (x, y, z) in whole world cm of each mentalcard.dbss card that has a position.
    KNOWLEDGE_CARD_POSITION = "knowledge_card_position"
    # Keys of the detail_dialog.dbss dialogs with an option that gives a card, one
    # per option, and the condition of each of those options, one per line.
    KNOWLEDGE_DIALOGS = "knowledge_dialogs"
    KNOWLEDGE_DIALOG_CONDITIONS = "knowledge_dialog_conditions"
    # Flat (x, z, ...) in whole world cm of the NPC spawns with each dialog key
    # (regionclientdata_en_.xml).
    DIALOG_SPAWN = "dialog_spawn"
    # (spawn count, x, z, region key, ...) of each character the client places
    # (regionclientdata_en_.xml), x and z those of its first spawn; read through
    # _common/region_spawns.py.
    CHARACTER_SPAWN = "character_spawn"
    # Packed IDs of the quests that reward each card (quest.dbss).
    KNOWLEDGE_QUESTS = "knowledge_quests"
    # (hand-in dialog key, packed ID of the first quest of its chain) of each of
    # those quests, 0 for none.
    KNOWLEDGE_QUEST_INFO = "knowledge_quest_info"
    # DIALOG_SPAWN for the hand-in dialogs of those quests.
    KNOWLEDGE_QUEST_SPAWN = "knowledge_quest_spawn"
    # Stem of the `.ai` script each character runs (characterstatic.dbss), as written.
    CHARACTER_AI_SCRIPT = "character_ai_script"
    # Korean characterstatic.dbss names, the fallback when LOC type 6 has none;
    # read through _common/character.py.
    CHARACTER_NAME_KR = "character_name_kr"
    # Korean characterstatic.dbss titles, the fallback when LOC type 6 has none;
    # read through _common/character.py.
    CHARACTER_TITLE_KR = "character_title_kr"
    # Character IDs of each characterstatic.dbss character_group, ascending;
    # read through _common/character_group.py.
    CHARACTER_GROUP_MEMBERS = "character_group_members"
    # Flat (item_id, cost, ...) pairs; read through _common/lease.py.
    CHARACTER_LEASES = "character_leases"
    # Every detail_dialog.dbss key -> its character ID; read through _common/quest/dialog.py.
    DIALOG_KEYS = "dialog_keys"
    SKILL_ICON = "skill_icon"
    # Korean skilltype.dbss names, the fallback when LOC type 10 has none.
    SKILL_NAME_KR = "skill_name_kr"
    BUFF_ICON = "buff_icon"
    # Per-level icons of the items whose icon changes with their level.
    ITEM_KEY_ICON = "item_key_icon"
    # Grade (0 to 5) of each base item ID, which colours its name.
    ITEM_GRADE = "item_grade"
    # Korean itemenchant.dbss names, the fallback when LOC type 0 has none.
    ITEM_NAME_KR = "item_name_kr"
    # Korean textbind.dbss PC text by key hash, the fallback when LOC type 59 has none.
    TEXT_BIND_KR = "text_bind_kr"
    # Journal page artwork by packed quest ID, not the quest's own icon.
    QUEST_ARTWORK_ICON = "quest_artwork_icon"
    # Manor part blueprints by manor_part_key(character_id, part).
    MANOR_PART_ICON = "manor_part_icon"
    CUTSCENE_ICON = "cutscene_icon"
    WORLDMAP_MARKER_ICON = "worldmap_marker_icon"
    # Sprite sheet paths; the *_REGION kinds hold (x1, y1, x2, y2) in the sheet.
    MENU_ICON = "menu_icon"
    MENU_ICON_REGION = "menu_icon_region"
    SUBMENU_ICON = "submenu_icon"
    SUBMENU_ICON_REGION = "submenu_icon_region"
    # Packed item keys a worker production key produces (its exchange's product drop group).
    PRODUCTION_ITEMS = "production_items"
    # Packed item keys of the luck drop group of a worker production key's exchange.
    PRODUCTION_LUCK_ITEMS = "production_luck_items"
    # Korean itemexchangesource.bss name of every exchange key ('' for none), the
    # fallback for LOC type 24; read through _common/item_exchange.py.
    EXCHANGE_NAME_KR = "exchange_name_kr"
    # Buff IDs a skill key applies, in slot order (skill.dbss buff_ids).
    SKILL_BUFFS = "skill_buffs"
    # Base item IDs whose skills apply a buff (itemenchant.dbss -> skill.dbss).
    BUFF_ITEMS = "buff_items"
    # Base item IDs per enchantstaticstatus.dbss enchant key, ascending.
    ENCHANT_KEY_ITEMS = "enchant_key_items"
    # Base item IDs per enhancement type (the guaranteeenchantss.dbss group), ascending.
    ENHANCEMENT_TYPE_ITEMS = "enhancement_type_items"
    # Base item IDs per marblegamediceitemgroup.dbss group key (contents event 98), ascending.
    MARBLE_DICE_GROUP_ITEMS = "marble_dice_group_items"
    # Base item IDs per customizeditem.dbss key (contents event 31 CustomizedItemBox), ascending.
    CUSTOMIZED_ITEM_BOXES = "customized_item_boxes"
    # Base item IDs per item mesh key (the itemenchant.dbss class entries, the
    # itemeffectchange.dbss key), ascending.
    MESH_KEY_ITEMS = "mesh_key_items"
    # Parent node key of each sub-node (exploration.bss + the worldmap graph).
    NODE_PARENT = "node_parent"
    # (node_kind, x, z, is_sub_node, is_sea) of each enabled node with a
    # worldmap waypoint, x and z in whole world cm, for the Map view's nodes.
    MAP_NODE = "map_node"
    # Korean exploration.bss name of each node, the fallback for LOC type 29.
    NODE_NAME_KR = "node_name_kr"
    # Node keys each worldmap node links to, for the Map view's node links.
    NODE_LINKS = "node_links"
    # Buff IDs that teleport to a point, by teleport_point_id(section, key).
    TELEPORT_BUFFS = "teleport_buffs"
    # Korean names of the teleport buffs, the last fallback for naming a point.
    TELEPORT_BUFF_NAME_KR = "teleport_buff_name_kr"
    # (nearest worldmap node key, metres) of each teleport point.
    TELEPORT_NEAREST_NODE = "teleport_nearest_node"
    # Set IDs each Lightstone item counts toward, as a member or substitute.
    LIGHTSTONE_SETS = "lightstone_sets"
    # Internal name of each instancefield.dbss field (`A1_001`), for buff type 176.
    INSTANCE_FIELD_NAME = "instance_field_name"
    # GAME sheet key hash of each instance field title (instancefieldmapinfo.bss).
    INSTANCE_FIELD_TITLE = "instance_field_title"
    # Name of each fieldinfo.bss field (`월드`, `A1_001`) by field number; read
    # through _bss/fieldinfo/names.py.
    FIELD_NAME = "field_name"
    # dropuihuntinggroundinfo.bss keys of the hunting grounds whose monster list
    # holds a character, ascending; read through _common/hunting_ground.py.
    CHARACTER_HUNTING_GROUNDS = "character_hunting_grounds"
    # Korean dropuihuntinggroundinfo.bss names, the fallback when LOC type 116 has none.
    HUNTING_GROUND_NAME_KR = "hunting_ground_name_kr"
    # `1` by each class type the client lets a player create (pcgrowthsimply.bss
    # is_playable); read through _common/class_type.py.
    PLAYABLE_CLASSES = "playable_classes"


# Dependency name each read reports to `data_deps`, built once per kind.
_DEPS: dict[IndexKind, str] = {kind: index_dep(kind.value) for kind in IndexKind}

# kind -> {entity_id: value}
_INDEXES: dict[IndexKind, Mapping[int, LookupValue]] = {}


def init_index(kind: IndexKind, mapping: Mapping[int, LookupValue] | None) -> None:
    """Install the index for one kind. Pass None to clear just that kind."""
    if mapping is None:
        _INDEXES.pop(kind, None)
        return

    _INDEXES[kind] = mapping


def clear_indexes() -> None:
    """Drop every loaded index, for a folder switch or a failed load."""
    _INDEXES.clear()


def is_index_loaded(kind: IndexKind) -> bool:
    note_read(_DEPS[kind])
    return kind in _INDEXES


def index_size(kind: IndexKind) -> int:
    note_read(_DEPS[kind])
    return len(_INDEXES.get(kind, ()))


def index_entries(kind: IndexKind) -> Mapping[int, LookupValue]:
    """Every entry of one kind, empty when the index is not loaded. Read only."""
    note_read(_DEPS[kind])
    return _INDEXES.get(kind, {})


def lookup(kind: IndexKind, entity_id: int) -> LookupValue | None:
    """The stored value, or None when the index is not loaded or lacks the ID."""
    note_read(_DEPS[kind])
    return _INDEXES.get(kind, {}).get(entity_id)
