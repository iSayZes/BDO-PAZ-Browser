"""`weburl.bss`: the web addresses of the game client, with the points where it fills in values.

Layout 3, `weburlstaticstatusmanager.bss` from client 3537 on:

    PABR | url[..table_start] urls | u32 string_count | strings | u32 table_start | u32 0
    url: u32 url_ref | u64 insert_count | insert_count x (u32 insert_offset | u32 insert_type)

Layout 2, `weburl.bss` up to client 3483:

    PABR | url first_url | url[while url_ref != 0] urls | u32 extra_set_count
    | u32 string_count | strings | u32 table_start | u32 0
    url: u32 url_ref | u32 insert_count | insert_count x (u32 insert_offset | u8 insert_type)

Layout 1, clients 1309 to 1355, is Layout 2 without `extra_set_count`.

Layout 2 has no URL count. String 0 is the first URL's text (the string table
is in first-use order), so the URLs after the first run up to the `url_ref`
of `0` that `extra_set_count` holds, 4 bytes before the string table.
Layouts 3 and 1 have no `extra_set_count`: their URLs run up to the string
table. A file is read with the first layout, in client order, that fits it.

docs/file-formats/bss/weburl_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_structs
from _common.pabr_strings import checked_string_table_start, read_string_table, string_at
from _common.record_reader import RecordReader


FILE_NAME = "weburl.bss"
# The name from client 3537 on, in Layout 3.
MANAGER_FILE_NAME = "weburlstaticstatusmanager.bss"

# The first URL follows the PABR magic.
_URLS_START = 0x04
_U32 = struct.Struct("<I")
_INSERT_FIELDS = ("insert_offset", "insert_type")
# The Layout 2 `url_ref` that ends the list; only the first URL reads string 0.
_END_URL_REF = 0
# The placeholder the source sheet writes for each `insert_type`, as `{userid}`
# (weburl_bss.md, Insert Types). The name of type 7 is open.
INSERT_NAMES = ("userid", "ticket", "steamticket", "langtype", "alphatag", "nationtag", "webCultureCode")


@dataclass(frozen=True)
class UrlLayout:
    """One documented Url shape. `number` is its Layout N in the doc."""

    number: int
    insert_count: struct.Struct
    insert: struct.Struct
    # Layout 2 ends the URLs with `extra_set_count`, the others run them up to the string table.
    has_end_value: bool
    # Test clients this layout reads (the doc's Versions table). They only order the tries.
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 3537 widened the insert count to u64 and insert_type to u32.
LAYOUTS = (
    UrlLayout(3, struct.Struct("<Q"), struct.Struct("<II"), False, (ClientRange(3537),)),
    UrlLayout(2, _U32, struct.Struct("<IB"), True, (ClientRange(1358, 3483),)),
    UrlLayout(1, _U32, struct.Struct("<IB"), False, (ClientRange(1309, 1355),)),
)


def insert_name(insert_type: int) -> str:
    """`userid` for type 0, the number for a type with no known name."""
    return INSERT_NAMES[insert_type] if insert_type < len(INSERT_NAMES) else str(insert_type)


def url_template(url: str, inserts: list[dict]) -> str:
    """The URL text with the `{placeholder}` of each insert point, in offset order."""
    parts: list[str] = []
    start = 0
    for insert in inserts:
        offset = insert["insert_offset"]
        parts.append(url[start:offset])
        parts.append(f"{{{insert_name(insert['insert_type'])}}}")
        start = offset
    parts.append(url[start:])
    return "".join(parts)


def _read_url(reader: RecordReader, strings: list[str], position: int, layout: UrlLayout) -> dict:
    (url_ref,) = reader.unpack(_U32)
    inserts = read_counted_structs(
        reader, layout.insert, _INSERT_FIELDS, f"URL {position} insert list", layout.insert_count
    )
    url = string_at(strings, url_ref)
    offsets = [insert["insert_offset"] for insert in inserts]
    if offsets != sorted(offsets) or any(offset > len(url) for offset in offsets):
        raise ValueError(f"URL {position} insert offsets {offsets} do not fit its {len(url)}-character text")
    return {
        "position": position,
        "url_ref": url_ref,
        "url": url,
        "insert_count": len(inserts),
        "inserts": inserts,
        "url_template": url_template(url, inserts),
    }


def _next_url_ref(data: bytes, reader: RecordReader) -> int:
    if reader.remaining() < _U32.size:
        raise ValueError(f"{FILE_NAME} URLs run into the string table at 0x{reader.pos:X}")
    return _U32.unpack_from(data, reader.pos)[0]


def _read_urls_to_end_value(data: bytes, reader: RecordReader, strings: list[str], layout: UrlLayout) -> list[dict]:
    """Layout 2: the first URL, the URLs up to the `url_ref` of 0, then `extra_set_count` on each."""
    records = [_read_url(reader, strings, 0, layout)]
    while _next_url_ref(data, reader) != _END_URL_REF:
        records.append(_read_url(reader, strings, len(records), layout))
    (extra_set_count,) = reader.unpack(_U32)
    return [{**record, "extra_set_count": extra_set_count} for record in records]


def _read_urls_to_table(reader: RecordReader, strings: list[str], layout: UrlLayout) -> list[dict]:
    """Layouts 3 and 1: URLs up to the string table."""
    records: list[dict] = []
    while not reader.at_end():
        records.append(_read_url(reader, strings, len(records), layout))
    return records


def _read_layout(data: bytes, table_start: int, strings: list[str], layout: UrlLayout) -> list[dict]:
    reader = RecordReader(data, _URLS_START, table_start, FILE_NAME)
    if layout.has_end_value:
        records = _read_urls_to_end_value(data, reader, strings, layout)
    else:
        records = _read_urls_to_table(reader, strings, layout)
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME} URLs end at 0x{reader.pos:X}, but the string table starts at 0x{table_start:X}")
    return records


def parse_weburl_records(data: bytes) -> list[dict]:
    """One record per URL, in file order. Layout 2 records also hold `extra_set_count`.

    Raises ValueError on a bad PABR magic or trailer, or when no layout fits:
    an insert list that runs past the string table, insert offsets outside
    their URL, or URLs that do not end where the layout says.
    """
    table_start = checked_string_table_start(data, FILE_NAME)
    strings = read_string_table(data)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_layout(data, table_start, strings, layout))
