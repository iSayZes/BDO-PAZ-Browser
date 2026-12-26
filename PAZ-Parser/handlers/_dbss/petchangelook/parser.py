"""`petchangelook.dbss`: the looks a pet can change to, per look key.

    u32 count | Record[count]
    Record: u16 key_prefix | Payload
    Payload: u16 change_look_key | u32 look_count | Look[look_count]
    Look: u32 action_index | str8 icon_path | str8 icon_path_1 | str8 icon_path_2
          | u16 skill_level | u16 skill_no | u8 unknown_icon_path_2_04
          | str16 skin_name_kr | u8 unknown_skin_name_kr_00 | bytes[3] unknown_skin_name_kr_01

`petchangelookoffset.dbss` is a bare u16-keyed offset table into it (u32
count, then u16 key, u32 offset, u32 size per row); each offset points at the
payload, past the key prefix. That is Layout 5 (client 3458 on). The older
layouts store less, and their records hold None for what is missing:

    Layout 4 (clients 3418 to 3454): the look ends after unknown_icon_path_2_04
    Layout 3 (clients 1433 to 3412): the look ends after skill_no
    Layout 2 (clients 1346 to 1430): the look ends after icon_path_2
    Layout 1 (clients 1261 to 1341): as Layout 2, and the record has no key_prefix

Nothing in the file names its layout, so it is read with the first layout, in
client order, that reads it to the last byte. The parser walks the main file
without the offset table. Full layouts in
docs/file-formats/dbss/petchangelook_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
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
# The fields a look of an older layout lacks. They are None there.
_OPTIONAL_FIELDS = (
    "skill_level",
    "skill_no",
    "unknown_icon_path_2_04",
    "skin_name_kr",
    "unknown_skin_name_kr_00",
    "unknown_skin_name_kr_01",
)


@dataclass(frozen=True)
class LookLayout:
    """One documented Record and Look shape. `number` is its Layout N in the doc."""

    number: int
    # A copy of change_look_key sits in front of the payload.
    has_key_prefix: bool
    # The look stores skill_level and skill_no after its icons.
    has_skill: bool
    # The look stores unknown_icon_path_2_04 after the skill.
    has_skill_flag: bool
    # The look ends with the skin name and the 4 bytes after it.
    has_skin_name: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    LookLayout(5, True, True, True, True, (ClientRange(3458),)),
    LookLayout(4, True, True, True, False, (ClientRange(3418, 3454),)),
    LookLayout(3, True, True, False, False, (ClientRange(1433, 3412),)),
    LookLayout(2, True, False, False, False, (ClientRange(1346, 1430),)),
    LookLayout(1, False, False, False, False, (ClientRange(1261, 1341),)),
)


def _read_optional_fields(reader: RecordReader, layout: LookLayout) -> dict:
    """The fields after the icons, None where the layout does not store them."""
    fields: dict[str, int | str | None] = dict.fromkeys(_OPTIONAL_FIELDS)
    if layout.has_skill:
        fields["skill_level"], fields["skill_no"] = reader.unpack(_SKILL)
    if layout.has_skill_flag:
        (fields["unknown_icon_path_2_04"],) = reader.unpack(_U8)
    if layout.has_skin_name:
        fields["skin_name_kr"] = reader.text(wide=True)
        fields["unknown_skin_name_kr_00"], tail = reader.unpack(_TAIL)
        fields["unknown_skin_name_kr_01"] = tail.hex(" ")
    return fields


def _read_look(
    reader: RecordReader, layout: LookLayout, change_look_key: int, look_count: int, look_index: int
) -> dict:
    (action_index,) = reader.unpack(_ACTION_INDEX)
    icon_path = reader.text(wide=False)
    icon_path_1 = reader.text(wide=False)
    icon_path_2 = reader.text(wide=False)
    return {
        "change_look_key": change_look_key,
        "look_count": look_count,
        "look_index": look_index,
        "action_index": action_index,
        "icon_path": icon_path,
        "icon_path_1": icon_path_1,
        "icon_path_2": icon_path_2,
        **_read_optional_fields(reader, layout),
    }


def _read_layout(data: bytes, layout: LookLayout) -> list[dict]:
    reader = RecordReader(data, _COUNT_SIZE, len(data), FILE_NAME)
    looks: list[dict] = []
    for _ in range(u32(data, 0)):
        key_prefix = reader.unpack(_KEY)[0] if layout.has_key_prefix else None
        change_look_key, look_count = reader.unpack(_PAYLOAD_HEAD)
        if key_prefix is not None and change_look_key != key_prefix:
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

    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_layout(data, layout))


def parse_petchangelookoffset_records(data: bytes) -> list[dict]:
    """Every index row: the look key, where its payload starts and its size.

    Raises ValueError on a count the file cannot hold.
    """
    return [
        {"change_look_key": row.entry_id, "offset": row.offset, "size": row.size}
        for row in parse_bare_offset_rows(data)
    ]
