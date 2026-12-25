"""`instancefieldscript.dbss`: the stages of each instance field, and its offset companion.

    u32 field_count | per field: u32 stage_count | stage_count x Stage
    Stage: u16 instance_mode | u16 instance_type | u32 instance_field_type_index
           | str16 ui_name_kr | str16 ui_simple_name_kr | u16 need_life_point
           | the knowledge of the stage | u8 is_not_open | u8 is_not_direct_enter
           | u32 need_coupon_for_enter | u32 unknown_end

A str16 is a u64 length and that many UTF-16LE code units. Three layouts
store the knowledge differently:

    3 (clients 1311 to 3203)  u64 need_knowledge_count | u32[] need_knowledge_for_clear
    2 (clients 1280 to 1309)  u32 unknown_ui_simple_name_kr_02 | u32 unknown_ui_simple_name_kr_06
    1 (client 1276)           as Layout 2, without unknown_end

    instancefieldscriptoffset.dbss: u32 field_count
    | per field: u16 instance_mode | u16 instance_type | u32 stage_count
                 | stage_count x (u32 instance_field_type_index | u32 offset | u32 size)

Full layout in docs/file-formats/dbss/instancefieldscript_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records, read_counted_structs
from _common.record_reader import RecordReader


FILE_NAME = "instancefieldscript.dbss"
OFFSET_FILE = "instancefieldscriptoffset.dbss"

_U32 = struct.Struct("<I")
_U64 = struct.Struct("<Q")
_STAGE_KEY = struct.Struct("<HHI")
_LIFE_POINT = struct.Struct("<H")
_FLAGS_AND_COUPON = struct.Struct("<BBI")
_UNKNOWN_KNOWLEDGE = struct.Struct("<II")
_KNOWLEDGE_FIELD = "knowledge_key"
_OFFSET_FIELD_KEY = struct.Struct("<HH")
_OFFSET_ROW = struct.Struct("<III")
_OFFSET_ROW_FIELDS = ("instance_field_type_index", "data_offset", "data_size")


@dataclass(frozen=True)
class ScriptLayout:
    """One documented stage shape. `number` is its Layout N in the doc."""

    number: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]
    has_knowledge_list: bool
    has_end: bool


# Newest first.
LAYOUTS: tuple[ScriptLayout, ...] = (
    ScriptLayout(3, (ClientRange(1311, 3203),), has_knowledge_list=True, has_end=True),
    ScriptLayout(2, (ClientRange(1280, 1309),), has_knowledge_list=False, has_end=True),
    ScriptLayout(1, (ClientRange(1276, 1276),), has_knowledge_list=False, has_end=False),
)


def _read_knowledge(reader: RecordReader, layout: ScriptLayout) -> dict:
    """The knowledge of a stage. The two values of the older layouts are not confirmed, so their list is None."""
    if layout.has_knowledge_list:
        items = read_counted_structs(reader, _U32, (_KNOWLEDGE_FIELD,), f"{FILE_NAME} knowledge", _U64)
        return {
            "need_knowledge_for_clear": [item[_KNOWLEDGE_FIELD] for item in items],
            "unknown_ui_simple_name_kr_02": None,
            "unknown_ui_simple_name_kr_06": None,
        }
    first, second = reader.unpack(_UNKNOWN_KNOWLEDGE)
    return {
        "need_knowledge_for_clear": None,
        "unknown_ui_simple_name_kr_02": first,
        "unknown_ui_simple_name_kr_06": second,
    }


def _read_stage(reader: RecordReader, layout: ScriptLayout) -> dict:
    instance_mode, instance_type, index = reader.unpack(_STAGE_KEY)
    names = {"ui_name_kr": reader.text(wide=True), "ui_simple_name_kr": reader.text(wide=True)}
    (need_life_point,) = reader.unpack(_LIFE_POINT)
    knowledge = _read_knowledge(reader, layout)
    is_not_open, is_not_direct_enter, need_coupon = reader.unpack(_FLAGS_AND_COUPON)
    return {
        "instance_mode": instance_mode,
        "instance_type": instance_type,
        "instance_field_type_index": index,
        **names,
        "need_life_point": need_life_point,
        **knowledge,
        "is_not_open": is_not_open,
        "is_not_direct_enter": is_not_direct_enter,
        "need_coupon_for_enter": need_coupon,
        "unknown_end": reader.unpack(_U32)[0] if layout.has_end else None,
    }


def _read_field(reader: RecordReader, layout: ScriptLayout) -> dict:
    (stage_count,) = reader.unpack(_U32)
    return {"stages": [_read_stage(reader, layout) for _ in range(stage_count)]}


def parse_instancefieldscript_records(data: bytes) -> list[dict]:
    """One record per stage, in file order, read with the first layout (in client order) that fits.

    Raises ValueError naming where each layout broke when none fits.
    """

    def read(layout: ScriptLayout) -> list[dict]:
        fields = read_counted_records(data, lambda reader: _read_field(reader, layout), FILE_NAME)
        return [stage for field in fields for stage in field["stages"]]

    return parse_with_layouts(LAYOUTS, FILE_NAME, read)


def _read_offset_field(reader: RecordReader) -> dict:
    instance_mode, instance_type = reader.unpack(_OFFSET_FIELD_KEY)
    rows = read_counted_structs(reader, _OFFSET_ROW, _OFFSET_ROW_FIELDS, f"{OFFSET_FILE} stage")
    return {"rows": [{"instance_type": instance_type, "instance_mode": instance_mode, **row} for row in rows]}


def parse_instancefieldscriptoffset_rows(data: bytes) -> list[dict]:
    """One record per stage: its field key, index, and the offset and size of its Stage.

    Raises ValueError when the rows do not end at the last byte of the file.
    """
    return [row for field in read_counted_records(data, _read_offset_field, OFFSET_FILE) for row in field["rows"]]
