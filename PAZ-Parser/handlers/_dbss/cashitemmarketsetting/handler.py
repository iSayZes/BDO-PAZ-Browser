"""cashitemmarketsetting.dbss preview handler: the Central Market price settings of each Pearl Shop item."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from bdo_models import PazEntry

from _common.html import Column, e, icon_cell
from _common.icon_index import IconKind, icon_path
from _common.item_key import item_name_tagged
from _common.offset_table import OffsetTableHandler, keyed_offset_handler
from _common.pa_text import pa_cell, pa_fields
from _common.row_table import RowTableHandler
from .parser import (
    FILE_NAME,
    KEY_FIELD,
    OFFSET_FILE,
    parse_cashitemmarketsetting_records,
    parse_cashitemmarketsettingoffset_rows,
)


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"


def cash_item_market_setting_offset_handler() -> OffsetTableHandler:
    return keyed_offset_handler(_LANG_DIR, parse_cashitemmarketsettingoffset_rows, KEY_FIELD, "itemId")


def _number(value: int) -> str:
    return e(f"{value:,}")


def _item_fields(item_id: int | None) -> dict[str, str]:
    """The name and icon of an item, both '' for a row whose item is not known."""
    if item_id is None:
        return {**pa_fields("item_name", ""), "icon_path": ""}
    return {**pa_fields("item_name", item_name_tagged(item_id)), "icon_path": icon_path(IconKind.ITEM, item_id)}


def _item_id_cell(item_id: int | None) -> str:
    return _EMPTY if item_id is None else e(item_id)


class CashItemMarketSettingHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def companions(self, entry: PazEntry) -> list[str]:
        """The index, which names the items on clients 1250 to 1341."""
        folder = entry.internal_path.rsplit("/", 1)[0]
        return [f"{folder}/{OFFSET_FILE}"]

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["itemId"], "num", sort_key=KEY_FIELD),
            Column(labels["icon"], sort_key="icon_path"),
            Column(labels["item"], sort_key="item_name"),
            Column(labels["basePrice"], "num", sort_key="base_price_for_item_market"),
            Column(labels["maxestPercent"], "num", sort_key="maxest_percent_for_item_market"),
            Column(labels["minestPercent"], "num", sort_key="minest_percent_for_item_market"),
            Column(labels["maxRegisterCount"], "num", sort_key="max_register_count_for_item_market"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return [
            {**record, **_item_fields(record[KEY_FIELD])}
            for record in parse_cashitemmarketsetting_records(data, companions.get(OFFSET_FILE))
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            _item_id_cell(record[KEY_FIELD]),
            icon_cell(record["icon_path"]),
            pa_cell(record, "item_name") if record["item_name"] else _item_id_cell(record[KEY_FIELD]),
            _number(record["base_price_for_item_market"]),
            _number(record["maxest_percent_for_item_market"]),
            _number(record["minest_percent_for_item_market"]),
            e(record["max_register_count_for_item_market"]),
        ]
