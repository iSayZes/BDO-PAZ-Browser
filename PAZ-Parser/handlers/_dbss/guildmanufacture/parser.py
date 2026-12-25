"""`guildmanufacture.dbss`: the Guild Crafting recipes, one per product item.

A u32 row count, then variable rows: the u32 product item key (the key
`guildmanufactureoffset.dbss` stores), the u32 `itemexchangesource.bss` key,
the product item key again, three u64 values (time, price, product limit),
six u32 required item keys and their six u64 counts, a u8 category, a u32
count of guild house character keys, and a u32 guild skill key.
`guildmanufactureoffset.dbss` points 4 bytes into a row, at the exchange
key, so the walk from the start needs no index. A guild house key is a u32 in
Layout 3 (client 3561 on) and a u16 in Layout 2 (clients 2726 to 3537) and
Layout 1. Layout 1 (clients 1346 to 2717) stores the exchange key as a u16,
so its rows are 2 bytes shorter. Nothing in the file names its layout, so it
is read with the first layout, in client order, whose rows end at the last
byte. Full layout in docs/file-formats/dbss/guildmanufacture_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange, parse_with_layouts


FILE_NAME = "guildmanufacture.dbss"
OFFSET_FILE = "guildmanufactureoffset.dbss"

# The slots the Guild Crafting window shows (`__eGuildManufactureRequiredItemCount`
# in panel_guild_manufacture_all_1.luac); an empty slot holds key 0.
REQUIRED_ITEM_SLOTS = 6

_COUNT_SIZE = 4
_REQUIRED_KEYS = struct.Struct(f"<{REQUIRED_ITEM_SLOTS}I")
_REQUIRED_COUNTS = struct.Struct(f"<{REQUIRED_ITEM_SLOTS}Q")
# category, guild_house_count
_HOUSE_HEAD = struct.Struct("<BI")
_SKILL_KEY = struct.Struct("<I")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # product_item_key, exchange_item_key, product_item_key_dup, time, price, product_item_limit
    head: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    # `struct` code of one guild house character key.
    house_key_code: str = "H"


# Newest first. Client 3561 widened the guild house keys, client 2726 widened exchange_item_key from u16 to u32.
LAYOUTS = (
    RowLayout(3, struct.Struct("<IIIQQQ"), (ClientRange(WIDE_KEY_CLIENT),), house_key_code="I"),
    RowLayout(2, struct.Struct("<IIIQQQ"), (ClientRange(2726, LAST_NARROW_KEY_CLIENT),)),
    RowLayout(1, struct.Struct("<IHIQQQ"), (ClientRange(1346, 2717),)),
)


def _parse_row(data: bytes, offset: int, layout: RowLayout) -> tuple[dict, int]:
    """One row at `offset` and the offset after it.

    Raises ValueError when the row runs past the end of the file.
    """
    head = layout.head
    houses_offset = offset + head.size + _REQUIRED_KEYS.size + _REQUIRED_COUNTS.size + _HOUSE_HEAD.size
    if houses_offset > len(data):
        raise ValueError(f"row at 0x{offset:X} runs past the end of the file")
    product_item_key, exchange_item_key, product_item_key_dup, time, price, product_item_limit = (
        head.unpack_from(data, offset)
    )
    keys_offset = offset + head.size
    counts_offset = keys_offset + _REQUIRED_KEYS.size
    required_item_keys = list(_REQUIRED_KEYS.unpack_from(data, keys_offset))
    required_item_counts = list(_REQUIRED_COUNTS.unpack_from(data, counts_offset))
    category, guild_house_count = _HOUSE_HEAD.unpack_from(data, counts_offset + _REQUIRED_COUNTS.size)

    skill_offset = houses_offset + guild_house_count * struct.calcsize(f"<{layout.house_key_code}")
    end = skill_offset + _SKILL_KEY.size
    if end > len(data):
        raise ValueError(
            f"row at 0x{offset:X} lists {guild_house_count:,} guild houses and runs past the end of the file"
        )
    guild_house_keys = list(struct.unpack_from(f"<{guild_house_count}{layout.house_key_code}", data, houses_offset))
    (skill_key,) = _SKILL_KEY.unpack_from(data, skill_offset)
    record = {
        "product_item_key": product_item_key,
        "exchange_item_key": exchange_item_key,
        "product_item_key_dup": product_item_key_dup,
        "time": time,
        "price": price,
        "product_item_limit": product_item_limit,
        "required_item_keys": required_item_keys,
        "required_item_counts": required_item_counts,
        "category": category,
        "guild_house_count": guild_house_count,
        "guild_house_keys": guild_house_keys,
        "skill_key": skill_key,
    }
    return record, end


def _parse_rows(data: bytes, layout: RowLayout) -> list[dict]:
    count = u32(data, 0)
    records = []
    offset = _COUNT_SIZE
    for _ in range(count):
        record, offset = _parse_row(data, offset, layout)
        records.append(record)
    if offset != len(data):
        raise ValueError(f"{count:,} rows end at 0x{offset:X}, the file is {len(data):,} bytes")
    return records


def parse_guildmanufacture_records(data: bytes) -> list[dict]:
    """Every row, in file order, read with the first layout (in client order)
    under which the rows end at the last byte of the file.

    Raises ValueError, naming where each layout broke, when no layout reads
    the file as the row count followed by exactly that many rows.
    """
    if len(data) < _COUNT_SIZE:
        raise ValueError(f"{FILE_NAME} is too short to hold its row count")

    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_rows(data, layout))
