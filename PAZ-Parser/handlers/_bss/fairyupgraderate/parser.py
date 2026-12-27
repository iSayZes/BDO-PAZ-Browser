"""`fairyupgraderate.bss`: the Sprouting chance of each fairy grade, per item.

    PABR | u32 count | Record[count] | u32 string_count (0) | u32 end_of_records | u32 0
    Record: u8 unknown_00 | u32 success_cap_ppm | u32 entry_count | Entry[entry_count]
    Entry: u32 item_id | u32 rate_ppm | i64 items_for_max

That is Layout 3 (client 805 on). Layout 2 (clients 689 to 794) has no PABR
magic and no trailer, and Layout 1 (client 683) is a count and one u32 rate
per grade, with no items. Full layouts in
docs/file-formats/bss/fairyupgraderate_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import counted_row_values, read_counted_records, read_counted_structs
from _common.pabr_strings import read_pabr_records
from _common.record_reader import RecordReader


FILE_NAME = "fairyupgraderate.bss"

# unknown_00, success_cap_ppm
_RECORD_HEAD = struct.Struct("<BI")
_ENTRY = struct.Struct("<IIq")
_ENTRY_FIELDS = ("item_id", "rate_ppm", "items_for_max")
_GRADE_RATE = struct.Struct("<I")
# Rates are millionths: 1,000,000 is 100%.
_PPM_PER_PERCENT = 10_000


def _read_record(reader: RecordReader) -> dict:
    unknown_00, success_cap_ppm = reader.unpack(_RECORD_HEAD)
    entries = read_counted_structs(reader, _ENTRY, _ENTRY_FIELDS, f"{FILE_NAME} entry")
    return {"unknown_00": unknown_00, "success_cap_ppm": success_cap_ppm, "entries": entries}


def _read_pabr(data: bytes) -> list[dict]:
    return read_pabr_records(data, _read_record, FILE_NAME)


def _read_bare(data: bytes) -> list[dict]:
    return read_counted_records(data, _read_record, FILE_NAME)


def _read_grade_rates(data: bytes) -> list[dict]:
    """One rate per grade; the single entry without values keeps a table row for it."""
    no_item = dict.fromkeys(_ENTRY_FIELDS)
    return [
        {"unknown_00": None, "success_cap_ppm": rate, "entries": [no_item]}
        for (rate,) in counted_row_values(data, _GRADE_RATE, FILE_NAME)
    ]


@dataclass(frozen=True)
class UpgradeRateLayout:
    """One documented file. `number` is its Layout N in the doc."""

    number: int
    read: Callable[[bytes], list[dict]]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    UpgradeRateLayout(3, _read_pabr, (ClientRange(805),)),
    UpgradeRateLayout(2, _read_bare, (ClientRange(689, 794),)),
    UpgradeRateLayout(1, _read_grade_rates, (ClientRange(683, 683),)),
)


def _percent(ppm: int | None) -> float | None:
    return None if ppm is None else ppm / _PPM_PER_PERCENT


def parse_fairyupgraderate_records(data: bytes) -> list[dict]:
    """One flat row per upgrade step and usable item; the step is the record's position.

    `chance_pct` is what one item adds, `max_chance_pct` the most a step can
    reach. Raises ValueError, naming where each layout broke, when none fits.
    """
    records = parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: layout.read(data))
    return [
        {
            "step": step,
            "unknown_00": record["unknown_00"],
            "success_cap_ppm": record["success_cap_ppm"],
            **entry,
            "chance_pct": _percent(entry["rate_ppm"]),
            "max_chance_pct": _percent(record["success_cap_ppm"]),
        }
        for step, record in enumerate(records)
        for entry in record["entries"]
    ]
