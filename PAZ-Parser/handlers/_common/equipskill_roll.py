"""Shared parsing for the pet/fairy equip-skill roll tables.

`petequipskillaquire.dbss` and `fairyequipskillaquire.dbss` share one layout: a
keyed record holding a flat array of roll weights, indexed by the
`equip_skill_id` of the matching equip-skill catalog. A weight of `0` means that
skill cannot be rolled by that acquire type.

    u32 count | count x (u16 key_prefix | u16 acquire_type_id | u32[43] weights)

The `*offset.dbss` companion (u32 count, then u16 key, u32 offset, u32 size per
row) points at each `acquire_type_id`. That is Layout 2 (client 1346 on).
Layout 1 (clients 1261 to 1341) has no key prefix.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.loc import loc_text
from _common.pabr_offset import PabrOffsetRow, check_payloads_fill_file, key_prefix_size, parse_bare_offset_rows


HEADER_SIZE = 4
WEIGHT_COUNT = 43
_WEIGHTS = struct.Struct(f"<{WEIGHT_COUNT}I")
# acquire_type_id, then the weights
_PAYLOAD = struct.Struct(f"<H{_WEIGHTS.size}s")
# key_prefix, then the payload
_KEYED_PAYLOAD = struct.Struct(f"<HH{_WEIGHTS.size}s")
DATA_SIZE = _PAYLOAD.size
assert DATA_SIZE == 174

# Fairy tables normalise to this total; pet tables do not (see format docs).
PPM_SCALE = 1_000_000

# Catalog records are 12 bytes from +0x04: [u32 id][u32 type][u16 skill_level][u16 skill_no],
# the last two a gc::SkillKey.
_CATALOG_START = 4
_CATALOG_RECORD_SIZE = 12
_CATALOG_NULL_ID = 200
# Catalog skill names are LOC type 10, keyed by the record's skill_no.
EQUIP_SKILL_LOC_TYPE = 10


@dataclass(frozen=True)
class RollLayout:
    """One documented Record shape. `number` is its Layout N in both docs."""

    number: int
    record: struct.Struct
    # Test clients this layout reads (the Versions table of both docs, written
    # by check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]

    @property
    def prefix_size(self) -> int:
        return self.record.size - DATA_SIZE


# Newest first.
LAYOUTS = (
    RollLayout(2, _KEYED_PAYLOAD, (ClientRange(1346),)),
    RollLayout(1, _PAYLOAD, (ClientRange(1261, 1341),)),
)


def equip_skill_name(skill_no: int) -> str:
    """Name of an equip-skill catalog entry, or '' on a miss or without LOC."""
    return loc_text(EQUIP_SKILL_LOC_TYPE, skill_no)


def _indexed_records(rows: list[PabrOffsetRow], prefix_size: int) -> list[dict]:
    return [
        {
            "source_index": index,
            "acquire_type_id": row.entry_id,
            "data_offset": row.offset,
            "data_size": row.size,
            "record_start": row.offset - prefix_size,
        }
        for index, row in enumerate(rows)
    ]


def parse_roll_offset_records(data: bytes) -> list[dict]:
    """Every row of an `*aquireoffset.dbss` index. Raises ValueError on a count the file cannot hold."""
    rows = parse_bare_offset_rows(data)
    return _indexed_records(rows, key_prefix_size(rows, HEADER_SIZE))


def _read_record(data: bytes, offset_record: dict, layout: RollLayout) -> dict:
    """The weights of the record one offset row points at.

    Raises ValueError when the row's size or one of the copies of its key differs.
    """
    acquire_type_id = offset_record["acquire_type_id"]
    if offset_record["data_size"] != DATA_SIZE:
        raise ValueError(f"acquire type {acquire_type_id} has unexpected size {offset_record['data_size']}")
    if offset_record["record_start"] < HEADER_SIZE or offset_record["data_offset"] + DATA_SIZE > len(data):
        raise ValueError(f"acquire type {acquire_type_id} exceeds file size")

    *keys, weights_raw = layout.record.unpack_from(data, offset_record["record_start"])
    if set(keys) != {acquire_type_id}:
        raise ValueError(f"the record of acquire type {acquire_type_id} is keyed {keys}")
    weights = list(_WEIGHTS.unpack(weights_raw))
    total_weight = sum(weights)
    return {
        **offset_record,
        "weights": weights,
        "total_weight": total_weight,
        "rollable_count": sum(1 for weight in weights if weight),
        "is_normalized": total_weight == PPM_SCALE,
    }


def _read_layout(data: bytes, rows: list[PabrOffsetRow], file_name: str, layout: RollLayout) -> list[dict]:
    check_payloads_fill_file(rows, data, file_name, header_size=HEADER_SIZE, prefix_size=layout.prefix_size)
    return [_read_record(data, record, layout) for record in _indexed_records(rows, layout.prefix_size)]


def parse_roll_records(data: bytes, offset_data: bytes, file_name: str) -> list[dict]:
    """Every record of an `*aquire.dbss` weight table, in the order of its offset companion.

    Raises ValueError when the two files count different records and, naming
    where each layout broke, when none fits.
    """
    if len(data) < HEADER_SIZE:
        raise ValueError(f"{file_name} is too short to hold its record count")
    count = u32(data, 0)
    rows = parse_bare_offset_rows(offset_data)
    if len(rows) != count:
        raise ValueError(f"{file_name} count mismatch: main has {count}, offset has {len(rows)}")
    return parse_with_layouts(LAYOUTS, file_name, lambda layout: _read_layout(data, rows, file_name, layout))


def read_skill_nos(catalog_data: bytes, max_records: int = WEIGHT_COUNT) -> dict[int, int]:
    """Map `equip_skill_id -> skill_no` from an equip-skill catalog (`*equipskill.bss`).

    Reads the leading fixed-stride section only, which is the portion the roll
    weights index. Stops early at the catalog's null sentinel.
    """
    skill_nos: dict[int, int] = {}

    for index in range(max_records):
        pos = _CATALOG_START + index * _CATALOG_RECORD_SIZE
        if pos + _CATALOG_RECORD_SIZE > len(catalog_data):
            break

        skill_id = struct.unpack_from("<I", catalog_data, pos)[0]
        if skill_id == _CATALOG_NULL_ID:
            break

        skill_nos[skill_id] = struct.unpack_from("<H", catalog_data, pos + 0x0A)[0]

    return skill_nos


def flatten_roll_rows(
    records: list[dict],
    skill_nos: dict[int, int],
    skill_name: Callable[[int], str],
) -> list[dict]:
    """Expand weight arrays into one row per (acquire type, rollable skill)."""
    rows: list[dict] = []

    for record in records:
        total = record["total_weight"]
        for skill_id, weight in enumerate(record["weights"]):
            if not weight:
                continue

            skill_no = skill_nos.get(skill_id, 0)
            rows.append({
                "acquire_type_id": record["acquire_type_id"],
                "equip_skill_id": skill_id,
                "skill_no": skill_no,
                "skill_name": skill_name(skill_no) if skill_no else "",
                "weight": weight,
                "chance_pct": round(weight * 100 / total, 4) if total else 0.0,
                "total_weight": total,
            })

    return rows
