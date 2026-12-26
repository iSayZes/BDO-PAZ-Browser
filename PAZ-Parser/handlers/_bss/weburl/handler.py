"""weburl.bss and weburlstaticstatusmanager.bss preview handler: one row per web address, with its insert points.

The URL column shows the text with the source sheet's placeholder, such as
`{userid}`, where the client fills in a value (weburl_bss.md, Insert Types).
"""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.html import Column, e
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, insert_name, parse_weburl_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"


def _inserts_text(inserts: list[dict]) -> str:
    """Each insert point as `offset: placeholder`, in file order."""
    return ", ".join(f"{insert['insert_offset']}: {insert_name(insert['insert_type'])}" for insert in inserts)


class WebUrlBssHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["position"], "num", sort_key="position"),
            Column(labels["url"], sort_key="url_template"),
            Column(labels["inserts"]),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return parse_weburl_records(data)

    def cells(self, record: dict) -> list[str]:
        return [
            e(record["position"]),
            e(record["url_template"] or _EMPTY),
            e(_inserts_text(record["inserts"]) or _EMPTY),
        ]
