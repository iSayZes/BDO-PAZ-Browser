"""`.rid` preview: one row per palette entry of a map, with its region or colour and its area on the map."""

from __future__ import annotations

import logging
from collections.abc import Mapping
from pathlib import Path

from bdo_models import PazEntry

from _bss.regioninfo.parser import FILE_NAME as REGIONINFO_FILE
from _common.html import Column, e
from _common.row_table import RowTableHandler
from _common.town import town_name
from _dbss.dyeingpalette.display import color_cell
from .parser import PALETTE_SUFFIX, RUNS_SUFFIX, MapPalette, parse_palette, parse_runs, pixel_counts
from .region_colors import REGIONINFO, region_colors

_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"


class MapPaletteHandler(RowTableHandler):
    file_name = "The map palette"
    lang_dir = _LANG_DIR

    def companions(self, entry: PazEntry) -> list[str]:
        return [entry.internal_path.removesuffix(PALETTE_SUFFIX) + RUNS_SUFFIX, REGIONINFO]

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["index"], "num", sort_key="palette_index"),
            Column(labels["color"], sort_key="color_hex"),
            Column(labels["regionKey"], "num", sort_key="region_key"),
            Column(labels["region"], sort_key="region"),
            Column(labels["pixels"], "num", sort_key="pixel_count"),
            Column(labels["area"], "num", sort_key="area_percent"),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        palette = parse_palette(data)
        counts = _pixel_counts(palette, companions)
        colors_by_region = region_colors(companions.get(REGIONINFO_FILE)) if palette.region_keys else {}
        records: list[dict] = []
        for index, value in enumerate(palette.region_keys or palette.colors):
            color = colors_by_region.get(value) if palette.region_keys else value
            pixels = counts[index] if counts else None
            records.append({
                "palette_index": index,
                "color_hex": None if color is None else f"#{color:06X}",
                "region_key": value if palette.region_keys else None,
                "region": (town_name(value) or None) if palette.region_keys else None,
                "pixel_count": pixels,
                "area_percent": None if pixels is None else 100 * pixels / (palette.width * palette.height),
            })
        return records

    def cells(self, record: dict) -> list[str]:
        area = record["area_percent"]
        return [
            e(record["palette_index"]),
            color_cell(record["color_hex"]),
            _cell(record["region_key"]),
            _cell(record["region"]),
            _cell(record["pixel_count"]),
            e(_EMPTY if area is None else f"{area:.3f}%"),
        ]


def _cell(value: object) -> str:
    return e(_EMPTY if value is None else value)


def _pixel_counts(palette: MapPalette, companions: Mapping[str, bytes]) -> list[int]:
    """Pixels per palette entry from the `.bkd` companion; empty without it or when it does not parse."""
    runs_data = next((data for name, data in companions.items() if name.endswith(RUNS_SUFFIX)), None)
    if runs_data is None:
        return []
    try:
        return pixel_counts(parse_runs(runs_data), palette)
    except ValueError:
        logging.warning("The .bkd of map %d could not be parsed", palette.map_index, exc_info=True)
        return []
