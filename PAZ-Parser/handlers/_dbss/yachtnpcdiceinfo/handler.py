"""yachtnpcdiceinfo.dbss preview handler: the table of yachtnpcdiceinfo.bss in its older form."""
from __future__ import annotations

from pathlib import Path

from _bss.yachtnpcdiceinfo.handler import YachtNpcDiceInfoBssHandler
from _common.offset_table import OffsetTableHandler
from _dbss.yacht_common.offset import yacht_offset_handler
from .parser import FILE_NAME, parse_yachtnpcdiceinfo_dbss_records


# The offset table's labels. The main table shows the `.bss` handler's.
_LANG_DIR = Path(__file__).parent / "lang"


def yacht_npc_dice_info_offset_handler() -> OffsetTableHandler:
    return yacht_offset_handler(_LANG_DIR)


class YachtNpcDiceInfoDbssHandler(YachtNpcDiceInfoBssHandler):
    file_name = FILE_NAME
    parse_rows = staticmethod(parse_yachtnpcdiceinfo_dbss_records)
