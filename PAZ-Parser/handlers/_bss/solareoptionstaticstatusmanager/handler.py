"""solareoptionstaticstatusmanager.bss preview handler: the Arena of Solare rank and legacy tiers.

The view lists the rank tiers of every game mode, then the Solare Legacy
(footprint) tiers of Layout 5 with their emblem and name; the equipment
presets, the other values and the two unnamed footprint thresholds stay in
the parser's result.
"""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from bdo_models import PazEntry

from _bss.stringtable.parser import GAME_SHEET, RESOURCE_SHEET
from _bss.stringtable.text import STRINGTABLE_FILE, KeyHashes, ui_key_hashes, ui_key_text
from _common.html import Column, e, sprite_icon_cell, text_list_cell
from _common.item_key import item_count_text
from _common.lang import load_handler_strings
from _common.row_table import RowTableHandler
from _common.texture_string import (
    TEXTURE_STRING_COMBINE,
    TEXTURE_STRING_COMBINE_PATH,
    TextureRegion,
    icon_fields,
    parse_texture_regions,
)
from .parser import FILE_NAME, parse_solareoption_file, tier_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
_TIER_MASK = 0xFF
_SEPARATOR = "; "
# Record kinds, the keys of the lang file's `kinds` block.
RANK_KIND = "rank"
FOOTPRINT_KIND = "footprint"
# The rank tier fields a footprint tier has no value for.
_RANK_ONLY_FIELDS = ("game_mode", "rank_group", "tier", "min_rating", "max_ranking")


def _value_cell(value: object) -> str:
    """The value, or the empty marker for None (a field the row's kind does not have)."""
    return _EMPTY if value is None else e(value)


def _footprint_record(
    tier: dict,
    kinds: Mapping[str, str],
    hashes: KeyHashes,
    textures: dict[str, TextureRegion],
) -> dict:
    """A footprint tier in the shape of a rank tier record: its emblem as the icon, its name in LOC.

    `getName()` is shown through the `RESOURCE` sheet in panel_solrare_matching_1.luac.
    """
    return {
        **tier,
        **dict.fromkeys(_RANK_ONLY_FIELDS),
        "kind": FOOTPRINT_KIND,
        "kind_name": kinds[FOOTPRINT_KIND],
        "icon_texture_key": tier["emblem_texture_key"],
        # The key itself when LOC has no text for it.
        "name": ui_key_text(hashes, RESOURCE_SHEET, tier["name_key"]) or tier["name_key"],
        "item_lists": [],
        "item_list_texts": [],
        **icon_fields(textures, tier["emblem_texture_key"]),
    }


def _item_lists_text(item_lists: list[list[dict]]) -> list[str]:
    """`1: Seal of Solare x20`: each non-empty list, numbered from 1."""
    return [
        f"{number}: " + ", ".join(item_count_text(item["item_key"], item["count"]) for item in items)
        for number, items in enumerate(item_lists, start=1)
        if items
    ]


class SolareOptionHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["kind"], sort_key="kind_name"),
            Column(labels["gameMode"], "num", sort_key="game_mode"),
            Column(labels["rankGroup"], "num", sort_key="rank_group"),
            Column(labels["tier"], "num", sort_key="tier"),
            Column(labels["icon"], sort_key="icon_texture_key"),
            Column(labels["name"], sort_key="name"),
            Column(labels["minRating"], "num", sort_key="min_rating"),
            Column(labels["maxRanking"], "num", sort_key="max_ranking"),
            Column(labels["itemLists"]),
        ]

    def companions(self, entry: PazEntry) -> list[str]:
        folder = entry.internal_path.rsplit("/", 1)[0]
        return [f"{folder}/{STRINGTABLE_FILE}", TEXTURE_STRING_COMBINE_PATH]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        parsed = parse_solareoption_file(data)
        tiers = tier_records(parsed)
        kinds = load_handler_strings(self.lang, _LANG_DIR)["kinds"]
        hashes = ui_key_hashes(companions.get(STRINGTABLE_FILE), [GAME_SHEET, RESOURCE_SHEET])
        icon_keys = [t["icon_texture_key"] for t in tiers] + [f["emblem_texture_key"] for f in parsed.footprint_tiers]
        textures = parse_texture_regions(companions.get(TEXTURE_STRING_COMBINE), icon_keys)
        rank_tiers = [
            {
                **tier,
                "kind": RANK_KIND,
                "kind_name": kinds[RANK_KIND],
                "tier": tier["rank_tier_key"] & _TIER_MASK,
                # The key itself when LOC has no text for it.
                "name": ui_key_text(hashes, GAME_SHEET, tier["description_key"]) or tier["description_key"],
                # 0 is "no ranking limit"; None keeps those rows last in a sort.
                "max_ranking": tier["max_ranking"] or None,
                "item_list_texts": _item_lists_text(tier["item_lists"]),
                **icon_fields(textures, tier["icon_texture_key"]),
            }
            for tier in tiers
        ]
        return rank_tiers + [_footprint_record(tier, kinds, hashes, textures) for tier in parsed.footprint_tiers]

    def cells(self, record: dict) -> list[str]:
        icon = (
            sprite_icon_cell(record["icon_path"], record["icon_region"])
            if record["icon_path"]
            else e(record["icon_texture_key"])
        )
        lists = record["item_list_texts"]
        return [
            e(record["kind_name"]),
            _value_cell(record["game_mode"]),
            _value_cell(record["rank_group"]),
            _value_cell(record["tier"]),
            icon,
            e(record["name"]),
            _value_cell(record["min_rating"]),
            _value_cell(record["max_ranking"]),
            text_list_cell(lists, len(lists), _SEPARATOR) if lists else _EMPTY,
        ]
