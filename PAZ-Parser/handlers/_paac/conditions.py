"""Condition Records and Condition Sets of an action chart.

A chart's Condition Records are the transitions of its actions: an Action's
`transition_indexes` name them in the order the client tries them, and a
record's `target_action` is the action it leads to. Each Condition Set holds
a u16 list and a list of 16-byte Extra Conditions (kind, operand, compare
operator, value). Field names are the doc's
(docs/file-formats/other/actionchart_paac.md).
"""

from __future__ import annotations

import struct

from .events import skip_condition_set
from .reader import ChartReader

# Extra Condition: u8 kind, 3 bytes, u32 operand, u8 operator, 3 bytes, u32 value.
_EXTRA_CONDITION = struct.Struct("<B3sIB3sI")
_BYTE_LISTS = 2
_UNKNOWN_EXTRA_SIZE = 12

# Kinds whose operand is a packed quest key (quest.dbss `packed_quest_id`).
QUEST_STATE_KIND = 0x61
QUEST_IN_PROGRESS_KIND = 0x62
# The compare operator of an Extra Condition, by its value.
OPERATORS = ("==", "!=", ">", "<", ">=", "<=")


def decode_extra_condition(entry: bytes) -> dict:
    """One 16-byte Extra Condition of a Condition Set's `extra_condition_list`."""
    kind, unknown_01, operand, operator, unknown_09, value = _EXTRA_CONDITION.unpack(entry)
    return {
        "kind": kind,
        "unknown_01": unknown_01.hex(),
        "operand": operand,
        "operator": operator,
        "unknown_09": unknown_09.hex(),
        "value": value,
    }


def operator_text(operator: int) -> str:
    """`==` for 0 and so on, or `op<n>` for a value the doc has no meaning for."""
    return OPERATORS[operator] if operator < len(OPERATORS) else f"op{operator}"


def read_condition_set(reader: ChartReader) -> dict:
    """A Condition Set with its lists kept. `skip_condition_set()` walks the same bytes."""
    has_list, has_extra_list = reader.u32(), reader.u32()
    condition_list = [reader.u16() for _ in range(reader.count())] if has_list else []
    extra = [decode_extra_condition(reader.raw(_EXTRA_CONDITION.size)) for _ in range(reader.count())] if has_extra_list else []
    return {"condition_list": condition_list, "extra_condition_list": extra}


def _skip_byte_sets(reader: ChartReader) -> None:
    if reader.u8():
        for _ in range(_BYTE_LISTS):
            if reader.u32():
                reader.raw(reader.count())


def _skip_record_tail(reader: ChartReader) -> None:
    if reader.u8():
        reader.raw(_UNKNOWN_EXTRA_SIZE)
    reader.block()


def read_condition_record(reader: ChartReader) -> dict:
    """A Condition Record: its sets and the action it leads to."""
    _skip_byte_sets(reader)
    sets = [read_condition_set(reader) for _ in range(reader.u8())]
    record = {"target_action": reader.string(), "unknown_str_ref_b": reader.string(), "sets": sets}
    _skip_record_tail(reader)
    return record


def skip_condition_record(reader: ChartReader) -> None:
    """Walk a Condition Record without keeping it, for the shared tables file the handler takes no records from."""
    _skip_byte_sets(reader)
    for _ in range(reader.u8()):
        skip_condition_set(reader)
    reader.raw(8)  # target_action, unknown_str_ref_b
    _skip_record_tail(reader)
