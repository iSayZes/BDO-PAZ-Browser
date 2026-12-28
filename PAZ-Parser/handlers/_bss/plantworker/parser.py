"""`plantworker.bss`: the workers with their stats, icon, next grade and per-level values.

    PABR | u32 count | count x row | string table | u32 table_start | u32 0
    row: worker_id | next_worker_id | u16 default_skill_key | lop_exchange_key
         | pest_control_exchange_key | u32 move_speed | u32 stamina | u32 luck
         | u8 is_sellable | u32 icon_index | u64[41] sell_prices | u32[9] work_speeds
         | u64[41] level_exp | u32[6] skill_group_chances | u32[41] upgrade_chances
         | u8 worker_species

`icon_index` indexes the string table. That is Layout 8 (client 3561 on), whose
worker IDs are u32. The older layouts narrow a field, or hold 31 levels in the
three per-level arrays (clients up to 2207), and Layout 4 (clients 805 to 2138)
has no `worker_species`. Layouts 1 to 3 (clients 435 to 794) have no PABR frame:
a u32 count, then rows that hold their icon path as text. Layouts in
docs/file-formats/bss/plantworker_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_strings import read_pabr_records, read_string_table
from _common.record_reader import RecordReader


FILE_NAME = "plantworker.bss"

# The fields before the icon, in file order.
_HEAD_FIELDS = (
    "worker_id", "next_worker_id", "default_skill_key", "lop_exchange_key",
    "pest_control_exchange_key", "move_speed", "stamina", "luck", "is_sellable",
)
_WORK_SPEED_COUNT = 9
# `work_speeds` is indexed by product category. Every worker stores the speed
# the game shows under Farm.
_FARM = 2
_SKILL_GROUP_COUNT = 6
_U32 = struct.Struct("<I")
_U8 = struct.Struct("<B")


@dataclass(frozen=True)
class RowLayout:
    """One documented Worker Record shape. `number` is its Layout N in the doc."""

    number: int
    # The fields before the icon. Layouts 1 and 2 skip a copy of the worker ID.
    head: struct.Struct
    # Entries of `sell_prices`, `level_exp` and `upgrade_chances`, one per worker level.
    level_count: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]
    has_species: bool = True
    # Layouts 1 to 3: the row holds its icon path, and the file has no PABR frame.
    has_inline_icon: bool = False
    # Layout 1: the icon path sits between `level_exp` and `skill_group_chances`.
    is_icon_after_exp: bool = False


# Newest first. Client 3561 widened the worker IDs, 2726 the exchange keys,
# 2215 raised the level count, 2142 added worker_species.
LAYOUTS = (
    RowLayout(8, struct.Struct("<IIHIIIIIB"), 41, (ClientRange(3561),)),
    RowLayout(7, struct.Struct("<HHHIIIIIB"), 41, (ClientRange(2726, 3537),)),
    RowLayout(6, struct.Struct("<HHHHHIIIB"), 41, (ClientRange(2215, 2717),)),
    RowLayout(5, struct.Struct("<HHHHHIIIB"), 31, (ClientRange(2142, 2207),)),
    RowLayout(4, struct.Struct("<HHHHHIIIB"), 31, (ClientRange(805, 2138),), has_species=False),
    RowLayout(
        3, struct.Struct("<HHHHHIIIB"), 31, (ClientRange(526, 794),),
        has_species=False, has_inline_icon=True,
    ),
    RowLayout(
        2, struct.Struct("<H2xHHHHIIIB"), 31, (ClientRange(478, 521),),
        has_species=False, has_inline_icon=True,
    ),
    RowLayout(
        1, struct.Struct("<H2xHHHHIIIB"), 31, (ClientRange(435, 472),),
        has_species=False, has_inline_icon=True, is_icon_after_exp=True,
    ),
)


def parse_plantworker_records(data: bytes) -> list[dict]:
    """Every worker in file order, read with the first layout, in client
    order, whose rows end where the string table starts, or on Layouts 1 to 3
    where the file does.

    `base_work_speed` is the Farm entry of `work_speeds`. `icon_index` is None on
    Layouts 1 to 3, `worker_species` on Layouts 1 to 4. Raises ValueError on an
    icon index past the string table, or when no layout fits.
    """
    records = parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))
    return [{"slot": slot, **record} for slot, record in enumerate(records)]


def _read_rows(data: bytes, layout: RowLayout) -> list[dict]:
    if layout.has_inline_icon:
        return read_counted_records(data, lambda reader: _read_row(reader, layout, []), FILE_NAME)
    icon_paths = [path.rstrip("\x00") for path in read_string_table(data)]
    return read_pabr_records(data, lambda reader: _read_row(reader, layout, icon_paths), FILE_NAME)


def _read_row(reader: RecordReader, layout: RowLayout, icon_paths: list[str]) -> dict:
    head = dict(zip(_HEAD_FIELDS, reader.unpack(layout.head), strict=True))
    icon = {} if layout.is_icon_after_exp else _read_icon(reader, layout, icon_paths, head["worker_id"])
    sell_prices = _read_list(reader, layout.level_count, "Q")
    work_speeds = _read_list(reader, _WORK_SPEED_COUNT, "I")
    level_exp = _read_list(reader, layout.level_count, "Q")
    if layout.is_icon_after_exp:
        icon = _read_icon(reader, layout, icon_paths, head["worker_id"])
    return {
        **head,
        **icon,
        "sell_prices": sell_prices,
        "work_speeds": work_speeds,
        "base_work_speed": work_speeds[_FARM],
        "level_exp": level_exp,
        "skill_group_chances": _read_list(reader, _SKILL_GROUP_COUNT, "I"),
        "upgrade_chances": _read_list(reader, layout.level_count, "I"),
        "worker_species": reader.unpack(_U8)[0] if layout.has_species else None,
    }


def _read_list(reader: RecordReader, count: int, code: str) -> list[int]:
    return list(reader.unpack(struct.Struct(f"<{count}{code}")))


def _read_icon(reader: RecordReader, layout: RowLayout, icon_paths: list[str], worker_id: int) -> dict:
    if layout.has_inline_icon:
        return {"icon_index": None, "icon_path": reader.text(wide=False)}
    (icon_index,) = reader.unpack(_U32)
    if icon_index >= len(icon_paths):
        raise ValueError(f"{FILE_NAME} worker {worker_id} points at icon {icon_index}, past the string table")
    return {"icon_index": icon_index, "icon_path": icon_paths[icon_index]}
