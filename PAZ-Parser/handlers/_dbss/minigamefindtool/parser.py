"""`minigamefindtool.dbss`: the hoe values of the Lakiaro digging minigame per item grade and enhancement level.

    grade blocks back to back to the end of the file, block i = item grade i:
    u8 unknown_00 | 21 x (u32 r_click_count | u8 open_slot_count | u32 decrease_damage_rate)

That is Layout 2 (client 2583 on). A Layout 1 block (clients 1261 to 2575)
has no leading u8. The file stores no count and no key, and nothing names
its layout, so it is read with the first layout, in client order, whose
blocks fill the file. `minigamefindtooloffset.dbss` holds the same blocks
as a u32 row count and (u8 enchant_level, u32 offset, u32 size) rows.
Layouts in docs/file-formats/dbss/minigamefindtool_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from typing import NamedTuple

from _common.client_versions import ClientRange, client_order
from _common.record_reader import RecordReader


FILE_NAME = "minigamefindtool.dbss"
OFFSET_FILE = "minigamefindtooloffset.dbss"

# Enhancement levels +0 to PEN.
LEVEL_COUNT = 21

_BLOCK_HEAD = struct.Struct("<B")
# r_click_count | open_slot_count | decrease_damage_rate
LEVEL_ROW = struct.Struct("<IBI")

_U32 = struct.Struct("<I")
_INDEX_ROW = struct.Struct("<BII")


@dataclass(frozen=True)
class BlockLayout:
    """One documented Grade Block shape. `number` is its Layout N in the doc."""

    number: int
    # Bytes of `unknown_00` before the rows: 1, or 0 where the block has none.
    head_size: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()

    @property
    def block_size(self) -> int:
        return self.head_size + LEVEL_COUNT * LEVEL_ROW.size


# Newest first. Client 2583 added the u8 in front of each block.
LAYOUTS = (
    BlockLayout(2, _BLOCK_HEAD.size, (ClientRange(2583),)),
    BlockLayout(1, 0, (ClientRange(1261, 2575),)),
)
GRADE_BLOCK_SIZE = LAYOUTS[0].block_size


class ToolIndexRow(NamedTuple):
    item_grade: int
    enchant_level: int
    data_offset: int
    data_size: int


def parse_minigamefindtool(data: bytes) -> list[dict]:
    """Every row in file order, keyed by its block (item grade) and place
    (enhancement level), read with the first layout (in client order) whose
    blocks fill the file. `unknown_00` is None on Layout 1.

    Raises ValueError, naming each layout's block size, when none fits.
    """
    breaks: list[str] = []
    for layout in client_order(LAYOUTS, lambda layout: layout.clients):
        if len(data) % layout.block_size == 0:
            return _read_blocks(data, layout)
        breaks.append(f"Layout {layout.number}: not a whole number of {layout.block_size}-byte grade blocks")
    raise ValueError(f"{FILE_NAME} is {len(data):,} bytes and fits no known layout ({'; '.join(breaks)})")


def _read_blocks(data: bytes, layout: BlockLayout) -> list[dict]:
    records: list[dict] = []
    for item_grade, block_start in enumerate(range(0, len(data), layout.block_size)):
        unknown_00 = _BLOCK_HEAD.unpack_from(data, block_start)[0] if layout.head_size else None
        rows_start = block_start + layout.head_size
        for enchant_level in range(LEVEL_COUNT):
            r_click_count, open_slot_count, decrease_damage_rate = LEVEL_ROW.unpack_from(
                data, rows_start + enchant_level * LEVEL_ROW.size
            )
            records.append({
                "item_grade": item_grade,
                "enchant_level": enchant_level,
                "unknown_00": unknown_00,
                "r_click_count": r_click_count,
                "open_slot_count": open_slot_count,
                "decrease_damage_rate": decrease_damage_rate,
            })
    return records


def parse_minigamefindtooloffset(data: bytes) -> list[ToolIndexRow]:
    """Every index row in file order; group i is item grade i.

    Raises ValueError when a group runs past the end of the file.
    """
    reader = RecordReader(data, 0, len(data), OFFSET_FILE)
    rows: list[ToolIndexRow] = []
    item_grade = 0
    while not reader.at_end():
        (row_count,) = reader.unpack(_U32)
        rows.extend(ToolIndexRow(item_grade, *reader.unpack(_INDEX_ROW)) for _ in range(row_count))
        item_grade += 1
    return rows
