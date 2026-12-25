"""workertradeeventnode.bss preview handler: the trade events of each node, with their texts."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from bdo_models import PazEntry

from _bss.workertradeevent.parser import FILE_NAME as EVENT_FILE, event_descriptions
from _common.html import Column, e, html_list_cell
from _common.node import full_node_name
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, KEY_FIELD, parse_workertradeeventnode_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"


class WorkerTradeEventNodeBssHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def companions(self, entry: PazEntry) -> list[str]:
        folder = entry.internal_path.rsplit("/", 1)[0]
        return [f"{folder}/{EVENT_FILE}"]

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["nodeKey"], "num", sort_key=KEY_FIELD),
            Column(labels["node"], sort_key="node_name"),
            # A list column: it would only sort by its string form.
            Column(labels["events"]),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        descriptions = event_descriptions(companions.get(EVENT_FILE))
        return [
            {
                **record,
                "node_name": full_node_name(record[KEY_FIELD]),
                "events": [f"{key} {descriptions.get(key, '')}".strip() for key in record["event_keys"]],
            }
            for record in parse_workertradeeventnode_records(data)
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record[KEY_FIELD]),
            e(record["node_name"] or _EMPTY),
            html_list_cell([e(event) for event in record["events"]], separator="<br>") or _EMPTY,
        ]
