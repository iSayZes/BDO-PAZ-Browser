"""`yachthandrank.bss`: the hand ranks (scoring combinations) of Yar!.

    PABR | u32 count | count x row | string table | u32 string_table_start | u32 0

    row: u32 hand_rank_key | u8 hand_type
         | u64 target_symbol_count | u8[target_symbol_count] target_symbols
         | u64 target_eye_count | u8[target_eye_count] target_eyes
         | u32 target_count | u32 straight_count | u8 is_full_house
         | u8 is_two_pair | u32 made_point | u8 is_sum_point
         | u32 icon_texture_index | u32 name_kr_index | u32 desc_kr_index

The three indexes point into the string table. Layout in
docs/file-formats/bss/yachthandrank_bss.md.
"""

from __future__ import annotations

import struct

from _common.binary import u32
from _common.pabr_strings import HEADER_SIZE, check_rows_end, checked_string_table_start, read_string_table, string_at
from _common.record_reader import RecordReader


FILE_NAME = "yachthandrank.bss"
_COUNT_OFFSET = 4

_HEAD = struct.Struct("<IB")
_LIST_COUNT = struct.Struct("<Q")
_TAIL = struct.Struct("<IIBBIBIII")


def _read_bytes(reader: RecordReader) -> list[int]:
    """A u64 count, then that many u8 values."""
    (count,) = reader.unpack(_LIST_COUNT)
    if count > reader.remaining():
        raise ValueError(f"{FILE_NAME} list of {count:,} values at 0x{reader.pos:X} runs past the string table")
    return list(reader.unpack(struct.Struct(f"<{count}B")))


def _read_row(reader: RecordReader, strings: list[str]) -> dict:
    hand_rank_key, hand_type = reader.unpack(_HEAD)
    target_symbols = _read_bytes(reader)
    target_eyes = _read_bytes(reader)
    (
        target_count, straight_count, is_full_house, is_two_pair, made_point, is_sum_point,
        icon_texture_index, name_kr_index, desc_kr_index,
    ) = reader.unpack(_TAIL)
    return {
        "hand_rank_key": hand_rank_key,
        "hand_type": hand_type,
        "target_symbols": target_symbols,
        "target_eyes": target_eyes,
        "target_count": target_count,
        "straight_count": straight_count,
        "is_full_house": is_full_house,
        "is_two_pair": is_two_pair,
        "made_point": made_point,
        "is_sum_point": is_sum_point,
        "icon_texture_index": icon_texture_index,
        "icon_texture": string_at(strings, icon_texture_index),
        "name_kr_index": name_kr_index,
        "name_kr": string_at(strings, name_kr_index),
        "desc_kr_index": desc_kr_index,
        "desc_kr": string_at(strings, desc_kr_index),
    }


def parse_yachthandrank_records(data: bytes) -> list[dict]:
    """Every hand rank in file order, its strings read from the string table.

    Raises ValueError on a bad magic, rows that do not end where the string
    table starts, or a string that runs past the table.
    """
    end = checked_string_table_start(data, FILE_NAME)
    strings = read_string_table(data)
    reader = RecordReader(data, HEADER_SIZE, end, FILE_NAME)
    records = [_read_row(reader, strings) for _ in range(u32(data, _COUNT_OFFSET))]
    check_rows_end(data, reader.pos, f"{FILE_NAME} rows")
    return records
