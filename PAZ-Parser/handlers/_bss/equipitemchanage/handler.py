"""equipitemchanage.bss preview handler: one row per season gear conversion."""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e
from _common.item_key import item_key_list_cell, item_key_text, split_item_key
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, parse_equipitemchanage_records


_LANG_DIR = Path(__file__).parent / "lang"
_ONE_ITEM = 1
# Each item key field and the record field that holds its name.
_ITEM_FIELDS = (
    ("from_item_key", "from_item_name"),
    ("to_item_key", "to_item_name"),
)


def _change_record(row: dict) -> dict:
    from_item_id, _ = split_item_key(row["from_item_key"])
    return {
        **row,
        "from_item_id": from_item_id,
        **{name: item_key_text(row[key]) for key, name in _ITEM_FIELDS},
    }


class EquipItemChanageBssHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["itemId"], "num", sort_key="from_item_id"),
            Column(labels["fromItem"], sort_key="from_item_name"),
            Column(labels["toItem"], sort_key="to_item_name"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return [_change_record(row) for row in parse_equipitemchanage_records(data)]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record["from_item_id"]),
            *(item_key_list_cell([record[key]], _ONE_ITEM) for key, _ in _ITEM_FIELDS),
        ]
