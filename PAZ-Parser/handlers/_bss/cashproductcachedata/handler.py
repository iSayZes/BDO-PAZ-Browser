"""cashproductcachedata.bss preview handler: one row per Pearl Shop product."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.class_type import classes_label
from _common.enum_name import enum_name
from _common.html import Column, e, flag_cell, record_link
from _common.item_key import item_key_list_cell, item_key_text
from _common.lang import load_handler_strings
from _common.pa_text import strip_pa_tags
from _common.row_table import RowTableHandler
from _dbss.cashproduct.text import product_texts
from _dbss.cashproductcategory.text import PRICE_TYPE_NAMES, category_path_text
from .parser import FILE_NAME, KEY_FIELD, NO_CATEGORY, parse_cashproductcachedata_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
_LINK_CLASS = "record-link"
CASH_PRODUCT_PATH = "gamecommondata/binary/cashproduct.dbss"
_PRODUCT_FIELD = "product_id"


def _category_text(category: dict) -> str:
    """The category path's LOC names, `Costumes(Outfits)`; '' for no path or a missing name."""
    if category["main"] == NO_CATEGORY:
        return ""
    middle = None if category["middle"] == NO_CATEGORY else category["middle"]
    small = None if middle is None or category["small"] == NO_CATEGORY else category["small"]
    return category_path_text(category["main"], middle, small)


def _item_text(item_key: int) -> str:
    """The first item's name; '' for none."""
    return item_key_text(item_key) if item_key else ""


class CashProductCacheDataHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["productNo"], "num", sort_key=KEY_FIELD),
            Column(labels["name"], sort_key="name"),
            Column(labels["category"], sort_key="category_text"),
            Column(labels["priceType"], sort_key="price_type_name"),
            Column(labels["price"], "num", sort_key="price"),
            Column(labels["productTag"], "num", sort_key="product_tag"),
            Column(labels["mainProduct"], sort_key="is_main_product"),
            Column(labels["displayOrder"], "num", sort_key="display_order"),
            Column(labels["offerGroup"], "num", sort_key="offer_group"),
            Column(labels["itemCount"], "num", sort_key="product_item_count"),
            Column(labels["firstItem"], sort_key="item_text"),
            Column(labels["classes"], sort_key="classes_text"),
            Column(labels["buyCondition"], sort_key="buy_condition"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        names = {
            product_no: " ".join(strip_pa_tags(text.name).split())
            for product_no, text in product_texts().items()
        }
        all_classes = load_handler_strings(self.lang, _LANG_DIR)["allClasses"]
        return [
            {
                **record,
                "name": names.get(record[KEY_FIELD], ""),
                "category_text": _category_text(record["coupon_category"]),
                "price_type_name": enum_name(PRICE_TYPE_NAMES, record["price_type"]),
                "item_text": _item_text(record["product_item_key0"]),
                "classes_text": classes_label(record["class_mask"], all_classes) if record["class_mask"] else "",
            }
            for record in parse_cashproductcachedata_records(data)
        ]

    def cells(self, record: dict) -> list[str]:
        item_key = record["product_item_key0"]
        return [
            record_link(str(record[KEY_FIELD]), CASH_PRODUCT_PATH, _PRODUCT_FIELD, record[KEY_FIELD], _LINK_CLASS),
            e(record["name"]) if record["name"] else _EMPTY,
            e(record["category_text"]) if record["category_text"] else _EMPTY,
            e(record["price_type_name"]),
            e(f"{record['price']:,}"),
            e(record["product_tag"]) if record["product_tag"] else _EMPTY,
            flag_cell(bool(record["is_main_product"])),
            e(record["display_order"]),
            e(record["offer_group"]) if record["offer_group"] else _EMPTY,
            e(record["product_item_count"]),
            item_key_list_cell([item_key], 1) if item_key else _EMPTY,
            e(record["classes_text"]) if record["classes_text"] else _EMPTY,
            e(record["buy_condition"]) if record["buy_condition"] else _EMPTY,
        ]
