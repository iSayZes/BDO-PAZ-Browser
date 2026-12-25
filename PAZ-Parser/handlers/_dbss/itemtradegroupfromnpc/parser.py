"""`itemtradegroupfromnpc.dbss`: item groups per NPC, in the client 1784 shape.

    u32 count | count x (u16 character_id | u32 item_count | item_count x entry)

    entry: u16 character_id | u32 item_id | str16 condition
           | 0x6D bytes of trade members, the itemtradegrouptonpc.dbss Layout 1 tail

Client 3473 ships the count `0` and no groups. On client 1784 the entries
are the Layout 1 entry of `itemtradegrouptonpc.dbss`, read by its
`read_layout_1_entry()`, so the record keys match and its handler draws both
tables. `territory_trade_no` and `is_for_magnate` are the
`BuyingFromNpc_Table` columns only this file fills. Layout in
docs/file-formats/dbss/itemtradegroupfromnpc_dbss.md.
"""

from __future__ import annotations

from _dbss.itemtradegrouptonpc.parser import read_groups, read_layout_1_entry


FILE_NAME = "itemtradegroupfromnpc.dbss"
OFFSET_FILE = "itemtradegroupfromnpcoffset.dbss"


def parse_itemtradegroupfromnpc_records(data: bytes) -> list[dict]:
    """One record per item entry, in file order; none for the empty table of the live client.

    Raises ValueError when a group or entry runs past the file, an entry names
    another character than its group, or bytes follow the last group.
    """
    return read_groups(data, FILE_NAME, read_layout_1_entry)
