"""swapcharactersequence.bss preview handler: the two swap scenes of each class."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.class_type import class_name
from _common.html import Column, e
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, parse_swapcharactersequence


_LANG_DIR = Path(__file__).parent / "lang"


class SwapCharacterSequenceHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["classId"], "num", sort_key="class_type"),
            Column(labels["class"], sort_key="class_name"),
            Column(labels["from"], sort_key="from_sequence"),
            Column(labels["to"], sort_key="to_sequence"),
            Column(labels["prepare"], sort_key="prepare_sequence"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return [{**record, "class_name": class_name(record["class_type"])} for record in parse_swapcharactersequence(data)]

    def cells(self, record: dict) -> list[str]:
        fields = ("class_type", "class_name", "from_sequence", "to_sequence", "prepare_sequence")
        return [e(record[field]) for field in fields]
