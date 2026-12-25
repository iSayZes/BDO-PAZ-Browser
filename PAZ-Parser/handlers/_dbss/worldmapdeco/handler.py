"""worldmapdeco.dbss preview handler: the table of worldmapdecostaticstatusmanager.bss in its older form."""
from __future__ import annotations

from pathlib import Path

from _bss.worldmapdecostaticstatusmanager.handler import WorldmapDecoBssHandler
from _bss.worldmapdecostaticstatusmanager.parser import KEY_FIELD
from _common.offset_table import OffsetTableHandler, keyed_offset_handler
from .parser import FILE_NAME, parse_worldmapdeco_dbss_records, parse_worldmapdecooffset_rows


# The offset table's labels. The main table shows the `.bss` handler's.
_LANG_DIR = Path(__file__).parent / "lang"


def world_map_deco_offset_handler() -> OffsetTableHandler:
    return keyed_offset_handler(_LANG_DIR, parse_worldmapdecooffset_rows, KEY_FIELD, "decoIndex")


class WorldMapDecoDbssHandler(WorldmapDecoBssHandler):
    file_name = FILE_NAME
    parse_rows = staticmethod(parse_worldmapdeco_dbss_records)
