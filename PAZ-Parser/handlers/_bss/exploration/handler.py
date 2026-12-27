from __future__ import annotations

from pathlib import Path

from bdo_models import PazEntry
from bdo_preview import PreviewHandler

from _common.character import character_name
from _common.contents_group import NO_CONTENTS_GROUP, contents_group_key, contents_groups_text
from _common.enum_name import enum_name
from _common.html import Column, e, flag_cell, sort_keys, table, text_list_cell
from _common.knowledge import knowledge_name
from _common.lang import handler_text, load_handler_strings
from _common.node import node_name
from _common.town import town_name
from _bwp.waypoint.worldmap import worldmap_companion, worldmap_links
from .connections import connection_fields
from .parser import NODE_KIND_NAMES, parse_exploration_records


_LANG_DIR = Path(__file__).parent / "lang"
_LIST_PREVIEW_ITEMS = 6
_EMPTY = "-"


def _character(character_id: int) -> str:
    """ID with its LOC name, or "" when the field is 0."""
    if not character_id:
        return ""
    return f"{character_id} {character_name(character_id)}".strip()


def _region(region_key: int) -> str:
    """Region key with its LOC name, or "" when the field is 0."""
    if not region_key:
        return ""
    return f"{region_key} {town_name(region_key)}".strip()


def _contents_groups(group_hashes: list[int]) -> str:
    """The contents group keys, or "" for a node in no group."""
    if all(contents_group_key(group_hash) == NO_CONTENTS_GROUP for group_hash in group_hashes):
        return ""
    return contents_groups_text(group_hashes)


def _knowledge_names(knowledge_ids: list[int]) -> list[str]:
    """LOC type 34 card name per ID, or the bare ID when it has none."""
    return [knowledge_name(key) or str(key) for key in knowledge_ids]


class ExplorationBssHandler(PreviewHandler):
    def _columns(self) -> list[Column]:
        cols = load_handler_strings(self.lang, _LANG_DIR)["columns"]
        return [
            Column(cols["nodeKey"], "num", sort_key="node_key"),
            Column(cols["nodeName"], sort_key="node_name"),
            Column(cols["kind"], sort_key="kind"),
            Column(cols["mainSub"], sort_key="main_sub"),
            Column(cols["contribution"], "num", sort_key="contribution"),
            Column(cols["autoDiscovery"], sort_key="is_auto_discovery"),
            Column(cols["nodeWarRegion"], sort_key="node_war_region"),
            Column(cols["manager"], sort_key="manager"),
            Column(cols["representative"], sort_key="representative"),
            Column(cols["radius"], "num", sort_key="radius"),
            Column(cols["knowledge"], "num", sort_key="knowledge_count"),
            Column(cols["knowledgeEntries"]),
            Column(cols["contentsGroups"], sort_key="contents_groups"),
            Column(cols["connections"], "num", sort_key="connection_count"),
            Column(cols["connectedNodes"]),
        ]

    def sortable_fields(self) -> tuple[str, ...]:
        return sort_keys(self._columns())

    def companions(self, entry: PazEntry) -> list[str]:
        return [worldmap_companion(entry)]

    def get_records(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
    ) -> list[dict]:
        strings = load_handler_strings(self.lang, _LANG_DIR)["values"]
        main, sub = strings["main"], strings["sub"]

        records: list[dict] = []
        for record in parse_exploration_records(data):
            knowledge_names = _knowledge_names(record["knowledge_ids"])
            records.append({
                **record,
                # LOC type 29 is the display name; the Korean source name
                # stands in when LOC is not loaded or has no entry.
                "node_name": node_name(record["node_key"]) or record["name_kr"],
                "kind": enum_name(NODE_KIND_NAMES, record["node_kind"]),
                "main_sub": sub if record["is_sub_node"] else main,
                "node_war_region": _region(record["minor_siege_region_key"]) or None,
                # Empty sorts last and exports as an empty cell.
                "manager": _character(record["manager_id"]) or None,
                "representative": _character(record["representative_id"]) or None,
                "knowledge_count": len(record["knowledge_ids"]),
                "knowledge_names": knowledge_names,
                "contents_groups": _contents_groups(record["contents_group_hashes"]) or None,
                # Full list as text, so tab search and CSV export see every name.
                "knowledge_text": ", ".join(knowledge_names),
            })

        # Links name their nodes the way the Node Name column does.
        links = worldmap_links(companions)
        node_names = {record["node_key"]: record["node_name"] for record in records}
        return [
            {**record, **connection_fields(record["node_key"], links, node_names)}
            for record in records
        ]

    def render_records_page(
        self,
        records: list[dict],
        page: int,
        page_size: int,
    ) -> str:
        start = page * page_size
        slice_ = records[start : start + page_size]
        meta = handler_text(self.lang, _LANG_DIR, "meta.count", count=len(records))

        rows = [
            [
                e(record["node_key"]),
                e(record["node_name"] or _EMPTY),
                e(record["kind"]),
                e(record["main_sub"]),
                e(record["contribution"]),
                flag_cell(bool(record["is_auto_discovery"])),
                e(record["node_war_region"] or _EMPTY),
                e(record["manager"] or _EMPTY),
                e(record["representative"] or _EMPTY),
                e(f"{record['radius']:.2f}"),
                e(record["knowledge_count"]),
                text_list_cell(record["knowledge_names"], _LIST_PREVIEW_ITEMS) or _EMPTY,
                e(record["contents_groups"] or _EMPTY),
                e(record["connection_count"]),
                text_list_cell(record["connection_names"], _LIST_PREVIEW_ITEMS) or _EMPTY,
            ]
            for record in slice_
        ]

        return table(meta, self._columns(), rows)
