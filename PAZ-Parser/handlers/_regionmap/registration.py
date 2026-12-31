"""Private handler package for the map bitmaps of `ui_texture/minimap/area/`."""
from __future__ import annotations

from bdo_preview import register_handler

from .palette_table import MapPaletteHandler
from .view import MapImageHandler


def register_regionmap_handlers() -> None:
    register_handler(".bkd", MapImageHandler())
    register_handler(".rid", MapPaletteHandler())
