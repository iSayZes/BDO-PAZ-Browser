"""`petskill.dbss` and `petskilloffset.dbss`: pet skill levels keyed by pet skill ID.

    u32 count | count x (u16 key_prefix | payload)
    payload = u16 pet_skill_id | u8 skill_type | i32 first_level | u32 level_count_dup
              | u32 level_count | level_count x 17-byte level entry
              | u32 list_count | list_count x u8

That is Layout 3 (client 1881 on). Layout 2 has no trailing list, and Layout 1
(clients 1261 to 1341) no key prefix either. Full layouts in
docs/file-formats/dbss/petskill_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import PabrOffsetRow, check_payloads_fill_file, parse_bare_offset_rows
from _common.record_reader import RecordReader


_FILE_NAME = "petskill.dbss"
_COUNT = struct.Struct("<I")
_KEY = struct.Struct("<H")
# pet_skill_id, skill_type, first_level, level_count_dup, level_count
_PAYLOAD_HEAD = struct.Struct("<HBiII")
# level_dup, skill_type, level, param_0, param_1
_LEVEL_ENTRY = struct.Struct("<iBiii")


@dataclass(frozen=True)
class SkillLayout:
    """One documented record. `number` is its Layout N in the doc."""

    number: int
    # A copy of pet_skill_id sits in front of the payload.
    has_key_prefix: bool
    has_unknown_list: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]

    @property
    def prefix_size(self) -> int:
        return _KEY.size if self.has_key_prefix else 0


# Newest first.
LAYOUTS = (
    SkillLayout(3, True, True, (ClientRange(1881),)),
    SkillLayout(2, True, False, (ClientRange(1346, 1871),)),
    SkillLayout(1, False, False, (ClientRange(1261, 1341),)),
)


def parse_petskilloffset_records(data: bytes) -> list[dict]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return [
        {"pet_skill_id": row.entry_id, "data_offset": row.offset, "data_size": row.size}
        for row in parse_bare_offset_rows(data)
    ]


def _read_level_entry(reader: RecordReader) -> dict:
    level_dup, skill_type, level, param_0, param_1 = reader.unpack(_LEVEL_ENTRY)
    if level_dup != level:
        raise ValueError(f"petskill level entry keyed {level_dup} holds level {level}")
    return {"skill_type": skill_type, "level": level, "param_0": param_0, "param_1": param_1}


def _read_unknown_list(reader: RecordReader) -> tuple[int, ...]:
    (list_count,) = reader.unpack(_COUNT)
    return reader.unpack(struct.Struct(f"<{list_count}B"))


def _read_payload(data: bytes, offset_row: PabrOffsetRow, layout: SkillLayout) -> list[dict]:
    """The level records of one payload.

    Raises ValueError when the payload does not end where its offset row says,
    which means the layout has changed.
    """
    label = f"pet skill {offset_row.entry_id}"
    # Without a key prefix this reads pet_skill_id itself.
    record_start = offset_row.offset - layout.prefix_size
    if record_start < _COUNT.size:
        raise ValueError(f"{label} starts inside the header")

    reader = RecordReader(data, offset_row.offset, offset_row.offset + offset_row.size, label)
    (key_prefix,) = _KEY.unpack_from(data, record_start)
    pet_skill_id, skill_type, first_level, level_count_dup, level_count = reader.unpack(_PAYLOAD_HEAD)
    levels = [_read_level_entry(reader) for _ in range(level_count)]
    unknown_list = _read_unknown_list(reader) if layout.has_unknown_list else ()
    if not reader.at_end():
        raise ValueError(f"{label} has {reader.remaining()} bytes after its last field")

    shared = {
        "pet_skill_id": pet_skill_id,
        "first_level": first_level,
        "level_count_dup": level_count_dup,
        "level_count": level_count,
        "unknown_list": unknown_list,
        "data_offset": offset_row.offset,
        "data_size": offset_row.size,
        "pet_skill_id_match": key_prefix == pet_skill_id == offset_row.entry_id,
    }
    return [
        {**shared, **level, "skill_type_match": level["skill_type"] == skill_type}
        for level in levels
    ]


def _parse_layout(data: bytes, rows: list[PabrOffsetRow], layout: SkillLayout) -> list[dict]:
    check_payloads_fill_file(rows, data, _FILE_NAME, header_size=_COUNT.size, prefix_size=layout.prefix_size)
    return [record for row in rows for record in _read_payload(data, row, layout)]


def parse_petskill_records(data: bytes, offset_data: bytes) -> list[dict]:
    """One record per skill level, sorted by pet skill ID and level.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    rows = parse_bare_offset_rows(offset_data)
    records = parse_with_layouts(LAYOUTS, _FILE_NAME, lambda layout: _parse_layout(data, rows, layout))
    return sorted(records, key=lambda record: (record["pet_skill_id"], record["level"]))
