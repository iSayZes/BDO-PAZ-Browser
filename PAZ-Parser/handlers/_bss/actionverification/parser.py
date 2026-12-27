"""`actionverification.bss`: action name hashes and `AbleCallTime` per character key.

    PABR | u32 count | count x (character_key | u32 action_count
    | action_count x (u32 action_hash | u32 able_call_time))
    | string table (0 strings) | u32 string_table_start | u32 0

`character_key` is a u32 in Layout 3 (client 3561 on) and a u16 in Layout 2
(clients 1280 to 3537). Layout 1 (clients 1220 to 1230) has one action per
character and no action hash:

    count x (u32 unknown_00 | u32 unknown_04 | u32 character_key | u32 able_call_time)

A field its layout does not have is None. Layouts in
docs/file-formats/bss/actionverification_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass
from functools import partial

from _common.binary import u32
from _common.character_key import character_key_layouts
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, check_rows_end, checked_string_table_start, fixed_row_offsets


FILE_NAME = "actionverification.bss"

_COUNT_OFFSET = 4
_ACTION = struct.Struct("<II")
_SINGLE_ACTION = struct.Struct("<4I")


def _action_record(
    character_key: int,
    action_hash: int | None,
    able_call_time: int,
    unknown_00: int | None = None,
    unknown_04: int | None = None,
) -> dict:
    return {
        "character_key": character_key,
        "action_hash": action_hash,
        "able_call_time": able_call_time,
        "unknown_00": unknown_00,
        "unknown_04": unknown_04,
    }


def _read_actions(data: bytes, character_head: struct.Struct) -> list[dict]:
    """The actions of Layouts 3 and 2, whose characters start with `character_head`."""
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
            _action_record(character_key, action_hash, able_call_time)
            for action_hash, able_call_time in _ACTION.iter_unpack(data[actions_start:pos])
        )
    check_rows_end(data, pos, f"{FILE_NAME} characters")
    return records


def _read_single_actions(data: bytes) -> list[dict]:
    """The rows of Layout 1, one action without a hash each."""
    records = []
    for start in fixed_row_offsets(data, _SINGLE_ACTION.size, FILE_NAME):
        unknown_00, unknown_04, character_key, able_call_time = _SINGLE_ACTION.unpack_from(data, start)
        records.append(_action_record(character_key, None, able_call_time, unknown_00, unknown_04))
    return records


@dataclass(frozen=True)
class ActionLayout:
    """One documented file shape. `number` is its Layout N in the doc."""

    number: int
    read: Callable[[bytes], list[dict]]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    *(
        ActionLayout(
            layout.number,
            partial(_read_actions, character_head=struct.Struct(f"<{layout.code}I")),
            layout.clients,
        )
        for layout in character_key_layouts(3, first_client=1280)
    ),
    ActionLayout(1, _read_single_actions, (ClientRange(1220, 1230),)),
)


def parse_actionverification_records(data: bytes) -> list[dict]:
    """One record per action, in file order, each with its character key, read
    with the first layout, in client order, that fits.

    Raises ValueError on a missing magic or trailer, or when under every layout
    a character runs past the string table or the characters do not end where
    it starts.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: layout.read(data))
