"""`petchangelook.dbss`: the looks a pet can change to, per look key.

    u32 count | Record[count]
    Record: u16 key_prefix | Payload
    Payload: u16 change_look_key | u32 look_count | Look[look_count]
    Look: u32 action_index | str8 icon_path | str8 icon_path_1 | str8 icon_path_2
          | u16 skill_level | u16 skill_no | u8 unknown_icon_path_2_04
          | str16 skin_name_kr | u8 unknown_skin_name_kr_00 | bytes[3] unknown_skin_name_kr_01

`petchangelookoffset.dbss` is a bare u16-keyed offset table into it (u32
count, then u16 key, u32 offset, u32 size per row); each offset points at the
payload, past the key prefix. That is Layout 2 (client 3458 on). A Layout 1
look (clients 1433 to 3412) ends after `skill_no`, and its records hold None
for the fields it does not store. Nothing in the file names its layout, so it
is read with the first layout, in client order, that reads it to the last
byte. The parser walks the main file without the offset table. Full layout in
docs/file-formats/dbss/petchangelook_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, client_order
from _common.pabr_offset import parse_bare_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "petchangelook.dbss"
OFFSET_FILE = "petchangelookoffset.dbss"

_COUNT_SIZE = 4
KEY_PREFIX_SIZE = 2
_KEY = struct.Struct("<H")
_PAYLOAD_HEAD = struct.Struct("<HI")
_ACTION_INDEX = struct.Struct("<I")
# skill_level, skill_no
_SKILL = struct.Struct("<HH")
_U8 = struct.Struct("<B")
# unknown_skin_name_kr_00, then the 3 bytes of unknown_skin_name_kr_01
_TAIL = struct.Struct("<B3s")
# The Layout 2 fields after skill_no, None on a Layout 1 look.
_LAYOUT_2_FIELDS = ("unknown_icon_path_2_04", "skin_name_kr", "unknown_skin_name_kr_00", "unknown_skin_name_kr_01")


@dataclass(frozen=True)
class LookLayout:
    """One documented Look shape. `number` is its Layout N in the doc."""

    number: int
    # The look stores the skin name and the bytes around it after skill_no.
    has_skin_name: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 3458 added the skin name and three fields around it.
LAYOUTS = (
    LookLayout(2, True, (ClientRange(3458),)),
    LookLayout(1, False, (ClientRange(1433, 3412),)),
)


def _read_skin_name(reader: RecordReader) -> dict:
    (unknown_icon_path_2_04,) = reader.unpack(_U8)
    skin_name_kr = reader.text(wide=True)
    unknown_skin_name_kr_00, unknown_skin_name_kr_01 = reader.unpack(_TAIL)
    return {
        "unknown_icon_path_2_04": unknown_icon_path_2_04,
        "skin_name_kr": skin_name_kr,
        "unknown_skin_name_kr_00": unknown_skin_name_kr_00,
        "unknown_skin_name_kr_01": unknown_skin_name_kr_01.hex(" "),
    }


def _read_look(
    reader: RecordReader, layout: LookLayout, change_look_key: int, look_count: int, look_index: int
) -> dict:
    (action_index,) = reader.unpack(_ACTION_INDEX)
    icon_path = reader.text(wide=False)
    icon_path_1 = reader.text(wide=False)
    icon_path_2 = reader.text(wide=False)
    skill_level, skill_no = reader.unpack(_SKILL)
    skin_name = _read_skin_name(reader) if layout.has_skin_name else dict.fromkeys(_LAYOUT_2_FIELDS)
    return {
        "change_look_key": change_look_key,
        "look_count": look_count,
        "look_index": look_index,
        "action_index": action_index,
        "icon_path": icon_path,
        "icon_path_1": icon_path_1,
        "icon_path_2": icon_path_2,
        "skill_level": skill_level,
        "skill_no": skill_no,
        **skin_name,
    }


def _read_layout(data: bytes, layout: LookLayout) -> list[dict]:
    reader = RecordReader(data, _COUNT_SIZE, len(data), FILE_NAME)
    looks: list[dict] = []
    for _ in range(u32(data, 0)):
        (key_prefix,) = reader.unpack(_KEY)
        change_look_key, look_count = reader.unpack(_PAYLOAD_HEAD)
        if change_look_key != key_prefix:
            raise ValueError(f"look key {change_look_key} at 0x{reader.pos:X} follows key prefix {key_prefix}")
        looks += [_read_look(reader, layout, change_look_key, look_count, index) for index in range(look_count)]
    if not reader.at_end():
        raise ValueError(f"{reader.remaining():,} bytes left after the last record of {FILE_NAME}")
    return looks


def parse_petchangelook_records(data: bytes) -> list[dict]:
    """One record per look, in file order, each with its look key and its place in the key's list.

    Read with the first layout (in client order) that reads the file to its
    last byte. Raises ValueError, naming where each layout broke, when none
    fits: a record runs past the file, its key prefix differs from its key,
    or bytes are left after the last record.
    """
    if len(data) < _COUNT_SIZE:
        raise ValueError(f"{FILE_NAME} is too short to hold its record count")

    breaks: list[str] = []
    for layout in client_order(LAYOUTS, lambda layout: layout.clients):
        try:
            return _read_layout(data, layout)
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
    raise ValueError(f"{FILE_NAME} fits no known layout ({'; '.join(breaks)})")


def parse_petchangelookoffset_records(data: bytes) -> list[dict]:
    """Every index row: the look key, where its payload starts and its size.

    Raises ValueError on a count the file cannot hold.
    """
    return [
        {"change_look_key": row.entry_id, "offset": row.offset, "size": row.size}
        for row in parse_bare_offset_rows(data)
    ]
