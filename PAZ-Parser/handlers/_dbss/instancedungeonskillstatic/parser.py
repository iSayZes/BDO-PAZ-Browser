"""`instancedungeonskillstatic.dbss`: the quick slot description of each instance dungeon skill.

    u32 count | count x (u32 skill_key | str16 description_kr | u32 text_no)

`skill_key` is `skill_no << 16 | level`. Clients from 2243 on ship the count
`0` and no records. That is Layout 3 in
docs/file-formats/dbss/instancedungeonskillstatic_dbss.md. The records of
Layout 2 (clients 1280 to 1341) have no `skill_key`, those of Layout 1 (client
1276) also no `text_no`: there only the index names the skill.
`instancedungeonskillstaticoffset.dbss` holds bare u32-keyed index rows that
point at each record's text.
"""

from __future__ import annotations

import struct
from collections.abc import Mapping
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_offset import parse_bare_u32_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "instancedungeonskillstatic.dbss"
OFFSET_FILE = "instancedungeonskillstaticoffset.dbss"
KEY_FIELD = "skill_key"

_U32 = struct.Struct("<I")


@dataclass(frozen=True)
class RecordLayout:
    """One documented Skill Static Record shape. `number` is its Layout N in the doc."""

    number: int
    has_skill_key: bool
    has_text_no: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    RecordLayout(3, has_skill_key=True, has_text_no=True, clients=(ClientRange(1346),)),
    RecordLayout(2, has_skill_key=False, has_text_no=True, clients=(ClientRange(1280, 1341),)),
    RecordLayout(1, has_skill_key=False, has_text_no=False, clients=(ClientRange(1276, 1276),)),
)


def _read_record(reader: RecordReader, layout: RecordLayout, index_keys: Mapping[int, int]) -> dict:
    skill_key = reader.unpack(_U32)[0] if layout.has_skill_key else index_keys.get(reader.pos)
    description_kr = reader.text(wide=True)
    text_no = reader.unpack(_U32)[0] if layout.has_text_no else None
    return {KEY_FIELD: skill_key, "description_kr": description_kr, "text_no": text_no}


def parse_instancedungeonskillstatic_records(data: bytes, offset_data: bytes | None = None) -> list[dict]:
    """Every record in file order, read with the first layout that fits; none for the empty table of the live client.

    A Layout 1 or 2 record takes its `skill_key` from the index `offset_data`
    and has None without it. Raises ValueError, naming where each layout
    broke, when in every layout a record runs past the file or bytes follow
    the last one.
    """
    index_keys = {row.offset: row.entry_id for row in parse_bare_u32_offset_rows(offset_data)} if offset_data else {}
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_counted_records(data, lambda reader: _read_record(reader, layout, index_keys), FILE_NAME),
    )
