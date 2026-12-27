"""growthpasspointshop.dbss preview handler: the items of the Growth Pass point shop, none on the live client."""
from __future__ import annotations

from pathlib import Path

from bdo_models import PazEntry
from bdo_preview import PreviewHandler

from _common.html import Column, e, sort_keys, table
from _common.item_key import item_key_list_cell, item_key_text
from _common.lang import handler_text, load_handler_strings
from _common.offset_table import OffsetColumn, OffsetTableHandler, offset_column, offset_records, size_column
from _common.pabr_offset import parse_bare_u32_offset_rows
from .parser import parse_growthpasspointshop_records


_LANG_DIR = Path(__file__).parent / "lang"
_ONE_ITEM = 1


def growth_pass_point_shop_offset_handler() -> OffsetTableHandler:
    return OffsetTableHandler(
        _LANG_DIR,
        [
            OffsetColumn("key", "key"),
            offset_column("offset", "dataOffset"),
            size_column("size", "size"),
        ],
        offset_records(parse_bare_u32_offset_rows, "key"),
    )


class GrowthPassPointShopHandler(PreviewHandler):
    def _columns(self) -> list[Column]:
        cols = load_handler_strings(self.lang, _LANG_DIR)["columns"]
        return [
            Column(cols["key"], "num", sort_key="key"),
            Column(cols["item"], sort_key="item_text"),
            Column(cols["itemCount"], "num", sort_key="item_count"),
            Column(cols["itemPrice"], "num", sort_key="item_price"),
            Column(cols["purchaseLimit"], "num", sort_key="family_purchase_count_limit"),
        ]

    def sortable_fields(self) -> tuple[str, ...]:
        return sort_keys(self._columns())

    def get_records(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
    ) -> list[dict]:
        return [
            {**record, "item_text": item_key_text(record["item_key"])}
            for record in parse_growthpasspointshop_records(data)
        ]

    def render_records_page(
        self,
        records: list[dict],
        page: int,
        page_size: int,
    ) -> str:
        start = page * page_size
        rows = [
            [
                e(r["key"]),
                item_key_list_cell([r["item_key"]], _ONE_ITEM),
                e(f"{r['item_count']:,}"),
                e(f"{r['item_price']:,}"),
                e(f"{r['family_purchase_count_limit']:,}"),
            ]
            for r in records[start : start + page_size]
        ]
        meta = handler_text(self.lang, _LANG_DIR, "meta.count", count=len(records))
        return table(meta, self._columns(), rows)
