"""`auction.dbss`: the static auctions and the goods each one starts with.

    u32 count | count x Row
    Row:   u16 auction_no | u64 start_tick_count | u64 interval_tick_count
           | str16 desc_kr | u8 auction_type | u32 unknown_desc_kr_01
           | u32 house_count | house_count x (u16 character_key | i64 lower_price)
           | u32 item_count | item_count x Item | u32 unknown_items_00
    Item:  u32 item_key | i64 price | str16 exhibitor_kr | str16 description_kr
           | u32 unknown_description_kr_00

That is Layout 2 (client 2575 on). Layout 1 (clients 1276 to 2567) holds a
territory trade good after `auction_type`: i16 territory_key and i64
territory_lower_price. Nothing in the file names its layout, so it is read
with the first layout, in client order, whose rows end at the last byte.
The rows follow each other with no gap, so the walk from the start needs no
index. `auctionoffset.dbss` points at each row's `auction_no`. Full layout in
docs/file-formats/dbss/auction_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, client_order
from _common.record_reader import RecordReader


FILE_NAME = "auction.dbss"
OFFSET_FILE = "auctionoffset.dbss"

_COUNT_SIZE = 4
# auction_no, start_tick_count, interval_tick_count
_HEAD = struct.Struct("<HQQ")
_AUCTION_TYPE = struct.Struct("<B")
# territory_key, territory_lower_price
_TERRITORY_TRADE = struct.Struct("<hq")
# unknown_desc_kr_01, house_count
_HOUSE_HEAD = struct.Struct("<II")
# character_key, lower_price
_HOUSE = struct.Struct("<Hq")
# item_key, price
_ITEM_HEAD = struct.Struct("<Iq")
_U32 = struct.Struct("<I")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # Layout 1 only: territory_key and territory_lower_price after auction_type.
    has_territory_trade: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 2575 dropped the territory trade good.
LAYOUTS = (
    RowLayout(2, has_territory_trade=False, clients=(ClientRange(2575),)),
    RowLayout(1, has_territory_trade=True, clients=(ClientRange(1276, 2567),)),
)


def parse_auction_records(data: bytes) -> list[dict]:
    """Every row, in file order, read with the first layout (in client order)
    whose rows end at the last byte of the file.

    Raises ValueError, naming where each layout broke, when none fits: a row
    runs past the file or the rows do not end exactly at the end of the file.
    """
    if len(data) < _COUNT_SIZE:
        raise ValueError(f"{FILE_NAME} is too short to hold its row count")

    breaks: list[str] = []
    for layout in client_order(LAYOUTS, lambda layout: layout.clients):
        try:
            return _read_rows(data, layout)
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
    raise ValueError(f"{FILE_NAME} fits no known layout ({'; '.join(breaks)})")


def _read_rows(data: bytes, layout: RowLayout) -> list[dict]:
    reader = RecordReader(data, _COUNT_SIZE, len(data), FILE_NAME)
    records = [_read_row(reader, layout) for _ in range(u32(data, 0))]
    if not reader.at_end():
        raise ValueError(f"{len(records):,} rows end at 0x{reader.pos:X}, the file is {len(data):,} bytes")
    return records


def _read_row(reader: RecordReader, layout: RowLayout) -> dict:
    """The row at the reader. The territory trade fields are None on Layout 2."""
    auction_no, start_tick_count, interval_tick_count = reader.unpack(_HEAD)
    desc_kr = reader.text(wide=True)
    (auction_type,) = reader.unpack(_AUCTION_TYPE)
    territory_key, territory_lower_price = (
        reader.unpack(_TERRITORY_TRADE) if layout.has_territory_trade else (None, None)
    )
    unknown_desc_kr_01, house_count = reader.unpack(_HOUSE_HEAD)
    houses = [_read_house(reader) for _ in range(house_count)]
    (item_count,) = reader.unpack(_U32)
    items = [_read_item(reader) for _ in range(item_count)]
    (unknown_items_00,) = reader.unpack(_U32)
    return {
        "auction_no": auction_no,
        "auction_type": auction_type,
        "start_tick_count": start_tick_count,
        "interval_tick_count": interval_tick_count,
        "desc_kr": desc_kr,
        "territory_key": territory_key,
        "territory_lower_price": territory_lower_price,
        "unknown_desc_kr_01": unknown_desc_kr_01,
        "houses": houses,
        "items": items,
        "unknown_items_00": unknown_items_00,
    }


def _read_house(reader: RecordReader) -> dict:
    character_key, lower_price = reader.unpack(_HOUSE)
    return {"character_key": character_key, "lower_price": lower_price}


def _read_item(reader: RecordReader) -> dict:
    item_key, price = reader.unpack(_ITEM_HEAD)
    exhibitor_kr = reader.text(wide=True)
    description_kr = reader.text(wide=True)
    (unknown_description_kr_00,) = reader.unpack(_U32)
    return {
        "item_key": item_key,
        "price": price,
        "exhibitor_kr": exhibitor_kr,
        "description_kr": description_kr,
        "unknown_description_kr_00": unknown_description_kr_00,
    }
