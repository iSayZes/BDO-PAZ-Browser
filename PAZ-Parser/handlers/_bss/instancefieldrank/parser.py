"""`instancefieldrank.bss`: the ranked play tables of the Shadow Arena, four lists in a row.

    PABR | u32 mode_count | mode_count x Mode Option
    | u32 point_group_count | per group: u32 row_count | row_count x Tier Point
    | u32 check_group_count | per group: u32 row_count | row_count x Tier Check
    | u32 tier_count | tier_count x Tier | String Table
    | u32 table_start | u32 0

Every row but a Tier starts with the instance field key, u16 instance_mode
and u16 instance_type. Clients 1381 to 2919 have eleven layouts, which add
fields to the rows (`layouts.py`). Nothing in the file names its layout, so
it is read with the first one, in client order, whose tiers end where the
string table starts. Full layout in docs/file-formats/bss/instancefieldrank_bss.md.
"""

from __future__ import annotations

import struct
from typing import Any, NamedTuple

from _common.client_versions import parse_with_layouts
from _common.counted_rows import read_counted_structs
from _common.pabr_strings import U32_SIZE, check_pabr, check_rows_end, read_string_table, string_at, string_table_start
from _common.record_reader import RecordReader
from .layouts import LAYOUTS, Fields, RankLayout


FILE_NAME = "instancefieldrank.bss"

_MAGIC_SIZE = 4
_COUNT = struct.Struct("<I")
_KEY_FIELDS: Fields = (("instance_mode", "H"), ("instance_type", "H"))
_POINT_HEAD: Fields = _KEY_FIELDS + (
    ("ranking", "I"),
    ("tier_point", "i"),
    ("session_point", "i"),
    ("reward_silver", "q"),
    ("unknown_18", "B"),
)
_CHECK_HEAD: Fields = _KEY_FIELDS + (("tier", "B"), ("mission_key", "I"), ("add_tier_point", "i"))
_TIER_HEAD: Fields = (("tier", "B"), ("unknown_01", "I"), ("rank_point", "q"))
_REWARD_ITEM = struct.Struct("<Iq")
_REWARD_ITEM_FIELDS = ("item_key", "item_count")
# The record key of a tier's string-table index: `tier_name_ref` for `tier_name`.
_REF_SUFFIX = "_ref"
# Strings that are Korean display text, not a path, and the record key they go under.
_KOREAN_STRINGS = {"tier_name": "tier_name_kr"}

_NEWEST = LAYOUTS[0]


class RankFile(NamedTuple):
    """The rows of the four lists, in file order."""

    mode_options: list[dict]
    tier_points: list[dict]
    tier_checks: list[dict]
    tiers: list[dict]


def _read_fields(reader: RecordReader, fields: Fields) -> dict[str, Any]:
    row = struct.Struct("<" + "".join(fmt for _, fmt in fields))
    return dict(zip((name for name, _ in fields), reader.unpack(row), strict=True))


def _read_tail(reader: RecordReader, fields: Fields, newest: Fields) -> dict[str, Any]:
    """The fields a layout may lack, None for those it does."""
    return {**dict.fromkeys(name for name, _ in newest), **_read_fields(reader, fields)}


def _read_u32s(reader: RecordReader, count: int) -> list[int]:
    return list(reader.unpack(struct.Struct(f"<{count}I")))


def _read_count(reader: RecordReader) -> int:
    (count,) = reader.unpack(_COUNT)
    return count


def _read_mode_option(reader: RecordReader, layout: RankLayout) -> dict:
    return {
        **_read_fields(reader, _KEY_FIELDS),
        "tier_params": _read_u32s(reader, layout.tier_params),
        "session_params": _read_u32s(reader, layout.session_params),
        **_read_tail(reader, layout.mode_tail, _NEWEST.mode_tail),
    }


def _read_tier_point(reader: RecordReader, layout: RankLayout) -> dict:
    return {
        **_read_fields(reader, _POINT_HEAD),
        "reward_items": read_counted_structs(reader, _REWARD_ITEM, _REWARD_ITEM_FIELDS, f"{FILE_NAME} reward item"),
        **_read_tail(reader, layout.point_tail, _NEWEST.point_tail),
    }


def _read_tier_check(reader: RecordReader, layout: RankLayout) -> dict:
    return {**_read_fields(reader, _CHECK_HEAD), **_read_tail(reader, layout.check_tail, _NEWEST.check_tail)}


def _read_tier(reader: RecordReader, layout: RankLayout, strings: list[str]) -> dict:
    record = {**_read_fields(reader, _TIER_HEAD), **_read_tail(reader, layout.tier_tail, _NEWEST.tier_tail)}
    refs = dict(zip(layout.tier_strings, _read_u32s(reader, len(layout.tier_strings)), strict=True))
    for name in _NEWEST.tier_strings:
        ref = refs.get(name)
        record[name + _REF_SUFFIX] = ref
        record[_KOREAN_STRINGS.get(name, name)] = None if ref is None else string_at(strings, ref)
    return record


def _read_file(data: bytes, layout: RankLayout) -> RankFile:
    end = string_table_start(data)
    if not _MAGIC_SIZE <= end <= len(data) - U32_SIZE:
        raise ValueError(f"{FILE_NAME} string table offset 0x{end:X} is outside the file")
    strings = read_string_table(data)
    reader = RecordReader(data, _MAGIC_SIZE, end, FILE_NAME)
    rows = RankFile([], [], [], [])
    if layout.has_values:
        mode_options = [_read_mode_option(reader, layout) for _ in range(_read_count(reader))]
        tier_points = [
            _read_tier_point(reader, layout) for _ in range(_read_count(reader)) for _ in range(_read_count(reader))
        ]
        tier_checks = [
            _read_tier_check(reader, layout) for _ in range(_read_count(reader)) for _ in range(_read_count(reader))
        ]
        tiers = [_read_tier(reader, layout, strings) for _ in range(_read_count(reader))]
        rows = RankFile(mode_options, tier_points, tier_checks, tiers)
    check_rows_end(data, reader.pos, f"{FILE_NAME} rows")
    return rows


def parse_instancefieldrank_file(data: bytes) -> RankFile:
    """The rows of all four lists, read with the first layout (in client order)
    whose tiers end where the string table starts.

    Raises ValueError on a bad magic, or naming where each layout broke when none fits.
    """
    check_pabr(data, FILE_NAME)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_file(data, layout))
