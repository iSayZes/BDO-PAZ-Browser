"""The NPC gift tables, all keyed by the NPC's character ID.

    npcgift.dbss:      u32 count | count x (npc_id | u32 gift_count
                       | gift_count x (u32 item_id, intimacy_min, intimacy_max))
    npcgiftdata.dbss:  u32 count | count x (npc_id | u32 money_rate
                       | u64 length + UTF-16LE text | u32)
    *offset.dbss:      u32 count | count x (npc_id | u32 data_offset | u32 data_size)

`npc_id` is a u32 in Layout 3 (client 3561 on) and a u16 in Layout 2 (clients
1346 to 3537). The records of Layout 1 (clients 1286 to 1341) have no `npc_id`,
which is then only in the offset file. Full layouts in docs/file-formats/dbss/npcgift_dbss.md and npcgiftdata_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable

from _common.character import character_name
from _common.character_key import KeyLayout, character_key_layouts
from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records, read_counted_structs
from _common.item_key import item_name
from _common.loc import is_loc_loaded, loc_lookup_prefix, strip_pa_tags
from _common.pabr_offset import parse_bare_offset_rows
from _common.record_reader import RecordReader

from .model import NpcGiftDataRecord, NpcGiftFlatRecord

GIFT_FILE_NAME = "npcgift.dbss"
GIFT_DATA_FILE_NAME = "npcgiftdata.dbss"
GIFT_OFFSET_FILE_NAME = "npcgiftoffset.dbss"
GIFT_DATA_OFFSET_FILE_NAME = "npcgiftdataoffset.dbss"

# Newest first. Layout 1 has no key in its records.
LAYOUTS = (*character_key_layouts(3, first_client=1346), KeyLayout(1, "", (ClientRange(1286, 1341),)))

_GIFT = struct.Struct("<III")
_GIFT_FIELDS = ("item_id", "intimacy_min", "intimacy_max")
_U32 = struct.Struct("<I")
_DIALOGUE_TAIL_SIZE = 4


def _dialogue_en(npc_id: int) -> str:
    texts = loc_lookup_prefix(54, npc_id)
    for t in texts:
        clean = strip_pa_tags(t).strip()
        if clean:
            return clean
    return ""


def _npc_id_reader(layout: KeyLayout, offset_data: bytes | None) -> Callable[[RecordReader], int]:
    """A reader of the record's own `npc_id`, or in Layout 1 of the one whose offset row points at the record."""
    if layout.code:
        key = struct.Struct(f"<{layout.code}")
        return lambda reader: reader.unpack(key)[0]
    if offset_data is None:
        raise ValueError("the records hold no npc_id and the offset file is missing")
    npc_ids = {row.offset: row.entry_id for row in parse_bare_offset_rows(offset_data)}

    def read_npc_id(reader: RecordReader) -> int:
        if reader.pos not in npc_ids:
            raise ValueError(f"no offset row points at the record at 0x{reader.pos:X}")
        return npc_ids[reader.pos]

    return read_npc_id


def parse_npcgift_records(data: bytes, offset_data: bytes | None = None) -> list[NpcGiftFlatRecord]:
    """One flat row per gift item, read with the first layout, in client order, that fits.

    `offset_data` is `npcgiftoffset.dbss`, which only Layout 1 needs. Raises
    ValueError when under no layout the records end at the last byte.
    """
    is_named = is_loc_loaded()
    npcs = parse_with_layouts(LAYOUTS, GIFT_FILE_NAME, lambda layout: _read_gifts(data, _npc_id_reader(layout, offset_data)))
    return [
        NpcGiftFlatRecord(
            npc_id=npc["npc_id"],
            npc_name=npc["npc_name"],
            item_id=gift["item_id"],
            item_name=item_name(gift["item_id"]) if is_named else "",
            intimacy_min=gift["intimacy_min"],
            intimacy_max=gift["intimacy_max"],
        )
        for npc in ({**record, "npc_name": character_name(record["npc_id"])} for record in npcs)
        for gift in npc["gifts"]
    ]


def _read_gifts(data: bytes, read_npc_id: Callable[[RecordReader], int]) -> list[dict]:
    def read_npc(reader: RecordReader) -> dict:
        npc_id = read_npc_id(reader)
        return {"npc_id": npc_id, "gifts": read_counted_structs(reader, _GIFT, _GIFT_FIELDS, f"NPC {npc_id} gift")}

    return read_counted_records(data, read_npc, GIFT_FILE_NAME)


def parse_npcgiftdata_records(data: bytes, offset_data: bytes | None = None) -> list[NpcGiftDataRecord]:
    """One row per NPC with its thank-you line: from LOC type 54 when loaded, else the inline Korean text.

    `offset_data` is `npcgiftdataoffset.dbss`, which only Layout 1 needs. Raises
    ValueError when under no layout the records end at the last byte.
    """
    records = parse_with_layouts(LAYOUTS, GIFT_DATA_FILE_NAME, lambda layout: _read_dialogues(data, _npc_id_reader(layout, offset_data)))
    return [_dialogue_record(record) for record in records]


def _read_dialogues(data: bytes, read_npc_id: Callable[[RecordReader], int]) -> list[dict]:
    def read_dialogue(reader: RecordReader) -> dict:
        npc_id = read_npc_id(reader)
        (money_rate,) = reader.unpack(_U32)
        inline_text = reader.text(wide=True)
        reader.skip(_DIALOGUE_TAIL_SIZE)
        return {"npc_id": npc_id, "money_rate": money_rate, "inline_text": inline_text}

    return read_counted_records(data, read_dialogue, GIFT_DATA_FILE_NAME)


def _dialogue_record(record: dict) -> NpcGiftDataRecord:
    npc_id = record["npc_id"]
    loc_text = _dialogue_en(npc_id) if is_loc_loaded() else ""
    return NpcGiftDataRecord(
        npc_id=npc_id,
        npc_name=character_name(npc_id),
        money_rate=record["money_rate"],
        dialogue=loc_text or record["inline_text"],
        dialogue_source="loc" if loc_text else "inline",
    )
