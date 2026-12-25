"""`servantupgrade.dbss`: ship upgrade recipes, grouped by the ship before the upgrade.

    u32 group_count | group_count x (u32 upgrade_count | upgrade_count x Upgrade)
    Upgrade: character_id | upgrade_character_id
             | 4 x Item main_items | 10 x Item sub_items
    Item: u32 item_key | u64 count

`servantupgradeoffset.dbss` indexes each upgrade per ship and target ship.
The ship IDs of both files are u32 in Layout 2 (client 3561 on, a 176-byte
upgrade) and u16 in Layout 1 (a 172-byte upgrade). Layouts in
docs/file-formats/dbss/servantupgrade_dbss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import KeyLayout, character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.record_reader import RecordReader


FILE_NAME = "servantupgrade.dbss"
OFFSET_FILE = "servantupgradeoffset.dbss"

LAYOUTS = character_key_layouts(2, first_client=1346)

_U32 = struct.Struct("<I")
_ITEM = struct.Struct("<IQ")
_MAIN_ITEMS = 4
_SUB_ITEMS = 10


def _items(reader: RecordReader, slots: int) -> list[dict]:
    return [dict(zip(("item_key", "count"), reader.unpack(_ITEM), strict=True)) for _ in range(slots)]


def _parse_upgrade(reader: RecordReader, ships: struct.Struct, group_index: int) -> dict:
    character_id, upgrade_character_id = reader.unpack(ships)
    return {
        "character_id": character_id,
        "upgrade_character_id": upgrade_character_id,
        "group_index": group_index,
        "main_items": _items(reader, _MAIN_ITEMS),
        "sub_items": _items(reader, _SUB_ITEMS),
    }


def parse_servantupgrade_records(data: bytes) -> list[dict]:
    """Every upgrade in file order, with the index of its group, read with the
    first layout, in client order, that fits.

    Raises ValueError, naming where each layout broke, when none fits: an
    upgrade runs past the file, a group mixes ships, or bytes follow the last
    declared group.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_groups(data, struct.Struct(f"<2{layout.code}")))


def _parse_groups(data: bytes, ships: struct.Struct) -> list[dict]:
    reader = RecordReader(data, 0, len(data), FILE_NAME)
    (group_count,) = reader.unpack(_U32)
    records: list[dict] = []
    for group_index in range(group_count):
        (upgrade_count,) = reader.unpack(_U32)
        upgrades = [_parse_upgrade(reader, ships, group_index) for _ in range(upgrade_count)]
        group_ships = {upgrade["character_id"] for upgrade in upgrades}
        if len(group_ships) > 1:
            raise ValueError(f"{FILE_NAME} group {group_index} holds ships {sorted(group_ships)}")
        records.extend(upgrades)
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME}: {reader.remaining():,} bytes follow group {group_count}")
    return records


def parse_servantupgrade_offset_records(data: bytes) -> list[dict]:
    """One row per indexed upgrade: ship, target ship, offset and size, in file order.

    Raises ValueError when under neither layout the groups end at the last byte.
    """
    return parse_with_layouts(LAYOUTS, OFFSET_FILE, lambda layout: _parse_offset_groups(data, layout))


def _parse_offset_groups(data: bytes, layout: KeyLayout) -> list[dict]:
    # character_id | u32 upgrade_count, then the rows: upgrade_character_id | u32 offset | u32 size
    group_head = struct.Struct(f"<{layout.code}I")
    offset_row = struct.Struct(f"<{layout.code}II")
    reader = RecordReader(data, 0, len(data), OFFSET_FILE)
    (group_count,) = reader.unpack(_U32)
    rows: list[dict] = []
    for _ in range(group_count):
        character_id, upgrade_count = reader.unpack(group_head)
        for _ in range(upgrade_count):
            upgrade_character_id, offset, size = reader.unpack(offset_row)
            rows.append(
                {
                    "character_id": character_id,
                    "upgrade_character_id": upgrade_character_id,
                    "offset": offset,
                    "size": size,
                }
            )
    if not reader.at_end():
        raise ValueError(f"{OFFSET_FILE}: {reader.remaining():,} bytes follow group {group_count}")
    return rows
