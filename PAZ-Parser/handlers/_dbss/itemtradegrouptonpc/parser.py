"""`itemtradegrouptonpc.dbss`: the trade goods listed under each trade NPC.

    u32 count | count x (character_id | u32 item_count | item_count x entry)

Each entry repeats the key, then holds the u32 item ID, the trade group type
(the code `itemtradeetc.bss` pairs for the desert buff), the sell-to-NPC
flag, the territory supply number and three bytes the server copies from the
item (`TradeType`, `CommerceType`, `PriceType`). The price and stock members
between them are zero on clients 1784 and 3474. No `PABR` magic and no string
table. `itemtradegrouptonpcoffset.dbss` points at each group, so reading the
groups in order needs no index.

Layout 3 (client 3561 on) has a u32 `character_id` in the group and the entry,
Layouts 2 and 1 a u16. The entry is 129 bytes in Layout 3 and 127 in Layout 2
(clients 2726 to 3537). The Layout 1 entry (clients 1329 to 2717) holds a
counted `condition` string after the item ID and four more members after
`territory_supply_no`, so it is 123 bytes plus the text.
`itemtradegroupfromnpc.dbss` reads its entries with the same Layout 1 reader.
Nothing in the file names its layout, so it is read with the first layout, in
client order, whose groups end at the last byte. Layout in
docs/file-formats/dbss/itemtradegrouptonpc_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass

from _common.binary import u32
from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange, parse_with_layouts
from _common.record_reader import RecordReader


FILE_NAME = "itemtradegrouptonpc.dbss"
OFFSET_FILE = "itemtradegrouptonpcoffset.dbss"

COUNT_SIZE = 4
# character key, u32 item count.
GROUP_HEADER = struct.Struct("<HI")
_WIDE_GROUP_HEADER = struct.Struct("<II")

# Layouts 3 and 2: character_id | u32 item_id | 48 bytes of price rate members
# | u8 trade_group_type | u8 is_sell_to_npc | 51 bytes of price and stock members
# | u16 territory_supply_no | bytes[15] unknown_6d | u8 trade_type
# | u8 commerce_type | u8 price_type
_ENTRY_TAIL = "I48xBB51xH15xBBB"
_LAYOUT_3_ENTRY = struct.Struct(f"<I{_ENTRY_TAIL}")
_LAYOUT_2_ENTRY = struct.Struct(f"<H{_ENTRY_TAIL}")
assert (_LAYOUT_3_ENTRY.size, _LAYOUT_2_ENTRY.size) == (129, 127)

# Layout 1: u16 character_id | u32 item_id | str16 condition | tail
_LAYOUT_1_HEAD = struct.Struct("<HI")
# After condition: bytes[40] price rate members | u8 trade_group_type
# | u8 is_sell_to_npc | bytes[51] price and stock members | u16 territory_supply_no
# | u16 territory_trade_no | i32 get_selling_trade_exp_rate | i32 event_price_rate_per_sell
# | u8 is_for_magnate | u8 trade_type | u8 commerce_type | u8 price_type
_LAYOUT_1_TAIL = struct.Struct("<40xBB51xHH8xBBBB")
_LAYOUT_1_TAIL_SIZE = 0x6D
assert _LAYOUT_1_TAIL.size == _LAYOUT_1_TAIL_SIZE

EntryReader = Callable[[RecordReader], dict]


def read_layout_3_entry(reader: RecordReader) -> dict:
    """One 129-byte entry."""
    return _read_fixed_entry(reader, _LAYOUT_3_ENTRY)


def read_layout_2_entry(reader: RecordReader) -> dict:
    """One 127-byte entry."""
    return _read_fixed_entry(reader, _LAYOUT_2_ENTRY)


def _read_fixed_entry(reader: RecordReader, entry: struct.Struct) -> dict:
    """One Layout 3 or 2 entry. They do not store the three Layout 1-only fields, which are None."""
    (
        character_id, item_id, trade_group_type, is_sell_to_npc,
        territory_supply_no, trade_type, commerce_type, price_type,
    ) = reader.unpack(entry)
    return {
        "character_id": character_id,
        "item_id": item_id,
        "condition": None,
        "trade_group_type": trade_group_type,
        "commerce_type": commerce_type,
        "is_sell_to_npc": is_sell_to_npc,
        "territory_supply_no": territory_supply_no,
        "territory_trade_no": None,
        "is_for_magnate": None,
        "trade_type": trade_type,
        "price_type": price_type,
    }


def read_layout_1_entry(reader: RecordReader) -> dict:
    """One entry with its condition string, the shape of client 1784."""
    character_id, item_id = reader.unpack(_LAYOUT_1_HEAD)
    condition = reader.text(wide=True)
    (
        trade_group_type, is_sell_to_npc, territory_supply_no, territory_trade_no,
        is_for_magnate, trade_type, commerce_type, price_type,
    ) = reader.unpack(_LAYOUT_1_TAIL)
    return {
        "character_id": character_id,
        "item_id": item_id,
        "condition": condition,
        "trade_group_type": trade_group_type,
        "commerce_type": commerce_type,
        "is_sell_to_npc": is_sell_to_npc,
        "territory_supply_no": territory_supply_no,
        "territory_trade_no": territory_trade_no,
        "is_for_magnate": is_for_magnate,
        "trade_type": trade_type,
        "price_type": price_type,
    }


def read_groups(
    data: bytes,
    file_name: str,
    read_entry: EntryReader,
    group_header: struct.Struct = GROUP_HEADER,
) -> list[dict]:
    """One record per item entry, in file order, each read with `read_entry`.

    Raises ValueError when a group or entry runs past the file, an entry names
    another character than its group, or bytes follow the last group.
    """
    if len(data) < COUNT_SIZE:
        raise ValueError(f"{file_name} is too short to hold its group count")

    reader = RecordReader(data, COUNT_SIZE, len(data), file_name)
    records: list[dict] = []
    for _ in range(u32(data, 0)):
        character_id, item_count = reader.unpack(group_header)
        for _ in range(item_count):
            start = reader.pos
            record = read_entry(reader)
            if record["character_id"] != character_id:
                raise ValueError(
                    f"{file_name} entry at 0x{start:X} names character {record['character_id']}, its group {character_id}"
                )
            records.append(record)
    if not reader.at_end():
        raise ValueError(f"{file_name} groups end at 0x{reader.pos:X} but the file holds {len(data):,} bytes")
    return records


@dataclass(frozen=True)
class TradeGroupLayout:
    """One documented Item Entry shape. `number` is its Layout N in the doc."""

    number: int
    read_entry: EntryReader
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    group_header: struct.Struct = GROUP_HEADER


# Newest first. Client 3561 widened character_id. Client 2726 dropped the condition
# text and changed the tail.
LAYOUTS = (
    TradeGroupLayout(3, read_layout_3_entry, (ClientRange(WIDE_KEY_CLIENT),), _WIDE_GROUP_HEADER),
    TradeGroupLayout(2, read_layout_2_entry, (ClientRange(2726, LAST_NARROW_KEY_CLIENT),)),
    TradeGroupLayout(1, read_layout_1_entry, (ClientRange(1329, 2717),)),
)


def parse_itemtradegrouptonpc_records(data: bytes) -> list[dict]:
    """One record per item entry, in file order, read with the first layout
    (in client order) whose groups end at the last byte of the file.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_groups(data, FILE_NAME, layout.read_entry, layout.group_header),
    )
