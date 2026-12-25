"""itemmesh.dbss preview handler: the model and materials of each item mesh.

The labels and every cell after the key are those of
`itemmeshstaticstatus.bss`, the newer form of the table. It has no Items
column: the meshes of an item are read from `itemenchant.dbss` on client 3387
and later only, and `itemmesh.dbss` is gone by then.
"""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _bss.itemmeshstaticstatus.handler import ItemMeshStaticStatusBssHandler, mesh_cells, mesh_columns
from _common.html import Column, e
from _common.offset_table import OffsetTableHandler, keyed_offset_handler
from _common.pabr_offset import parse_pabr_offset_rows
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, KEY_FIELD, parse_itemmesh_dbss_records


# Holds the labels of the offset table only.
_LANG_DIR = Path(__file__).parent / "lang"


def item_mesh_offset_handler() -> OffsetTableHandler:
    return keyed_offset_handler(_LANG_DIR, parse_pabr_offset_rows, KEY_FIELD, "meshKey")


class ItemMeshDbssHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = ItemMeshStaticStatusBssHandler.lang_dir

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [Column(labels["meshKey"], "num", sort_key=KEY_FIELD), *mesh_columns(labels)]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        # An empty effect file becomes None, which sorts last.
        return [
            {**record, "effect_file": record["effect_file"] or None} for record in parse_itemmesh_dbss_records(data)
        ]

    def cells(self, record: dict) -> list[str]:
        return [e(record[KEY_FIELD]), *mesh_cells(record)]
