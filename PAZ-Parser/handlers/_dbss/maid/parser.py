"""`maid.dbss`: the maids and butlers, their duties and their list icons.

    u32 count | count x (key_prefix | row)
    row = character_key | u32 max_action_index | i64 cool_time
          | 6 x u8 (warehouse in/out, market submit/buy, repair, PC room)
          | u32 skill_0 | u32 skill_1
          | u32 form_count | form_count x (i32 action_index | str16 icon_path)
          | u8 is_maid_chief | u8 is_maid_chief_market

`maidoffset.dbss` points at each row's `character_key`, after the key
prefix, so the walk from the start needs no index. The two keys are u32 in
Layout 5 (client 3561 on) and u16 in the older ones. Layout 3 has no
`is_maid_chief_market`, Layout 2 neither head maid flag, and Layout 1 also no
key prefix. A flag its layout does not have is None. Layouts in
docs/file-formats/dbss/maid_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange, parse_with_layouts
from _common.record_reader import RecordReader


FILE_NAME = "maid.dbss"
OFFSET_FILE = "maidoffset.dbss"

# The u8 flags at +0x0E to +0x13, one per Maid_Table column.
FLAG_FIELDS = (
    "is_able_in_warehouse",
    "is_able_out_warehouse",
    "is_able_submit_market",
    "is_able_buy_market",
    "is_able_repair",
    "pc_room_type",
)
CHIEF_FIELDS = ("is_maid_chief", "is_maid_chief_market")


@dataclass(frozen=True)
class MaidLayout:
    """One documented record shape. `number` is its Layout N in the doc."""

    number: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    # The `struct` code of character_key and its prefix.
    code: str = "H"
    has_key_prefix: bool = True
    # The first of CHIEF_FIELDS, as many as the layout has.
    chief_flags: struct.Struct = struct.Struct("<2B")


# Newest first.
LAYOUTS = (
    MaidLayout(5, (ClientRange(WIDE_KEY_CLIENT),), code="I"),
    MaidLayout(4, (ClientRange(1636, LAST_NARROW_KEY_CLIENT),)),
    MaidLayout(3, (ClientRange(1594, 1628),), chief_flags=struct.Struct("<B")),
    MaidLayout(2, (ClientRange(1346, 1590),), chief_flags=struct.Struct("<")),
    MaidLayout(1, (ClientRange(1267, 1341),), has_key_prefix=False, chief_flags=struct.Struct("<")),
)

_COUNT_SIZE = 4
_ACTION_INDEX = struct.Struct("<i")


def _read_form(reader: RecordReader) -> dict:
    (action_index,) = reader.unpack(_ACTION_INDEX)
    return {"action_index": action_index, "icon_path": reader.text(wide=True)}


def _read_row(reader: RecordReader, row_head: struct.Struct, chief_flags: struct.Struct) -> dict:
    key, max_action_index, cool_time, *rest = reader.unpack(row_head)
    flags, (skill_0, skill_1, form_count) = rest[: len(FLAG_FIELDS)], rest[len(FLAG_FIELDS) :]
    forms = [_read_form(reader) for _ in range(form_count)]
    chiefs = reader.unpack(chief_flags)
    return {
        "character_key": key,
        "max_action_index": max_action_index,
        "cool_time": cool_time,
        **dict(zip(FLAG_FIELDS, flags)),
        "skill_0": skill_0,
        "skill_1": skill_1,
        "forms": forms,
        **dict.fromkeys(CHIEF_FIELDS),
        **dict(zip(CHIEF_FIELDS, chiefs, strict=False)),
    }


def parse_maid_records(data: bytes) -> list[dict]:
    """Every row, in file order, read with the first layout, in client order, that fits.

    Raises ValueError, naming where each layout broke, when none fits: the
    file is shorter than its count, a key prefix differs from its row's
    `character_key`, or the rows do not end at the end of the file.
    """
    if len(data) < _COUNT_SIZE:
        raise ValueError(f"{FILE_NAME} is too short to hold its row count")
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))


def _read_rows(data: bytes, layout: MaidLayout) -> list[dict]:
    key_prefix_struct = struct.Struct(f"<{layout.code}")
    # character_key, max_action_index, cool_time, the six flags, skill_0, skill_1, form_count
    row_head = struct.Struct(f"<{layout.code}Iq6BIII")
    count = u32(data, 0)
    reader = RecordReader(data, _COUNT_SIZE, len(data), FILE_NAME)
    records = []
    for index in range(count):
        key_prefix = reader.unpack(key_prefix_struct)[0] if layout.has_key_prefix else None
        record = _read_row(reader, row_head, layout.chief_flags)
        if key_prefix is not None and record["character_key"] != key_prefix:
            raise ValueError(f"row {index} has key prefix {key_prefix} and character_key {record['character_key']}")
        records.append(record)

    if not reader.at_end():
        raise ValueError(f"{count:,} rows end at 0x{reader.pos:X}, the file is {len(data):,} bytes")
    return records
