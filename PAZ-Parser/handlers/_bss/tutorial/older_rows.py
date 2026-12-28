"""The `tutorial.bss` rows of clients 1710 and 1704, before `tutorial_startevent.bss`.

    Layout 2 (client 1710): u16 tutorial_index | u16 tutorial_type
         | u32 start_condition_ref | u32 complete_condition_ref | u8 start_event_type
         | u32[4] param_value_refs | u32 unknown_1d | u32 title_ref | u32 desc_ref
         | u32 image_path_ref | u32 base_pos_panel_hash | f32[2] pos | f32[2] pan
         | u32 attr | u8 unknown_45 | u8 unknown_46 | f32[2] offset_black_bg
         | f32[2] pos_black_bg | f32[2] size_black_bg | u16 accept_tutorial_type
    Layout 1 (client 1704): u16 tutorial_index | u16 tutorial_type
         | u64 init_event_count | u32[init_event_count] init_event_keys
         | u32 complete_condition_ref | u32 title_ref | u32 desc_ref
         | u32[4] unknown_init_event_keys_0c | u32 base_pos_panel_hash | f32[2] pos
         | f32[2] pan | u32 attr

The records have the keys of the newer rows (`parser.py`) and `OLD_FIELDS`, None
where the row has no such field. `init_event_keys` are `tutorial_initevent.bss`
keys, so they stay out of `start_event_keys`.
"""

from __future__ import annotations

import struct

from _common.pabr_strings import string_at
from _common.record_reader import RecordReader
from .row_keys import read_keys


# The fields only Layouts 2 and 1 have.
OLD_FIELDS = (
    "start_event_type",
    "param_values",
    "unknown_1d",
    "unknown_45",
    "unknown_46",
    "offset_black_bg",
    "pos_black_bg",
    "size_black_bg",
    "init_event_keys",
    "unknown_init_event_keys_0c",
)
# The fields of the newer rows that one or both of the older rows lack.
_NEWER_FIELDS = (
    "start_condition",
    "start_event_keys",
    "image_path",
    "use_skip",
    "accept_tutorial_type",
    "not_input",
    "allow_keys",
    "use_popup",
)
# The parameter strings of a Layout 2 step.
_PARAM_COUNT = 4
# The unnamed string indexes of a Layout 1 step.
_TEXT_COUNT = 4

_INLINE_EVENT_ROW = struct.Struct("<HHIIB4II4I2f2fIBB2f2f2fH")
_INIT_EVENT_HEAD = struct.Struct("<HHQ")
_INIT_EVENT_BODY = struct.Struct("<3I4II2f2fI")


def read_inline_event_row(reader: RecordReader, strings: list[str]) -> dict:
    """A step of Layout 2, which holds its one start event itself."""
    tutorial_index, tutorial_type, start_condition, complete_condition, start_event_type, *rest = reader.unpack(
        _INLINE_EVENT_ROW
    )
    params, rest = rest[:_PARAM_COUNT], rest[_PARAM_COUNT:]
    unknown_1d, title, desc, image_path, base_pos_panel_hash, *rest = rest
    pos_x, pos_y, pan_x, pan_y, attr, unknown_45, unknown_46, *black_bg, accept_tutorial_type = rest
    return {
        **dict.fromkeys((*_NEWER_FIELDS, *OLD_FIELDS)),
        "tutorial_type": tutorial_type,
        "tutorial_index": tutorial_index,
        "start_condition": string_at(strings, start_condition),
        "complete_condition": string_at(strings, complete_condition),
        "start_event_type": start_event_type,
        "param_values": [string_at(strings, param) for param in params],
        "unknown_1d": unknown_1d,
        "title_kr": string_at(strings, title),
        "desc_kr": string_at(strings, desc),
        "image_path": string_at(strings, image_path),
        "base_pos_panel_hash": base_pos_panel_hash,
        "pos": [pos_x, pos_y],
        "pan": [pan_x, pan_y],
        "attr": attr,
        "unknown_45": unknown_45,
        "unknown_46": unknown_46,
        "offset_black_bg": black_bg[0:2],
        "pos_black_bg": black_bg[2:4],
        "size_black_bg": black_bg[4:6],
        "accept_tutorial_type": accept_tutorial_type,
    }


def read_init_event_row(reader: RecordReader, strings: list[str]) -> dict:
    """A step of Layout 1, which lists `tutorial_initevent.bss` keys."""
    tutorial_index, tutorial_type, event_count = reader.unpack(_INIT_EVENT_HEAD)
    init_event_keys = read_keys(reader, event_count, "tutorial.bss init event")
    complete_condition, title, desc, *rest = reader.unpack(_INIT_EVENT_BODY)
    texts, rest = rest[:_TEXT_COUNT], rest[_TEXT_COUNT:]
    base_pos_panel_hash, pos_x, pos_y, pan_x, pan_y, attr = rest
    return {
        **dict.fromkeys((*_NEWER_FIELDS, *OLD_FIELDS)),
        "tutorial_type": tutorial_type,
        "tutorial_index": tutorial_index,
        "init_event_keys": init_event_keys,
        "complete_condition": string_at(strings, complete_condition),
        "title_kr": string_at(strings, title),
        "desc_kr": string_at(strings, desc),
        "unknown_init_event_keys_0c": [string_at(strings, text) for text in texts],
        "base_pos_panel_hash": base_pos_panel_hash,
        "pos": [pos_x, pos_y],
        "pan": [pan_x, pan_y],
        "attr": attr,
    }
