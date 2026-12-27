"""`plantworkerpassiveskill.bss`: the passive skills a worker can learn.

    PABR | u32 count | count x row | string table | u32 table_start | u32 0
    row: u16 skill_id | u16 duplicate_skill_id | u32 name_index | u32 icon_index
         | u32 description_index | u32 acquisition_weight | u32 unknown_14
         | u32 effect_type | u32 second_effect_type | u32 third_effect_type
         | one effect for each of the three types that is not 7
         | u32 unknown_third_effect_00
    effect: u32 effect_type | u32 effect_target | u32 effect_value_a | u32 effect_value_b

That is Layout 4 (client 1280 on). Layout 3 (clients 805 to 1276) ends a row
after its effects. Layouts 1 and 2 (clients 435 to 794) have no PABR frame: a
u32 count, then rows that hold their three texts, and on Layout 1 (up to client
542) no effect fields. Layouts in
docs/file-formats/bss/plantworkerpassiveskill_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_strings import checked_string_table_start, read_pabr_records, read_string_table, string_at
from _common.record_reader import RecordReader


FILE_NAME = "plantworkerpassiveskill.bss"

# An effect type that stands for no effect.
NO_EFFECT_TYPE = 7

_IDS = struct.Struct("<HH")
_STRING_REFS = struct.Struct("<III")
_WEIGHT = struct.Struct("<II")
_EFFECT_TYPES = struct.Struct("<III")
_EFFECT = struct.Struct("<IIII")
_EFFECT_FIELDS = ("effect_type", "effect_target", "effect_value_a", "effect_value_b")
_U32 = struct.Struct("<I")


@dataclass(frozen=True)
class SkillLayout:
    """One documented Skill Record shape. `number` is its Layout N in the doc."""

    number: int
    # The PABR frame with a string table. Without it each row holds its texts.
    is_pabr: bool
    has_effects: bool
    # The u32 unknown_third_effect_00 that ends the row.
    has_tail: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    SkillLayout(4, is_pabr=True, has_effects=True, has_tail=True, clients=(ClientRange(1280),)),
    SkillLayout(3, is_pabr=True, has_effects=True, has_tail=False, clients=(ClientRange(805, 1276),)),
    SkillLayout(2, is_pabr=False, has_effects=True, has_tail=False, clients=(ClientRange(554, 794),)),
    SkillLayout(1, is_pabr=False, has_effects=False, has_tail=False, clients=(ClientRange(435, 542),)),
)


def parse_plantworkerpassiveskill_records(data: bytes) -> list[dict]:
    """Every skill in file order, read with the first layout, in client order,
    whose rows end where the string table or the file does.

    `effects` lists one dict per effect, empty on Layout 1. Raises ValueError,
    naming where each layout broke, when none fits.
    """
    records = parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))
    return [{"slot": slot, **record} for slot, record in enumerate(records)]


def _read_rows(data: bytes, layout: SkillLayout) -> list[dict]:
    if not layout.is_pabr:
        return read_counted_records(data, lambda reader: _read_row(reader, layout, _inline_texts), FILE_NAME)
    checked_string_table_start(data, FILE_NAME)
    strings = read_string_table(data)

    def table_texts(reader: RecordReader) -> dict:
        name_index, icon_index, description_index = reader.unpack(_STRING_REFS)
        return {
            "name_index": name_index,
            "icon_index": icon_index,
            "description_index": description_index,
            "inline_name": _table_text(strings, name_index),
            "icon_path": _table_text(strings, icon_index),
            "inline_description": _table_text(strings, description_index),
        }

    return read_pabr_records(data, lambda reader: _read_row(reader, layout, table_texts), FILE_NAME)


def _table_text(strings: list[str], index: int) -> str:
    return string_at(strings, index).rstrip("\x00")


def _inline_texts(reader: RecordReader) -> dict:
    """The three texts a Layout 1 or 2 row holds itself, without string table indexes."""
    return {
        "name_index": None,
        "icon_index": None,
        "description_index": None,
        "inline_name": reader.text(wide=True),
        "icon_path": reader.text(wide=True),
        "inline_description": reader.text(wide=True),
    }


def _read_row(reader: RecordReader, layout: SkillLayout, read_texts: Callable[[RecordReader], dict]) -> dict:
    """One skill. Fields the layout does not store are None."""
    skill_id, duplicate_skill_id = reader.unpack(_IDS)
    texts = read_texts(reader)
    acquisition_weight, unknown_14 = reader.unpack(_WEIGHT)
    types = reader.unpack(_EFFECT_TYPES) if layout.has_effects else ()
    effect_type, second_effect_type, third_effect_type = types or (None, None, None)
    return {
        "skill_id": skill_id,
        "duplicate_skill_id": duplicate_skill_id,
        **texts,
        "acquisition_weight": acquisition_weight,
        "unknown_14": unknown_14,
        "effect_type": effect_type,
        "second_effect_type": second_effect_type,
        "third_effect_type": third_effect_type,
        "effects": [_read_effect(reader, kind, skill_id) for kind in types if kind != NO_EFFECT_TYPE],
        "unknown_third_effect_00": reader.unpack(_U32)[0] if layout.has_tail else None,
    }


def _read_effect(reader: RecordReader, effect_type: int, skill_id: int) -> dict:
    """The next effect. Raises ValueError when it does not repeat the type the row gives for it."""
    effect = dict(zip(_EFFECT_FIELDS, reader.unpack(_EFFECT), strict=True))
    if effect["effect_type"] != effect_type:
        raise ValueError(f"skill {skill_id} has an effect of type {effect['effect_type']}, not {effect_type}")
    return effect
