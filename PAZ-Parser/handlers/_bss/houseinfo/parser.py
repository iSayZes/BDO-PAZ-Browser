"""`houseinfo.bss`: the node houses, their uses and the items each house can make.

    PABR | u32 count | count x house row | u32 product_count | product_count x product
    | string table | u32 table_start | u32 0
    house row: i16 need_explore_point | u16 affiliated_town | u32 parent_node_key
               | u16 character_key | u16 unknown_0a | u32 house_group | i32 house_floor
               | u64 need_house_count | need_house_count x u16
               | u32 craft_count | craft_count x (u32 receipe_key, u32 level)
               | u8 unknown_after_crafts
    product:   u32 item_key | u64 house_count | house_count x u16

The product list maps an item to the houses whose uses make it. That is
Layout 2 (client 2429 on). Layout 1 (clients 805 to 2163) has neither the
product list nor `unknown_after_crafts`: the string table follows the rows.
Nothing in the file names its layout, so it is read with the first layout, in
client order, whose rows end where the string table starts. Full layout in
docs/file-formats/bss/houseinfo_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from typing import NamedTuple

from _common.client_versions import ClientRange, client_order
from _common.pabr_strings import HEADER_SIZE, check_rows_end, checked_string_table_start
from _common.record_reader import RecordReader


FILE_NAME = "houseinfo.bss"

_U8 = struct.Struct("<B")
_U32 = struct.Struct("<I")
_U64 = struct.Struct("<Q")
_HOUSE_HEAD = struct.Struct("<hHIHHIi")
_CRAFT = struct.Struct("<II")
_PRODUCT_HEAD = struct.Struct("<IQ")
_HOUSE_KEY_SIZE = 2


@dataclass(frozen=True)
class HouseInfoLayout:
    """One documented file shape. `number` is its Layout N in the doc."""

    number: int
    # Layout 2 only: the u8 unknown_after_crafts of each row and the product list.
    has_products: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 2429 added unknown_after_crafts and the product list.
LAYOUTS = (
    HouseInfoLayout(2, has_products=True, clients=(ClientRange(2429),)),
    HouseInfoLayout(1, has_products=False, clients=(ClientRange(805, 2163),)),
)


class HouseInfo(NamedTuple):
    """The house rows and the product list, each in file order."""

    houses: list[dict]
    products: list[dict]


def _read_house_keys(reader: RecordReader, count: int) -> list[int]:
    """`count` u16 house keys. Raises ValueError when they run past the rows."""
    if count * _HOUSE_KEY_SIZE > reader.remaining():
        raise ValueError(f"{FILE_NAME}: list of {count:,} house keys runs past the rows")
    return list(reader.unpack(struct.Struct(f"<{count}H")))


def _read_house(reader: RecordReader, layout: HouseInfoLayout) -> dict:
    (
        need_explore_point, affiliated_town, parent_node_key, character_key,
        unknown_0a, house_group, house_floor,
    ) = reader.unpack(_HOUSE_HEAD)
    (need_house_count,) = reader.unpack(_U64)
    need_house_keys = _read_house_keys(reader, need_house_count)
    (craft_count,) = reader.unpack(_U32)
    crafts = [
        dict(zip(("receipe_key", "level"), reader.unpack(_CRAFT)))
        for _ in range(craft_count)
    ]
    # None on Layout 1, which does not store the byte.
    unknown_after_crafts = reader.unpack(_U8)[0] if layout.has_products else None
    return {
        "character_key": character_key,
        "need_explore_point": need_explore_point,
        "affiliated_town": affiliated_town,
        "parent_node_key": parent_node_key,
        "unknown_0a": unknown_0a,
        "house_group": house_group,
        "house_floor": house_floor,
        "need_house_keys": need_house_keys,
        "crafts": crafts,
        "unknown_after_crafts": unknown_after_crafts,
    }


def _read_product(reader: RecordReader) -> dict:
    item_key, house_count = reader.unpack(_PRODUCT_HEAD)
    return {"item_key": item_key, "house_keys": _read_house_keys(reader, house_count)}


def _parse_layout(data: bytes, rows_end: int, layout: HouseInfoLayout) -> HouseInfo:
    reader = RecordReader(data, HEADER_SIZE, rows_end, FILE_NAME)
    count = struct.unpack_from("<I", data, 4)[0]
    houses = [_read_house(reader, layout) for _ in range(count)]
    products: list[dict] = []
    if layout.has_products:
        (product_count,) = reader.unpack(_U32)
        products = [_read_product(reader) for _ in range(product_count)]
    check_rows_end(data, reader.pos, f"{FILE_NAME} {'products' if layout.has_products else 'rows'}")
    return HouseInfo(houses, products)


def parse_houseinfo(data: bytes) -> HouseInfo:
    """Every house row and every product entry (none on Layout 1).

    Read with the first layout, in client order, under which the rows (and on
    Layout 2 the product list) end where the string table starts. Raises
    ValueError on a bad magic, or, naming where each layout broke, when none fits.
    """
    rows_end = checked_string_table_start(data, FILE_NAME)
    breaks: list[str] = []
    for layout in client_order(LAYOUTS, lambda layout: layout.clients):
        try:
            return _parse_layout(data, rows_end, layout)
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
    raise ValueError(f"{FILE_NAME} fits no known layout ({'; '.join(breaks)})")


def products_by_house(products: list[dict]) -> dict[int, list[int]]:
    """House key -> the item keys the product list names for it, each once, in file order."""
    items: dict[int, dict[int, None]] = {}
    for product in products:
        for house_key in product["house_keys"]:
            items.setdefault(house_key, {})[product["item_key"]] = None
    return {house_key: list(keys) for house_key, keys in items.items()}
