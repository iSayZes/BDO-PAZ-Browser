"""Fields that several tables of `tables.py` share."""

from __future__ import annotations

from dataclasses import replace

from _common.character import character_name
from _common.character_key import CHARACTER_KEY_LIMIT, LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange
from _common.item_key import item_name_tagged
from _common.title import title_name
from .layout import IconLookup, NameLookup, ValueField, ValueTable
from .names import item_icon_path, map_color_text, rgb_text


CHARACTER_NAME = NameLookup("character_name", "character", character_name)
CHARACTER_KEY = ValueField("character_key", "I", "characterId", CHARACTER_NAME, limit=CHARACTER_KEY_LIMIT)
_ITEM_NAME = NameLookup("item_name", "item", item_name_tagged, is_tagged=True)
_ITEM_ICON = IconLookup("icon_path", "icon", item_icon_path)


def item_field(name: str) -> ValueField:
    """A u32 item field under `name`, with the item's LOC name and icon."""
    return ValueField(name, "I", "itemId", _ITEM_NAME, _ITEM_ICON)


ITEM_ID = item_field("item_id")
# The same item field, for the tables whose source sheet names it `ItemKey`.
ITEM_KEY = item_field("item_key")
TITLE_ID = ValueField("title_id", "I", "titleId", NameLookup("title_name", "title", title_name))
# A colour of a region map bitmap (`ui_texture/minimap/area/<name>map.bmp`),
# as its `.rid` palette lists it; hardcorechannelinfo_bss.md, Field Names.
MAP_COLOR = ValueField("map_color", "3s", "mapColor", display=map_color_text)
# The same colour read as the u32 it is, `0x00RRGGBB`: the key of the map the
# file stores, then the copy the record starts with (siegeinfo_bss.md, Field Names).
MAP_COLOR_KEY = ValueField("map_color", "I", "mapColor", display=rgb_text)
MAP_COLOR_DUP = ValueField("map_color_dup", "I")
MAP_COLORS: tuple[ValueField, ...] = (MAP_COLOR_KEY, MAP_COLOR_DUP)


def _narrow(field: ValueField) -> ValueField:
    if field.fmt != "I":
        raise ValueError(f"{field.name} is no u32 key")
    return replace(field, fmt="H", limit=None)


def with_narrow_keys(table: ValueTable, first_client: int, *names: str) -> ValueTable:
    """`table` with a second layout, in which the u32 key fields `names` are u16.

    `table` reads client 3561 on, the u16 layout the clients `first_client` to
    3537. The older layouts `table` already has come after it.
    """
    names = names or (CHARACTER_KEY.name,)
    missing = set(names) - {field.name for field in table.fields}
    if missing:
        raise ValueError(f"{table.file_name}: no field {', '.join(sorted(missing))}")
    narrow = replace(
        table,
        fields=tuple(_narrow(field) if field.name in names else field for field in table.fields),
        clients=(ClientRange(first_client, LAST_NARROW_KEY_CLIENT),),
        older_layouts=(),
    )
    return replace(table, clients=(ClientRange(WIDE_KEY_CLIENT),), older_layouts=(narrow, *table.older_layouts))
