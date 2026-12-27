"""`petgrade.dbss` and `petgradeoffset.dbss`: the grade of each species and variant.

    u32 count | count x (u32 key | u32 key_dup | u32 grade)

The key is `species * 0x100 + variant`. Each offset row points at `key_dup`,
past the key. Layout 1 (clients 1261 to 1341) has no `key_dup`, and its
offset rows point at the key. Full layouts in
docs/file-formats/dbss/petgrade_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import COUNT_SIZE, counted_row_values
from _common.pabr_offset import parse_bare_u32_offset_rows


_FILE_NAME = "petgrade.dbss"
_KEY_SIZE = 4
_SPECIES_SHIFT = 8
_BYTE_MASK = 0xFF


@dataclass(frozen=True)
class GradeLayout:
    """One documented record. `number` is its Layout N in the doc."""

    number: int
    has_key_dup: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]

    @property
    def row(self) -> struct.Struct:
        return struct.Struct("<III" if self.has_key_dup else "<II")


# Newest first. Client 1346 put a second copy of the key in front of every record.
LAYOUTS = (
    GradeLayout(2, True, (ClientRange(1346),)),
    GradeLayout(1, False, (ClientRange(1261, 1341),)),
)


def _key_parts(key: int) -> dict[str, int]:
    return {"variant": key & _BYTE_MASK, "species": key >> _SPECIES_SHIFT}


def _read_rows(data: bytes, layout: GradeLayout) -> list[dict]:
    records: list[dict] = []
    for index, values in enumerate(counted_row_values(data, layout.row, _FILE_NAME)):
        record_start = COUNT_SIZE + index * layout.row.size
        records.append({
            "key": values[0],
            **_key_parts(values[0]),
            "key_dup": values[1] if layout.has_key_dup else None,
            "grade": values[-1],
            "record_start": record_start,
            "data_offset": record_start + (_KEY_SIZE if layout.has_key_dup else 0),
        })
    return records


def parse_petgrade_records(data: bytes) -> list[dict]:
    """Every record in file order; `data_offset` is where its offset row points.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(LAYOUTS, _FILE_NAME, lambda layout: _read_rows(data, layout))


def parse_petgradeoffset_records(data: bytes) -> list[dict]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return [
        {"key": row.entry_id, **_key_parts(row.entry_id), "data_offset": row.offset, "data_size": row.size}
        for row in parse_bare_u32_offset_rows(data)
    ]


def parse_petgrade_records_with_offsets(data: bytes, offset_data: bytes) -> list[dict]:
    """Every record in the order of the index, with its offset row.

    Raises ValueError when an index row points at no record.
    """
    by_offset = {record["data_offset"]: record for record in parse_petgrade_records(data)}
    records: list[dict] = []
    for offset_record in parse_petgradeoffset_records(offset_data):
        record = by_offset.get(offset_record["data_offset"])
        if record is None:
            raise ValueError(f"petgradeoffset.dbss key {offset_record['key']} points at no pet grade record")
        records.append({
            **record,
            "data_size": offset_record["data_size"],
            "offset_key": offset_record["key"],
            "key_match": record["key"] == offset_record["key"] and record["key_dup"] in (None, record["key"]),
        })
    return records


def build_petgrade_map(data: bytes | None) -> dict[tuple[int, int], int]:
    """`(species, variant) -> grade`; empty without the file."""
    if data is None:
        return {}
    return {(record["species"], record["variant"]): record["grade"] for record in parse_petgrade_records(data)}
