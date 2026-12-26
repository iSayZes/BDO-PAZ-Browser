"""`intimacyinfo.bss`: what an NPC offers at an amity level (the dialog's amity list).

    PABR | u32 row_count | row_count x row | u32 string_count (0)
    | u32 table_start | u32 0
    row: character_key | u32 info_count | info_count x info
    info: character_key | i32 intimacy | u32 type_index
         | u32 operator_type | u32 knowledge_key
         | u16 quest_group and u16 quest_id (type 0), u32 shop_list_index
           (type 1) or u32 dialog_index (other types)
         | i32 option_index

`character_key` is a u32 in Layout 4 (client 3561 on), which makes an info 28
bytes, and a u16 before. Layout 3 (clients 845 to 3537) has 26-byte infos.
Layout 2 has no PABR frame and stores the texts:

    u32 row_count | row_count x row | 6 x str8 type names
    info: u16 character_key | i32 intimacy | u32 type_index | u32 operator_type
         | str8 type_description (UTF-8) | str16 condition | u32 knowledge_key

Layout 1 is Layout 2 with rows of only u32 info_count and infos. Layouts in
docs/file-formats/bss/intimacyinfo_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, check_rows_end, checked_string_table_start
from _common.record_reader import RecordReader


FILE_NAME = "intimacyinfo.bss"
KEY_FIELD = "character_key"
# CppEnums.IntimacyInformationTypeInfo values. A quest entry names a quest, a
# shop entry one of the NPC's shops, every other one an option of a dialog.
QUEST_TYPE = 0
SHOP_TYPE = 1
_TYPE_COUNT = 6

_COUNT = struct.Struct("<I")
_TEXT_LENGTH = struct.Struct("<Q")


@dataclass(frozen=True)
class IntimacyLayout:
    """One documented file shape. `number` is its Layout N in the doc."""

    number: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]
    # `struct` code of the character keys.
    key_code: str = "H"
    # The PABR frame, whose infos hold numbers where the older files hold texts.
    is_pabr: bool = True
    has_row_key: bool = True


# Newest first.
LAYOUTS = (
    IntimacyLayout(4, (ClientRange(WIDE_KEY_CLIENT),), key_code="I"),
    IntimacyLayout(3, (ClientRange(845, LAST_NARROW_KEY_CLIENT),)),
    IntimacyLayout(2, (ClientRange(517, 794),), is_pabr=False),
    IntimacyLayout(1, (ClientRange(435, 510),), is_pabr=False, has_row_key=False),
)


def _info(values: tuple) -> dict:
    character_key, intimacy, type_index, operator_type, knowledge_key, target, option_index = values
    info = {
        "character_key": character_key,
        "intimacy": intimacy,
        "type_index": type_index,
        "operator_type": operator_type,
        "knowledge_key": knowledge_key,
    }
    return {**info, **_target_fields(type_index, target), "option_index": option_index}


def _target_fields(type_index: int, target: int) -> dict:
    if type_index == QUEST_TYPE:
        return {"quest_group": target & 0xFFFF, "quest_id": target >> 16}
    if type_index == SHOP_TYPE:
        return {"shop_list_index": target}
    return {"dialog_index": target}


def parse_intimacyinfo_records(data: bytes) -> list[dict]:
    """One record per NPC, with its amity entries in file order.

    Entries of Layouts 1 and 2 hold `type_description` and `condition` and no
    quest, dialog or option. Raises ValueError when under no layout the rows
    end where they should.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: _read_rows(data, layout.key_code) if layout.is_pabr else _read_text_rows(data, layout.has_row_key),
    )


def _read_rows(data: bytes, key_code: str) -> list[dict]:
    end = checked_string_table_start(data, FILE_NAME)
    row_head = struct.Struct(f"<{key_code}I")
    info = struct.Struct(f"<{key_code}iIIIIi")
    reader = RecordReader(data, HEADER_SIZE, end, FILE_NAME)
    records = []
    for _ in range(struct.unpack_from("<I", data, 4)[0]):
        character_key, info_count = reader.unpack(row_head)
        infos = [_info(reader.unpack(info)) for _ in range(info_count)]
        records.append({KEY_FIELD: character_key, "infos": infos})
    check_rows_end(data, reader.pos, f"{FILE_NAME} rows")
    return records


def _utf8_text(reader: RecordReader) -> str:
    (length,) = reader.unpack(_TEXT_LENGTH)
    if length > reader.remaining():
        raise ValueError(f"{FILE_NAME} text of {length:,} bytes at 0x{reader.pos:X} runs past the file")
    return reader.unpack(struct.Struct(f"{length}s"))[0].decode("utf-8", errors="replace")


def _read_text_info(reader: RecordReader) -> dict:
    character_key, intimacy, type_index, operator_type = reader.unpack(struct.Struct("<HiII"))
    type_description = _utf8_text(reader)
    condition = reader.text(wide=True)
    (knowledge_key,) = reader.unpack(_COUNT)
    return {
        "character_key": character_key,
        "intimacy": intimacy,
        "type_index": type_index,
        "operator_type": operator_type,
        "type_description": type_description,
        "condition": condition,
        "knowledge_key": knowledge_key,
    }


def _read_text_rows(data: bytes, has_row_key: bool) -> list[dict]:
    """The rows of the files without a PABR frame. Without a row key, the infos name the NPC."""
    reader = RecordReader(data, 0, len(data), FILE_NAME)
    records = []
    for _ in range(reader.unpack(_COUNT)[0]):
        row_key = reader.unpack(struct.Struct("<H"))[0] if has_row_key else None
        infos = [_read_text_info(reader) for _ in range(reader.unpack(_COUNT)[0])]
        if not infos and row_key is None:
            raise ValueError(f"{FILE_NAME} row at 0x{reader.pos:X} has no info to name its NPC")
        records.append({KEY_FIELD: infos[0]["character_key"] if row_key is None else row_key, "infos": infos})
    for _ in range(_TYPE_COUNT):
        _utf8_text(reader)
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME} ends {reader.remaining()} bytes before the last byte")
    return records
