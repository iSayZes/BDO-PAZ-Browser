"""`autoquest.bss`: quests with an auto quest type (clients 472 to 2995).

    Layout 3 (client 805 on): PABR | u32 row_count | row_count x Row (21 bytes)
                              | empty string table | u32 table_start | u32 0
    Layout 2 (485 to 794): u32 row_count | row_count x Row (21 bytes)
    Layout 1 (472 to 478): u32 row_count | row_count x Row (5 bytes)
    Row: u16 quest_chain_id | u16 quest_id | u8 type | bytes[16] unknown_05

Layout 1 rows end at `type`. Full layout in docs/file-formats/bss/autoquest_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import counted_row_values
from _common.pabr_strings import fixed_row_offsets


FILE_NAME = "autoquest.bss"

_ROW = struct.Struct("<HHB16s")
_SHORT_ROW = struct.Struct("<HHB")


@dataclass(frozen=True)
class AutoQuestLayout:
    """One documented file shape. `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    is_pabr: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    AutoQuestLayout(3, _ROW, is_pabr=True, clients=(ClientRange(805, 2995),)),
    AutoQuestLayout(2, _ROW, is_pabr=False, clients=(ClientRange(485, 794),)),
    AutoQuestLayout(1, _SHORT_ROW, is_pabr=False, clients=(ClientRange(472, 478),)),
)


def _row_values(data: bytes, layout: AutoQuestLayout) -> list[tuple]:
    if not layout.is_pabr:
        return counted_row_values(data, layout.row, FILE_NAME)
    return [layout.row.unpack_from(data, start) for start in fixed_row_offsets(data, layout.row.size, FILE_NAME)]


def _record(quest_chain_id: int, quest_id: int, quest_type: int, unknown_05: bytes | None = None) -> dict:
    return {
        "quest_chain_id": quest_chain_id,
        "quest_id": quest_id,
        "type": quest_type,
        "unknown_05": None if unknown_05 is None else unknown_05.hex(),
    }


def parse_autoquest_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout (in client order) that fits the file.

    `unknown_05` is None in Layout 1. Raises ValueError, naming where each
    layout broke, when none fits.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: [_record(*values) for values in _row_values(data, layout)],
    )
