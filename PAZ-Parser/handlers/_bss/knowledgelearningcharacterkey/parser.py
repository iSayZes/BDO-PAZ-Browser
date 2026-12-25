"""`knowledgelearningcharacterkey.bss`: every character that teaches each knowledge card.

`knowledgelearning.dbss` table 0 grouped by card, no PABR magic:

    u32 count | count x (u32 character_count | u32 card_id | character_ids[character_count])

A character ID is a u32 in Layout 2 (client 3561 on) and a u16 in Layout 1.
Full layouts in docs/file-formats/bss/knowledgelearningcharacterkey_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.record_reader import RecordReader

FILE_NAME = "knowledgelearningcharacterkey.bss"

LAYOUTS = character_key_layouts(2, first_client=1239)

_COUNT = struct.Struct("<I")
_ENTRY_HEAD = struct.Struct("<II")


@dataclass(frozen=True)
class KnowledgeCharacterKeyEntry:
    card_id: int
    character_ids: tuple[int, ...]


def parse_knowledgelearningcharacterkey(data: bytes) -> list[KnowledgeCharacterKeyEntry]:
    """Every card entry in file order.

    Raises ValueError when in neither layout the entries end exactly at the end
    of the file.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_entries(data, layout.code))


def _read_entries(data: bytes, key_code: str) -> list[KnowledgeCharacterKeyEntry]:
    reader = RecordReader(data, 0, len(data), FILE_NAME)
    (count,) = reader.unpack(_COUNT)
    entries = [_read_entry(reader, key_code) for _ in range(count)]
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME} has bytes after its last entry")
    return entries


def _read_entry(reader: RecordReader, key_code: str) -> KnowledgeCharacterKeyEntry:
    character_count, card_id = reader.unpack(_ENTRY_HEAD)
    return KnowledgeCharacterKeyEntry(card_id, reader.unpack(struct.Struct(f"<{character_count}{key_code}")))
