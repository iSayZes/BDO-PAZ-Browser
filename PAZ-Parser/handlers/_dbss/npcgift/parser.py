"""The NPC gift tables, all keyed by the NPC's character ID.

    npcgift.dbss:      u32 count | count x (npc_id | u32 gift_count
                       | gift_count x (u32 item_id, amity_a, amity_b))
    npcgiftdata.dbss:  u32 count | count x (npc_id | u32 unknown_02
                       | u64 length + UTF-16LE text | u16 | u16)
    *offset.dbss:      u32 count | count x (npc_id | u32 data_offset | u16 data_size | u16)

`npc_id` is a u32 in Layout 2 (client 3561 on) and a u16 in Layout 1. Full
layouts in docs/file-formats/dbss/npcgift_dbss.md and npcgiftdata_dbss.md.
"""

from __future__ import annotations

import struct

from _common.character import character_name
from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import counted_row_values, read_counted_records, read_counted_structs
from _common.item_key import item_name
from _common.loc import is_loc_loaded, loc_lookup_prefix, strip_pa_tags
from _common.record_reader import RecordReader

from .model import NpcGiftDataRecord, NpcGiftFlatRecord, NpcGiftOffsetRecord

GIFT_FILE_NAME = "npcgift.dbss"
GIFT_DATA_FILE_NAME = "npcgiftdata.dbss"
_OFFSET_TABLE_NAME = "NPC gift offset table"

LAYOUTS = character_key_layouts(2, first_client=1346)

_GIFT = struct.Struct("<III")
# amity_b repeats amity_a.
_GIFT_FIELDS = ("item_id", "amity_a", "amity_b")
_DIALOGUE_TAIL_SIZE = 4


def _dialogue_en(npc_id: int) -> str:
    texts = loc_lookup_prefix(54, npc_id)
    for t in texts:
        clean = strip_pa_tags(t).strip()
        if clean:
            return clean
    return ""


def parse_gift_offset_records(data: bytes) -> list[NpcGiftOffsetRecord]:
    """Every row of `npcgiftoffset.dbss` or `npcgiftdataoffset.dbss`.

    Raises ValueError when the file size fits neither row.
    """
    rows = parse_with_layouts(
        LAYOUTS,
        _OFFSET_TABLE_NAME,
        lambda layout: counted_row_values(data, struct.Struct(f"<{layout.code}IHH"), _OFFSET_TABLE_NAME),
    )
    return [
        NpcGiftOffsetRecord(npc_id=npc_id, data_offset=data_offset, data_size=data_size, unknown_08=unknown_08)
        for npc_id, data_offset, data_size, unknown_08 in rows
    ]


def parse_npcgift_records(data: bytes) -> list[NpcGiftFlatRecord]:
    """One flat row per gift item, read with the first layout, in client order, that fits.

    Raises ValueError when under neither layout the records end at the last byte.
    """
    is_named = is_loc_loaded()
    npcs = parse_with_layouts(LAYOUTS, GIFT_FILE_NAME, lambda layout: _read_gifts(data, struct.Struct(f"<{layout.code}")))
    return [
        NpcGiftFlatRecord(
            npc_id=npc["npc_id"],
            npc_name=npc["npc_name"],
            item_id=gift["item_id"],
            item_name=item_name(gift["item_id"]) if is_named else "",
            amity=gift["amity_a"],
        )
        for npc in ({**record, "npc_name": character_name(record["npc_id"])} for record in npcs)
        for gift in npc["gifts"]
    ]


def _read_gifts(data: bytes, npc_key: struct.Struct) -> list[dict]:
    def read_npc(reader: RecordReader) -> dict:
        (npc_id,) = reader.unpack(npc_key)
        return {"npc_id": npc_id, "gifts": read_counted_structs(reader, _GIFT, _GIFT_FIELDS, f"NPC {npc_id} gift")}

    return read_counted_records(data, read_npc, GIFT_FILE_NAME)


def parse_npcgiftdata_records(data: bytes) -> list[NpcGiftDataRecord]:
    """One row per NPC with its thank-you line: from LOC type 54 when loaded, else the inline Korean text.

    Raises ValueError when under neither layout the records end at the last byte.
    """
    records = parse_with_layouts(
        LAYOUTS, GIFT_DATA_FILE_NAME, lambda layout: _read_dialogues(data, struct.Struct(f"<{layout.code}I"))
    )
    return [_dialogue_record(record) for record in records]


def _read_dialogues(data: bytes, head: struct.Struct) -> list[dict]:
    def read_dialogue(reader: RecordReader) -> dict:
        npc_id, unknown_02 = reader.unpack(head)
        inline_text = reader.text(wide=True)
        reader.skip(_DIALOGUE_TAIL_SIZE)
        return {"npc_id": npc_id, "unknown_02": unknown_02, "inline_text": inline_text}

    return read_counted_records(data, read_dialogue, GIFT_DATA_FILE_NAME)


def _dialogue_record(record: dict) -> NpcGiftDataRecord:
    npc_id = record["npc_id"]
    loc_text = _dialogue_en(npc_id) if is_loc_loaded() else ""
    return NpcGiftDataRecord(
        npc_id=npc_id,
        npc_name=character_name(npc_id),
        unknown_02=record["unknown_02"],
        dialogue=loc_text or record["inline_text"],
        dialogue_source="loc" if loc_text else "inline",
    )
