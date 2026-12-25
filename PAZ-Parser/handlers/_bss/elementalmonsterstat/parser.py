"""`elementalmonsterstat.bss`: the Black Shrine bosses and the monsters of their fights.

    u32 count | count x row
    row: character_key | character_key_dup | unlock_character_key
         | u32 unlock_mental_card_key | f32 offence_stat | f32 defence_stat
         | u8 element_type | u8 level | u8 group | u8 is_boss | u8 monster_part
         | u32 show_reward_count | show_reward_count x reward item
         | f32 position_x | f32 position_y | f32 position_z | f32 min_ap
         | u16 unknown_layout_4_show_rewards_10
    reward item: u32 item_key | 4 bytes padding | i64 count

That is Layout 4 (client 3561 on), with u32 character keys. In Layout 3 they
are u16 and the row ends with `min_ap`.

No PABR magic. Full layouts in docs/file-formats/bss/elementalmonsterstat_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import whole_float
from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange, parse_with_layouts
from _common.record_reader import RecordReader


FILE_NAME = "elementalmonsterstat.bss"

_COUNT = struct.Struct("<I")
_REWARD_ITEM = struct.Struct("<I4sq")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # character_key to show_reward_count.
    head: struct.Struct
    # position_x to min_ap, then the field Layout 4 adds.
    tail: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first. Layouts 2 and 1 of the doc, which end at client 3464, are not read.
LAYOUTS = (
    RowLayout(4, struct.Struct("<IIIIffBBBBBI"), struct.Struct("<ffffH"), (ClientRange(WIDE_KEY_CLIENT),)),
    RowLayout(3, struct.Struct("<HHHIffBBBBBI"), struct.Struct("<ffff"), (ClientRange(3473, LAST_NARROW_KEY_CLIENT),)),
)


def read_reward_items(reader: RecordReader, count: int) -> list[dict]:
    """`count` Reward Items as `{item_key, count}`; the padding is left out.

    Shared with `elementalmonsterreward.bss`, which stores the same 16-byte item.
    """
    items: list[dict] = []
    for _ in range(count):
        item_key, _padding, item_count = reader.unpack(_REWARD_ITEM)
        items.append({"item_key": item_key, "count": item_count})
    return items


def _read_row(reader: RecordReader, layout: RowLayout) -> dict:
    (
        character_key, character_key_dup, unlock_character_key, unlock_mental_card_key,
        offence_stat, defence_stat, element_type, level, group, is_boss, monster_part,
        show_reward_count,
    ) = reader.unpack(layout.head)
    show_rewards = read_reward_items(reader, show_reward_count)
    position_x, position_y, position_z, min_ap, *added = reader.unpack(layout.tail)
    return {
        "character_key": character_key,
        "character_key_dup": character_key_dup,
        "unlock_character_key": unlock_character_key,
        "unlock_mental_card_key": unlock_mental_card_key,
        "offence_stat": whole_float(offence_stat),
        "defence_stat": whole_float(defence_stat),
        "element_type": element_type,
        "level": level,
        "group": group,
        "is_boss": bool(is_boss),
        "monster_part": monster_part,
        "show_reward_count": show_reward_count,
        "show_rewards": show_rewards,
        "position_x": position_x,
        "position_y": position_y,
        "position_z": position_z,
        "min_ap": whole_float(min_ap),
        "unknown_layout_4_show_rewards_10": added[0] if added else None,
    }


def parse_elementalmonsterstat_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout, in client order,
    whose rows end at the end of the file.

    Raises ValueError when no layout fits. `unknown_layout_4_show_rewards_10`
    is None in Layout 3, which does not have it.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))


def _read_rows(data: bytes, layout: RowLayout) -> list[dict]:
    reader = RecordReader(data, 0, len(data), FILE_NAME)
    (count,) = reader.unpack(_COUNT)
    records = [_read_row(reader, layout) for _ in range(count)]
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME}: {reader.remaining():,} bytes left after {count:,} rows")
    return records


def boss_difficulties(data: bytes) -> dict[int, tuple[int, int]]:
    """Boss character key -> (monster_part, level), for the tables keyed by boss.

    Raises ValueError as `parse_elementalmonsterstat_records` does.
    """
    return {
        r["character_key"]: (r["monster_part"], r["level"])
        for r in parse_elementalmonsterstat_records(data)
        if r["is_boss"]
    }
