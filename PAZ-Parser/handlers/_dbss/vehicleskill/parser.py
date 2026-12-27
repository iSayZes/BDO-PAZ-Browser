"""`vehicleskill.dbss`: mount and ship skills, one variable-size record per skill key.

    u8 max_key_plus_one | u32 count | count x Record, back to back up to EOF

Each record holds the Korean name, EXP and price values, the icon, three
key-command and description texts, the training servants, the contents group
hashes, a condition script and the ship skill order. `max_key_plus_one` is not
`count` + 1: the keys can have gaps. That is Layout 6 in
docs/file-formats/dbss/vehicleskill_dbss.md. Older records lack fields, which
are then None, and the files up to client 1341 are the records alone. Nothing
in the file names its layout, so it is read with the first layout, in client
order, whose records end at the end of the file.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.record_reader import RecordReader


FILE_NAME = "vehicleskill.dbss"

_HEADER = struct.Struct("<BI")
_KEY = struct.Struct("<B")
# u32 max_exp | u32 add_exp_for_check | u64 base_price | u32 add_mating_rate | u8 is_learn_from_item
_STATS = struct.Struct("<IIQIB")
# u8 is_market_filter | u32 contents_group_count
_GROUPS_HEAD = struct.Struct("<BI")
_VEHICLE_SKILL_LOCK = struct.Struct("<B")
_U32 = struct.Struct("<I")


@dataclass(frozen=True)
class RecordLayout:
    """One documented file shape. `number` is its Layout N in the doc."""

    number: int
    # The u32 fields after `vehicle_skill_lock`.
    tail_fields: tuple[str, ...]
    has_header: bool = True
    has_console_desc: bool = False
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


_TEXT_NO = "text_no"
_SKILL_ORDER = "skill_order"
_NEED_LIFE_LEVEL = "need_life_level_for_auto_skill"
# The one u32 of Layout 2 is 0 on every record: text_no or skill_order.
_LAYOUT_2_TAIL = "unknown_condition_desc_01"

# Newest first.
LAYOUTS = (
    RecordLayout(6, (_TEXT_NO, _SKILL_ORDER, _NEED_LIFE_LEVEL), has_console_desc=True, clients=(ClientRange(1572),)),
    RecordLayout(5, (_TEXT_NO, _SKILL_ORDER, _NEED_LIFE_LEVEL), clients=(ClientRange(1481, 1565),)),
    RecordLayout(4, (_TEXT_NO, _SKILL_ORDER), clients=(ClientRange(1346, 1474),)),
    RecordLayout(3, (_TEXT_NO, _SKILL_ORDER), has_header=False, clients=(ClientRange(1286, 1341),)),
    RecordLayout(2, (_LAYOUT_2_TAIL,), has_header=False, clients=(ClientRange(1276, 1276),)),
    RecordLayout(1, (), has_header=False, clients=(ClientRange(1261, 1267),)),
)


def _parse_record(reader: RecordReader, layout: RecordLayout) -> dict:
    (key,) = reader.unpack(_KEY)
    name_kr = reader.text(wide=True)
    max_exp, add_exp_for_check, base_price, add_mating_rate, is_learn_from_item = reader.unpack(_STATS)
    icon_path = reader.text(wide=True)
    desc_kr = reader.text(wide=True)
    desc2_kr = reader.text(wide=True)
    console_desc_kr = reader.text(wide=True) if layout.has_console_desc else None
    training_skill_characters = reader.text(wide=True)
    is_market_filter, group_count = reader.unpack(_GROUPS_HEAD)
    group_hashes = list(reader.unpack(struct.Struct(f"<{group_count}I")))
    unknown_groups_00 = reader.text(wide=True)
    condition_desc = reader.text(wide=True)
    (vehicle_skill_lock,) = reader.unpack(_VEHICLE_SKILL_LOCK)
    tail = {field: reader.unpack(_U32)[0] for field in layout.tail_fields}
    return {
        "key": key,
        "name_kr": name_kr,
        "max_exp": max_exp,
        "add_exp_for_check": add_exp_for_check,
        "base_price": base_price,
        "add_mating_rate": add_mating_rate,
        "is_learn_from_item": is_learn_from_item,
        "icon_path": icon_path,
        "desc_kr": desc_kr,
        "desc2_kr": desc2_kr,
        "console_desc_kr": console_desc_kr,
        "training_skill_characters": training_skill_characters,
        "is_market_filter": is_market_filter,
        "contents_group_key_hashes": group_hashes,
        "unknown_contents_group_key_hashes_00": unknown_groups_00,
        "condition_desc": condition_desc,
        "vehicle_skill_lock": vehicle_skill_lock,
        **dict.fromkeys((_TEXT_NO, _SKILL_ORDER, _NEED_LIFE_LEVEL)),
        **tail,
    }


def _read_records(data: bytes, layout: RecordLayout) -> list[dict]:
    reader = RecordReader(data, 0, len(data), FILE_NAME)
    if not layout.has_header:
        records: list[dict] = []
        while not reader.at_end():
            records.append(_parse_record(reader, layout))
        return records
    _max_key_plus_one, count = reader.unpack(_HEADER)
    records = [_parse_record(reader, layout) for _ in range(count)]
    if not reader.at_end():
        raise ValueError(f"{reader.remaining():,} bytes follow record {count}")
    return records


def parse_vehicleskill_records(data: bytes) -> list[dict]:
    """Every skill in file order, read with the first layout that fits.

    Raises ValueError, naming where each layout broke, when in every layout a
    record runs past the file or bytes follow the last declared record.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_records(data, layout))


def vehicle_skill_names_kr(data: bytes | None) -> dict[int, str]:
    """Skill key -> Korean name, or an empty map without the file."""
    if data is None:
        return {}
    return {record["key"]: record["name_kr"] for record in parse_vehicleskill_records(data)}
