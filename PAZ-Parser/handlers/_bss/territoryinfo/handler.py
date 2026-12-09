"""World territories BSS handler."""
from __future__ import annotations

from pathlib import Path

from bdo_models import PazEntry
from bdo_preview import PreviewHandler

from _common.html import Column, e, flag_cell, icon_cell, sort_keys, table
from _common.item_key import item_key_list_cell, item_name
from _common.lang import handler_text, load_handler_strings
from _common.territory import nation_name, territory_name
from .parser import POSITION_FIELDS, parse_territoryinfo_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
# Column label key per shown position field, in file order; the plunder war
# positions of the older layouts have no column.
_POSITION_LABELS = dict(zip(POSITION_FIELDS, ("occupyingTent", "militiaAttack", "militiaDefense")))
_BOOTY_PREVIEW_ITEMS = 2
_LORD_FLAG = "is_lord_territory_only"


def _position_text(position: list[float]) -> str:
    """Whole-number `x, y, z`, or "" for the all-zero "no position" value."""
    if not any(position):
        return ""
    return ", ".join(str(round(axis)) for axis in position)


def _items_text(item_ids: list[int]) -> str:
    """The item names joined, for sorting; an ID stands in for a missing name."""
    return ", ".join(item_name(item_id) or str(item_id) for item_id in item_ids)


def _has_lord_flag(records: list[dict]) -> bool:
    """False for rows of Layout 10, which store no `is_lord_territory_only`."""
    return any(_LORD_FLAG in record for record in records)


class TerritoryInfoBssHandler(PreviewHandler):
    def _columns(self, has_lord_flag: bool = True) -> list[Column]:
        """The table columns; the Lord Territory column only for a layout that stores the flag."""
        cols = load_handler_strings(self.lang, _LANG_DIR)["columns"]
        lord = [Column(cols["lordTerritory"], sort_key=_LORD_FLAG)] if has_lord_flag else []
        return [
            Column(cols["key"], "num", sort_key="territory_key"),
            Column(cols["icon"], sort_key="icon_small_path"),
            Column(cols["territory"], sort_key="name"),
            Column(cols["nation"], sort_key="nation"),
            *lord,
            Column(cols["kingTerritory"], sort_key="is_king_territory_only"),
            Column(cols["booty"], sort_key="booty"),
            # Position columns: an x, y, z list would only sort by its string form.
            *(Column(cols[label]) for label in _POSITION_LABELS.values()),
        ]

    def sortable_fields(self) -> tuple[str, ...]:
        return sort_keys(self._columns())

    def get_records(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
    ) -> list[dict]:
        records: list[dict] = []
        for record in parse_territoryinfo_records(data):
            key = record["territory_key"]
            records.append({
                **record,
                "name": territory_name(key) or record["name_kr"],
                "nation": nation_name(key) or record["nation_kr"],
                "booty": _items_text(record["booty_item_ids"]),
            })
        return records

    def render_records_page(
        self,
        records: list[dict],
        page: int,
        page_size: int,
    ) -> str:
        start = page * page_size
        slice_ = records[start : start + page_size]
        meta = handler_text(self.lang, _LANG_DIR, "meta.count", count=len(records))
        has_lord_flag = _has_lord_flag(slice_)
        rows = [
            [
                e(r["territory_key"]),
                icon_cell(r["icon_small_path"]) if r["icon_small_path"] else _EMPTY,
                e(r["name"] or _EMPTY),
                e(r["nation"] or _EMPTY),
                *([flag_cell(r[_LORD_FLAG])] if has_lord_flag else []),
                flag_cell(r["is_king_territory_only"]),
                item_key_list_cell(r["booty_item_ids"], _BOOTY_PREVIEW_ITEMS) or _EMPTY,
                # Layout 1 stores only the occupying tent position.
                *(e(_position_text(r.get(field, [])) or _EMPTY) for field in _POSITION_LABELS),
            ]
            for r in slice_
        ]
        return table(meta, self._columns(has_lord_flag), rows)
