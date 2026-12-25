"""familyworkoption.bss preview handler: every place a family character can be sent to work."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e
from _common.knowledge import knowledge_name
from _common.loc import loc_lookup
from _common.node import node_name
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, FamilyWorkOption, parse_familyworkoption


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"

# LOC type 139: `str_id1` is the work type, `str_id2` the place, `str_id3` is 12 on every text.
_LOC_FAMILY_WORK = 139
_LOC_GROUP = 12
# `str_id2` of a work type's own name, `str_id1` of the category names.
_WORK_TYPE_NAME = 255
_CATEGORY_NAMES = 255


def _loc_name(str_id1: int, str_id2: int) -> str:
    return loc_lookup(_LOC_FAMILY_WORK, str_id1, str_id2, _LOC_GROUP)


def _place_records(option: FamilyWorkOption) -> list[dict]:
    """The places, each with its work type and category."""
    work_types = {work["work_type"]: work for work in option.work_types}
    categories = {work_type: category for category in option.categories for work_type in category["work_types"]}
    records = []
    for place in option.places:
        work_type = place["work_type"]
        work, category = work_types.get(work_type, {}), categories.get(work_type, {})
        category_id = category.get("category")
        records.append(
            {
                **place,
                **{key: value for key, value in work.items() if key != "work_type"},
                "category": category_id,
                "category_name": (_loc_name(_CATEGORY_NAMES, category_id) if category_id is not None else "")
                or category.get("category_name_kr", ""),
                "work_type_name": _loc_name(work_type, _WORK_TYPE_NAME) or work.get("work_type_name_kr", ""),
                "place_name": _loc_name(work_type, place["place_index"]) or place["place_name_kr"],
                "knowledge_name": knowledge_name(place["knowledge_id"]),
                "storage_node_id": place["storage_node_key"] or None,
                "storage_node_name": node_name(place["storage_node_key"]) if place["storage_node_key"] else "",
                "position_count": len(place["positions"]),
                "unknown_options": option.options,
            }
        )
    return records


class FamilyWorkOptionHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["workTypeId"], "num", sort_key="work_type"),
            Column(labels["category"], sort_key="category_name"),
            Column(labels["workType"], sort_key="work_type_name"),
            Column(labels["placeId"], "num", sort_key="place_index"),
            Column(labels["place"], sort_key="place_name"),
            Column(labels["knowledgeId"], "num", sort_key="knowledge_id"),
            Column(labels["knowledge"], sort_key="knowledge_name"),
            Column(labels["storageNodeId"], "num", sort_key="storage_node_id"),
            Column(labels["storageNode"], sort_key="storage_node_name"),
            Column(labels["positions"], "num", sort_key="position_count"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return _place_records(parse_familyworkoption(data))

    def cells(self, record: dict) -> list[str]:
        return [
            e(record["work_type"]),
            e(record["category_name"]) or _EMPTY,
            e(record["work_type_name"]),
            e(record["place_index"]),
            e(record["place_name"]),
            e(record["knowledge_id"]),
            e(record["knowledge_name"]) or _EMPTY,
            e(record["storage_node_id"] or _EMPTY),
            e(record["storage_node_name"]) or _EMPTY,
            e(record["position_count"]),
        ]
