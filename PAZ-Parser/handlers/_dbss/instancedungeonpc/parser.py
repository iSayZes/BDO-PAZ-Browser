"""`instancedungeonpc.dbss`: the base stats of each class in an instance dungeon, and its offset companion.

    u32 row_count | row_count x Row
    Row: u8 class_type | u32 hp | u32 mp | u32 hp_regen | u32 mp_regen
         | Attack[3] | Defense[3] | u32 damage_rate
    Attack: str16 dice | f32 accuracy
    Defense: f32 evasion | f32 hidden_evasion | f32 damage_reduction | f32 hidden_damage_reduction

Attack and Defense repeat for melee, ranged and magic. On clients 1276 to
1341 (Layout 1) a row has no `class_type` and starts at `hp`: only the offset
companion names its class, u8 class_type, u32 offset and u32 size per row, in
the order of the rows. On both layouts `offset` is where `hp` sits. Full
layout in docs/file-formats/dbss/instancedungeonpc_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_offset import PabrOffsetRow, parse_bare_u8_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "instancedungeonpc.dbss"
OFFSET_FILE = "instancedungeonpcoffset.dbss"
KEY_FIELD = "class_type"
# The attack types, in the order of the Attack and Defense lists.
ATTACK_TYPES = ("melee", "ranged", "magic")

_CLASS_TYPE = struct.Struct("<B")
_STATS = struct.Struct("<4I")
_STAT_FIELDS = ("hp", "mp", "hp_regen", "mp_regen")
_ACCURACY = struct.Struct("<f")
_DEFENSE = struct.Struct("<4f")
_DEFENSE_FIELDS = ("evasion", "hidden_evasion", "damage_reduction", "hidden_damage_reduction")
_DAMAGE_RATE = struct.Struct("<I")


@dataclass(frozen=True)
class PcLayout:
    """One documented row shape. `number` is its Layout N in the doc."""

    number: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]
    has_class_type: bool


# Newest first.
LAYOUTS: tuple[PcLayout, ...] = (
    PcLayout(2, (ClientRange(1346, 2907),), has_class_type=True),
    PcLayout(1, (ClientRange(1276, 1341),), has_class_type=False),
)


def _read_row(reader: RecordReader, layout: PcLayout) -> dict:
    record: dict = {KEY_FIELD: reader.unpack(_CLASS_TYPE)[0] if layout.has_class_type else None}
    record["data_offset"] = reader.pos
    record.update(zip(_STAT_FIELDS, reader.unpack(_STATS), strict=True))
    for attack_type in ATTACK_TYPES:
        record[f"{attack_type}_attack_dice"] = reader.text(wide=True)
        (record[f"{attack_type}_accuracy"],) = reader.unpack(_ACCURACY)
    for attack_type in ATTACK_TYPES:
        values = reader.unpack(_DEFENSE)
        record.update(zip((f"{attack_type}_{field}" for field in _DEFENSE_FIELDS), values, strict=True))
    (record["damage_rate"],) = reader.unpack(_DAMAGE_RATE)
    return record


def parse_instancedungeonpc_records(data: bytes, offset_data: bytes = b"") -> list[dict]:
    """Every row in file order, read with the first layout (in client order) that fits.

    `data_offset` is where the row's `hp` sits. A Layout 1 row takes its
    `class_type` from the row of `offset_data` with that offset, and keeps
    None without one. Raises ValueError naming where each layout broke when
    none fits.
    """
    records = parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_counted_records(data, lambda reader: _read_row(reader, layout), FILE_NAME),
    )
    class_types = {row.offset: row.entry_id for row in parse_instancedungeonpcoffset_rows(offset_data)} if offset_data else {}
    return [
        record if record[KEY_FIELD] is not None else {**record, KEY_FIELD: class_types.get(record["data_offset"])}
        for record in records
    ]


def parse_instancedungeonpcoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row, in file order. Raises ValueError on a count the file cannot hold."""
    return parse_bare_u8_offset_rows(data)
