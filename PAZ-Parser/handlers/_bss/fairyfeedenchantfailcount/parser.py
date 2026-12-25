"""`fairyfeedenchantfailcount.bss` and its `.dbss` form: the equipment feeding table.

    Layout 6 (client 3229 on): PABR | u32 key_count | key_count x (u32 entry_count
                               | entry_count x Entry) | empty string table
                               | u32 end_of_records | u32 0
    Layouts 5 (3212), 4 (1980 to 3203) and 3 (1346 to 1969): the `.dbss`, the
                               same without the magic and what follows the records
    Layout 3 is the `.bss` of clients 1081 to 1256, 1276 and 1280 too.
    Layout 2 (1261, 1267 and 1286 to 1341): the `.dbss` as entries alone, no count
    Layout 1 (1036 to 1076):   the `.bss` with the shortest entry

    Entry: u16 fairy_feed_key | u8 enchant_level | u32 feed_value | i64 equip_exp
           | u32 start_stack | u32 end_stack

Layout 5 has every Entry field. Layout 1 ends at `feed_value`, Layouts 2 and 3
at `equip_exp` and Layout 4 at `start_stack`. Layout 6 dropped `feed_value`
and `equip_exp`. `fairyfeedenchantfailcountoffset.dbss` lists each entry's
offset and size per key and level. Full layout in
docs/file-formats/bss/fairyfeedenchantfailcount_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records, read_counted_structs
from _common.pabr_offset import PABR_MAGIC
from _common.pabr_strings import read_pabr_records
from _common.record_reader import RecordReader


FILE_NAME = "fairyfeedenchantfailcount.bss"
OLD_FILE_NAME = "fairyfeedenchantfailcount.dbss"
OFFSET_FILE = "fairyfeedenchantfailcountoffset.dbss"
KEY_FIELDS = ("fairy_feed_key", "enchant_level")
# The value fields in file order, with their struct format. Each layout holds some of them.
VALUE_FORMATS = {"feed_value": "I", "equip_exp": "q", "start_stack": "I", "end_stack": "I"}
VALUE_FIELDS = tuple(VALUE_FORMATS)
ENTRY_FIELDS = (*KEY_FIELDS, *VALUE_FIELDS)

_ENTRIES = "entries"
_OFFSET_KEY = struct.Struct("<H")
# u8 enchant_level | u32 data_offset | u32 data_size
_OFFSET_ROW = struct.Struct("<BII")


@dataclass(frozen=True)
class FeedLayout:
    """One documented file shape. `number` is its Layout N in the doc."""

    number: int
    # The value fields an entry holds.
    values: tuple[str, ...]
    # Whether counted records hold the entries. If not, entries fill the file.
    has_counts: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]

    @property
    def fields(self) -> tuple[str, ...]:
        return (*KEY_FIELDS, *self.values)

    @property
    def entry(self) -> struct.Struct:
        return struct.Struct("<HB" + "".join(VALUE_FORMATS[name] for name in self.values))


# Newest first.
LAYOUTS = (
    FeedLayout(6, ("start_stack", "end_stack"), has_counts=True, clients=(ClientRange(3229),)),
    FeedLayout(5, VALUE_FIELDS, has_counts=True, clients=(ClientRange(3212, 3212),)),
    FeedLayout(4, VALUE_FIELDS[:3], has_counts=True, clients=(ClientRange(1980, 3203),)),
    FeedLayout(
        3,
        VALUE_FIELDS[:2],
        has_counts=True,
        clients=(ClientRange(1081, 1256), ClientRange(1276, 1280), ClientRange(1346, 1969)),
    ),
    FeedLayout(2, VALUE_FIELDS[:2], has_counts=False, clients=(ClientRange(1261, 1267), ClientRange(1286, 1341))),
    FeedLayout(1, VALUE_FIELDS[:1], has_counts=True, clients=(ClientRange(1036, 1076),)),
)


def _read_uncounted_entries(data: bytes, layout: FeedLayout) -> list[dict]:
    if data.startswith(PABR_MAGIC):
        raise ValueError("a PABR file has record counts")
    if not data or len(data) % layout.entry.size:
        raise ValueError(f"{len(data):,} bytes are not a whole number of {layout.entry.size}-byte entries")
    return [dict(zip(layout.fields, values, strict=True)) for values in layout.entry.iter_unpack(data)]


def _read_entries(data: bytes, layout: FeedLayout) -> list[dict]:
    if not layout.has_counts:
        return _read_uncounted_entries(data, layout)

    def read_record(reader: RecordReader) -> dict:
        return {_ENTRIES: read_counted_structs(reader, layout.entry, layout.fields, "feed entry")}

    read_records = read_pabr_records if data.startswith(PABR_MAGIC) else read_counted_records
    return [entry for record in read_records(data, read_record, FILE_NAME) for entry in record[_ENTRIES]]


def parse_fairyfeedenchantfailcount_records(data: bytes) -> list[dict]:
    """Every entry in file order, one row each, read with the first layout (in
    client order) that fits the file.

    A value a layout lacks is None. Raises ValueError, naming where each
    layout broke, when none fits.
    """
    entries = parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_entries(data, layout))
    return [{**dict.fromkeys(ENTRY_FIELDS), **entry} for entry in entries]


def _read_offset_record(reader: RecordReader) -> dict:
    (key,) = reader.unpack(_OFFSET_KEY)
    rows = read_counted_structs(reader, _OFFSET_ROW, ("enchant_level", "data_offset", "data_size"), "offset row")
    return {_ENTRIES: [{"fairy_feed_key": key, **row} for row in rows]}


def parse_fairyfeedenchantfailcountoffset_records(data: bytes) -> list[dict]:
    """Every index row, each with the feed key of its record.

    Raises ValueError when a record runs past the file or bytes are left after the last one.
    """
    records = read_counted_records(data, _read_offset_record, OFFSET_FILE)
    return [row for record in records for row in record[_ENTRIES]]
