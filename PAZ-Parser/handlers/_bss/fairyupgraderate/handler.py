from __future__ import annotations

from pathlib import Path

from bdo_models import PazEntry
from bdo_preview import PreviewHandler

from _common.fairy import upgrade_step_label
from _common.html import Column, e, icon_cell, sort_keys, table
from _common.icon_index import IconKind, icon_path
from _common.lang import handler_text, load_handler_strings
from _common.item_key import item_name_tagged
from _common.pa_text import pa_cell, pa_fields
from .parser import parse_fairyupgraderate_records


_LANG_DIR = Path(__file__).parent / "lang"

_CHANCE_DECIMALS = 4
_NO_VALUE = "-"


def _percent_text(percent: float | None) -> str:
    return _NO_VALUE if percent is None else f"{round(percent, _CHANCE_DECIMALS):g}%"


def _count_text(count: int | None) -> str:
    return _NO_VALUE if count is None else f"{count:,}"


def _cells(record: dict) -> list[str]:
    item_id = _NO_VALUE if record["item_id"] is None else record["item_id"]
    return [
        e(record["step"]),
        e(record["upgrade"] or record["step"]),
        icon_cell(record["icon_path"]),
        pa_cell(record, "item_name") if record["item_name"] else e(item_id),
        e(item_id),
        e(_percent_text(record["chance_pct"])),
        e(_count_text(record["rate_ppm"])),
        e(_count_text(record["items_for_max"])),
    ]


class FairyUpgradeRateBssHandler(PreviewHandler):
    def _columns(self) -> list[Column]:
        cols = load_handler_strings(self.lang, _LANG_DIR)["columns"]
        return [
            Column(cols["step"], "num", sort_key="step"),
            Column(cols["upgrade"], sort_key="upgrade"),
            Column(cols["icon"], sort_key="icon_path"),
            Column(cols["item"], sort_key="item_name"),
            Column(cols["itemId"], "num", sort_key="item_id"),
            Column(cols["chancePerItem"], "num", sort_key="chance_pct"),
            Column(cols["ratePpm"], "num", sort_key="rate_ppm"),
            Column(cols["itemsForMax"], "num", sort_key="items_for_max"),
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

        for record in parse_fairyupgraderate_records(data):
            row = dict(record)
            item_id = row["item_id"]
            row["upgrade"] = upgrade_step_label(row["step"])
            # Client 683 stores one rate per grade and no items.
            row.update(pa_fields("item_name", item_name_tagged(item_id) if item_id is not None else ""))
            row["icon_path"] = icon_path(IconKind.ITEM, item_id) if item_id is not None else ""
            records.append(row)

        return records

    def render_records_page(
        self,
        records: list[dict],
        page: int,
        page_size: int,
    ) -> str:
        start = page * page_size
        slice_ = records[start : start + page_size]
        steps = len({record["step"] for record in records})
        meta = handler_text(self.lang, _LANG_DIR, "meta.count", count=len(records), steps=steps)

        localized = sum(1 for record in records if record.get("item_name"))
        if localized:
            meta += handler_text(self.lang, _LANG_DIR, "meta.localized", localized=localized)

        rows = [_cells(record) for record in slice_]
        return table(meta, self._columns(), rows)
