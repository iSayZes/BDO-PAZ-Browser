"""cashproduct.dbss parsed preview handler: one row per Pearl Shop product."""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

from bdo_models import PazEntry
from bdo_preview import PreviewHandler

from _common.class_type import classes_label
from _common.enum_name import enum_name
from _common.html import (
    Column,
    e,
    flag_cell,
    hidden_slice,
    html_list_cell,
    icon_cell,
    icon_html_label_cell,
    sort_keys,
    table,
)
from _common.icon_index import IconKind, icon_path
from _common.inline_text import decode_inline_text
from _common.item_key import item_count_text, item_key_icon_path, item_key_text_tagged, item_name_tagged
from _common.lang import handler_text, load_handler_strings
from _common.loc import resolve_text_binds
from _common.offset_table import OffsetColumn, OffsetTableHandler, offset_column, size_column
from _common.pa_text import pa_cell, pa_fields, pa_html, pa_line_cell
from _common.ui_texture import ui_texture_path
from _dbss.cashproductcategory.text import PRICE_TYPE_NAMES, product_category_text
from .parser import (
    KEY_FIELD,
    parse_cashproduct_records,
    parse_cashproductoffset_records,
)
from .text import ProductText, product_texts


_LANG_DIR = Path(__file__).parent / "lang"
_OFFSET_FILE = "cashproductoffset.dbss"

_EMPTY = "-"
# Items of a product a Contents cell names before it counts the rest.
_SHOWN_ITEMS = 3
# Label keys of `CppEnums.CashPurchaseLimitType` and of the reset types. The
# other values (no limit, no reset) show a dash.
_LIMIT_KEYS = {1: "atCharacter", 2: "atAccount"}
_RESET_KEYS = {1: "day", 2: "week", 3: "month"}


def cash_product_offset_handler() -> OffsetTableHandler:
    return OffsetTableHandler(
        _LANG_DIR,
        [
            OffsetColumn(KEY_FIELD, "productId"),
            offset_column("data_offset", "dataOffset"),
            size_column("data_size", "dataSize"),
        ],
        parse_cashproductoffset_records,
    )


def _contents(record: dict) -> list[tuple[int, int]]:
    """Each item the product grants with its count. Empty when the layout holds no counts."""
    return [(key, count) for key, count in zip(record["product_item_key"], record["stack_count"] or ()) if key]


def _contents_cell(items: Sequence[tuple[int, int]]) -> str:
    """The first items with icon, name and count, and a count of the rest that names them on hover."""
    if not items:
        return _EMPTY
    shown = [
        icon_html_label_cell(item_key_icon_path(key), f"{pa_html(item_key_text_tagged(key))} x{count:,}")
        for key, count in items[:_SHOWN_ITEMS]
    ]
    hidden = [item_count_text(key, count) for key, count in hidden_slice(items, _SHOWN_ITEMS)]
    return html_list_cell(shown, len(items) - len(shown), hidden)


def _value_cell(value: object) -> str:
    return e(value) if value else _EMPTY


