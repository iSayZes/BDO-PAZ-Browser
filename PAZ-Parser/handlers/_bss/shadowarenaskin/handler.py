"""shadowarenaskin.bss preview handler: the Shadow Arena skins with their class, icon and meshes."""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from _common.class_type import class_name
from _common.html import Column, e, html_list_cell, icon_cell
from _common.row_table import RowTableHandler
from _common.ui_texture import ui_texture_path
from .parser import FILE_NAME, parse_shadowarenaskin_records


_EMPTY = "-"
_LIST_SEPARATOR = ", "


def _mesh_text(mesh: dict) -> str:
    """`46766: 14, 15, 16`: a mesh key and its equipment slots."""
    return f'{mesh["mesh_key"]}: {_LIST_SEPARATOR.join(map(str, mesh["equip_slots"]))}'


class ShadowArenaSkinBssHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = Path(__file__).parent / "lang"

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["skinIndex"], "num", sort_key="skin_index"),
            Column(labels["skinName"], sort_key="skin_name_kr"),
            Column(labels["skinStory"], sort_key="skin_story_kr"),
            Column(labels["class"], sort_key="class_name"),
            Column(labels["skinType"], "num", sort_key="skin_type"),
            Column(labels["image"], sort_key="skin_image_path_1"),
            Column(labels["meshes"], sort_key="meshes_text"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return [
            {
                **record,
                "class_name": class_name(record["class_type"]),
                "meshes_text": " | ".join(map(_mesh_text, record["meshes"])),
            }
            for record in parse_shadowarenaskin_records(data)
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record["skin_index"]),
            e(record.get("skin_name_kr") or _EMPTY),
            e(record.get("skin_story_kr") or _EMPTY),
            e(record["class_name"]),
            e(record.get("skin_type", _EMPTY)),
            icon_cell(ui_texture_path(record.get("skin_image_path_1", ""))),
            html_list_cell([e(_mesh_text(mesh)) for mesh in record["meshes"]]) or _EMPTY,
        ]
