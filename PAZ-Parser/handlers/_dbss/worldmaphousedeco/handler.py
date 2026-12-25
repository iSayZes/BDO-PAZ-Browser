"""worldmaphousedeco.dbss preview handler: the table of worldmaphousedecostaticstatusmanager.bss in its older form."""
from __future__ import annotations

from pathlib import Path

from _bss.worldmaphousedecostaticstatusmanager.handler import WorldmapHouseDecoBssHandler
from _bss.worldmaphousedecostaticstatusmanager.parser import KEY_FIELD
from _common.offset_table import OffsetTableHandler, keyed_offset_handler
from .parser import FILE_NAME, parse_worldmaphousedeco_dbss_records, parse_worldmaphousedecooffset_rows


# The offset table's labels. The main table shows the `.bss` handler's.
_LANG_DIR = Path(__file__).parent / "lang"


def world_map_house_deco_offset_handler() -> OffsetTableHandler:
    return keyed_offset_handler(_LANG_DIR, parse_worldmaphousedecooffset_rows, KEY_FIELD, "characterKey")


class WorldMapHouseDecoDbssHandler(WorldmapHouseDecoBssHandler):
    file_name = FILE_NAME
    parse_rows = staticmethod(parse_worldmaphousedeco_dbss_records)
