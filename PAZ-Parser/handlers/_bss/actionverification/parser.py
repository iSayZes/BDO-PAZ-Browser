"""`actionverification.bss`: action name hashes and `AbleCallTime` per character key.

    PABR | u32 count | count x (character_key | u32 action_count
    | action_count x (u32 action_hash | u32 able_call_time))
    | string table (0 strings) | u32 string_table_start | u32 0

`character_key` is a u32 in Layout 3 (client 3561 on) and a u16 in Layout 2.
Layouts in docs/file-formats/bss/actionverification_bss.md. Its Layout 1
(client 1230 and older) is not read.
"""

from __future__ import annotations

import struct

from _common.binary import u32
from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, check_rows_end, checked_string_table_start


FILE_NAME = "actionverification.bss"

LAYOUTS = character_key_layouts(3, first_client=1280)

_COUNT_OFFSET = 4
_ACTION = struct.Struct("<II")


def parse_actionverification_records(data: bytes) -> list[dict]:
    """One record per action, in file order, each with its character key, read
    with the first layout, in client order, that fits.

    Raises ValueError on a missing magic or trailer, or when under every layout
    a character runs past the string table or the characters do not end where
    it starts.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_actions(data, struct.Struct(f"<{layout.code}I")))


def _read_actions(data: bytes, character_head: struct.Struct) -> list[dict]:
    rows_end = checked_string_table_start(data, FILE_NAME)
    pos = HEADER_SIZE
    records: list[dict] = []
    for index in range(u32(data, _COUNT_OFFSET)):
        if pos + character_head.size > rows_end:
            raise ValueError(f"{FILE_NAME}: character {index} at 0x{pos:X} runs past the characters")
        character_key, action_count = character_head.unpack_from(data, pos)
        actions_start = pos + character_head.size
        pos = actions_start + action_count * _ACTION.size
        if pos > rows_end:
            raise ValueError(
                f"{FILE_NAME}: character {character_key} has {action_count} actions, "
                "past the end of the characters"
            )
        records.extend(
            {"character_key": character_key, "action_hash": action_hash, "able_call_time": able_call_time}
            for action_hash, able_call_time in _ACTION.iter_unpack(data[actions_start:pos])
        )
    check_rows_end(data, pos, f"{FILE_NAME} characters")
    return records