class CashProductHandler(PreviewHandler):
    def _columns(self) -> list[Column]:
        cols = load_handler_strings(self.lang, _LANG_DIR)["columns"]
        return [
            Column(cols["productId"], "num", sort_key=KEY_FIELD),
            Column(cols["icon"], sort_key="icon_path"),
            Column(cols["product"], sort_key="product"),
            Column(cols["category"], sort_key="category_text"),
            Column(cols["priceType"], sort_key="price_type_name"),
            Column(cols["price"], "num", sort_key="price"),
            Column(cols["discount"], "num", sort_key="display_percent"),
            Column(cols["itemId"], "num", sort_key="item_id"),
            Column(cols["item"], sort_key="item_name"),
            Column(cols["contents"]),
            Column(cols["classes"], sort_key="classes_text"),
            Column(cols["purchaseLimit"], "num", sort_key="purchase_count_limit"),
            Column(cols["limitPer"], sort_key="purchase_subject_name"),
            Column(cols["reset"], sort_key="reset_type_name"),
            Column(cols["displayed"], sort_key="is_mall_display"),
            Column(cols["offerGroup"], "num", sort_key="offer_group"),
            Column(cols["buyCondition"], sort_key="buy_condition"),
            Column(cols["description"], sort_key="description"),
        ]

    def sortable_fields(self) -> tuple[str, ...]:
        return sort_keys(self._columns())

    def companions(self, entry: PazEntry) -> list[str]:
        folder = entry.internal_path.rsplit("/", 1)[0]
        if folder == entry.internal_path:
            return [_OFFSET_FILE]
        return [f"{folder}/{_OFFSET_FILE}"]

    def get_records(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
    ) -> list[dict]:
        offset_raw = companions.get(_OFFSET_FILE)
        if offset_raw is None:
            raise ValueError(f"{_OFFSET_FILE} companion not found.")

        texts = product_texts()
        labels = load_handler_strings(self.lang, _LANG_DIR)
        return [
            {**record, **_text_fields(record, texts.get(record[KEY_FIELD])), **_shown_fields(record, labels)}
            for record in parse_cashproduct_records(data, offset_raw)
        ]

    def render_records_page(
        self,
        records: list[dict],
        page: int,
        page_size: int,
    ) -> str:
        start = page * page_size
        linked = sum(1 for record in records if record["item_id"])
        meta = handler_text(self.lang, _LANG_DIR, "meta.count", count=len(records), linked=linked)
        return table(meta, self._columns(), [_cells(record) for record in records[start : start + page_size]])


def _text_fields(record: dict, text: ProductText | None) -> dict:
    """The name and description in the user's language. The block's Korean text stands in without LOC."""
    name = text.name if text else ""
    description = text.description if text else ""
    return {
        **pa_fields("product", name or resolve_text_binds(record["name_kr"])),
        **pa_fields("description", description or resolve_text_binds(decode_inline_text(record["product_desc_kr"] or ""))),
    }


def _shown_fields(record: dict, labels: Mapping[str, Any]) -> dict:
    """What the columns show and sort by. None renders a dash and sorts last."""
    item_id = next(iter(record["product_item_key"]), 0) or None
    category = record["coupon_category"]
    price_type = record["price_type"]
    class_mask = record["class_mask"]
    return {
        "product_icon_path": ui_texture_path(record["package_icon"]),
        "item_id": item_id,
        # The item's own icon, not the shop tile the product stores.
        "icon_path": icon_path(IconKind.ITEM, item_id) if item_id else "",
        **pa_fields("item_name", item_name_tagged(item_id) if item_id else ""),
        "category_text": product_category_text(category) if category else "",
        "price_type_name": "" if price_type is None else enum_name(PRICE_TYPE_NAMES, price_type),
        "display_percent": record["display_percent"] or None,
        "classes_text": classes_label(class_mask, labels["allClasses"]) if class_mask else "",
        "purchase_count_limit": record["purchase_count_limit"] or None,
        "purchase_subject_name": labels["limitTypes"].get(_LIMIT_KEYS.get(record["purchase_subject"], ""), ""),
        "reset_type_name": labels["resetTypes"].get(_RESET_KEYS.get(record["reset_type"], ""), ""),
        "offer_group": record["offer_group"] or None,
    }


def _cells(record: dict) -> list[str]:
    price, percent, displayed = record["price"], record["display_percent"], record["is_mall_display"]
    return [
        e(record[KEY_FIELD]),
        icon_cell(record["icon_path"]) if record["icon_path"] else _EMPTY,
        pa_cell(record, "product"),
        _value_cell(record["category_text"]),
        _value_cell(record["price_type_name"]),
        _EMPTY if price is None else e(f"{price:,}"),
        e(f"{percent}%") if percent else _EMPTY,
        _value_cell(record["item_id"]),
        pa_cell(record, "item_name"),
        _contents_cell(_contents(record)),
        _value_cell(record["classes_text"]),
        _value_cell(record["purchase_count_limit"]),
        _value_cell(record["purchase_subject_name"]),
        _value_cell(record["reset_type_name"]),
        _EMPTY if displayed is None else flag_cell(bool(displayed)),
        _value_cell(record["offer_group"]),
        _value_cell(record["buy_condition"]),
        pa_line_cell(record, "description"),
    ]
