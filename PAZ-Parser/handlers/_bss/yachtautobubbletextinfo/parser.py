"""`yachtautobubbletextinfo.bss`: the speech bubbles of a Yar! match.

    PABR | u32 pc_count | pc_count x row | u32 npc_count | npc_count x row
    | string table | u32 string_table_start | u32 0

    row: u32 bubble_text_key | character_key | u32 hand_rank_key
         | u32[slots] text_kr_indexes | u8 condition | u8 is_player

The player's rows come first, then the NPCs' rows. Each text index points
into the string table, and unused slots point at an empty string.
`character_key` is a u32 in Layout 3 (client 3561 on) and a u16 before.
Layouts 3 and 2 have six text slots, Layout 1 (client 1759) three. Layouts in
docs/file-formats/bss/yachtautobubbletextinfo_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, check_rows_end, checked_string_table_start, read_string_table, string_at


FILE_NAME = "yachtautobubbletextinfo.bss"

PC_GROUP = "pc"
NPC_GROUP = "npc"
# The groups in file order; each is a u32 count, then its rows.
GROUPS = (PC_GROUP, NPC_GROUP)
TEXT_SLOTS = 6

_COUNT_SIZE = 4


@dataclass(frozen=True)
class BubbleLayout:
    """One documented row. `number` is its Layout N in the doc, `key_code` the `struct` code of the character key."""

    number: int
    key_code: str
    text_slots: int
    # The doc's Versions table. The ranges only order the tries.
    clients: tuple[ClientRange, ...]

    @property
    def row(self) -> struct.Struct:
        return struct.Struct(f"<I{self.key_code}I{self.text_slots}IBB")


# Newest first.
LAYOUTS = (
    BubbleLayout(3, "I", TEXT_SLOTS, (ClientRange(WIDE_KEY_CLIENT),)),
    BubbleLayout(2, "H", TEXT_SLOTS, (ClientRange(1762, LAST_NARROW_KEY_CLIENT),)),
    BubbleLayout(1, "H", 3, (ClientRange(1759, 1759),)),
)


def _parse_row(data: bytes, row: struct.Struct, start: int, group: str, strings: list[str]) -> dict:
    key, character_key, hand_rank_key, *text_indexes, condition, is_player = row.unpack_from(data, start)
    return {
        "bubble_text_key": key,
        "group": group,
        "character_key": character_key,
        "hand_rank_key": hand_rank_key,
        "text_kr_indexes": text_indexes,
        # Every slot's text, empty ones included, so a slot keeps its LOC `str_id4`.
        "texts_kr": [string_at(strings, index) for index in text_indexes],
        "condition": condition,
        "is_player": bool(is_player),
    }


def parse_yachtautobubbletextinfo_records(data: bytes) -> list[dict]:
    """Every row in file order, the player's group first, read with the first
    layout, in client order, whose rows end where the string table starts.

    Raises ValueError on a bad magic, a string that runs past the table, or
    when no layout fits.
    """
    end = checked_string_table_start(data, FILE_NAME)
    strings = read_string_table(data)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_groups(data, layout.row, end, strings))


def _parse_groups(data: bytes, row: struct.Struct, end: int, strings: list[str]) -> list[dict]:
    pos = HEADER_SIZE - _COUNT_SIZE
    records: list[dict] = []
    for group in GROUPS:
        if pos + _COUNT_SIZE > end:
            raise ValueError(f"{FILE_NAME} {group} count at 0x{pos:X} runs past the string table")
        count = u32(data, pos)
        rows_start = pos + _COUNT_SIZE
        pos = rows_start + count * row.size
        if pos > end:
            raise ValueError(f"{FILE_NAME} {count} {group} rows run past the string table")
        records.extend(_parse_row(data, row, rows_start + i * row.size, group, strings) for i in range(count))
    check_rows_end(data, pos, f"{FILE_NAME} rows")
    return records
