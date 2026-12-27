"""`elementalmonsterstat.bss`: the Black Shrine bosses and the monsters of their fights.

    u32 count | count x row
    row: character_key | character_key_dup | unlock_character_key
         | u32 unlock_mental_card_key | f32 offence_stat | f32 defence_stat
         | u8 element_type | u8 level | u8 group | u8 is_boss | u8 monster_part
         | u32 show_reward_count | show_reward_count x reward item
         | f32 position_x | f32 position_y | f32 position_z | f32 min_ap
         | u16 unknown_layout_5_show_rewards_10
    reward item: u32 item_key | 4 bytes padding | i64 count

That is Layout 5 (client 3561 on), with u32 character keys. In Layouts 1 to 4
they are u16 and the row ends with `min_ap`. Layouts 1 to 3 store a reward item
as its u32 `item_key` alone. Layout 2 also has no `min_ap`, and Layout 1 also no
`monster_part`. A value its layout does not have is None.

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
_REWARD_KEY = struct.Struct("<I")
_WIDE_HEAD = struct.Struct("<IIIIffBBBBBI")
_NARROW_HEAD = struct.Struct("<HHHIffBBBBBI")
_HEAD_WITHOUT_PART = struct.Struct("<HHHIffBBBBI")
_TAIL_FIELDS = ("position_x", "position_y", "position_z", "min_ap", "unknown_layout_5_show_rewards_10")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # character_key to show_reward_count, without monster_part in Layout 1.
    head: struct.Struct
    # The first of `_TAIL_FIELDS`, as many as the layout has.
    tail: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]
    # Reward Items with a count, or item keys alone.
    has_reward_counts: bool = True


# Newest first.
LAYOUTS = (
    RowLayout(5, _WIDE_HEAD, struct.Struct("<ffffH"), (ClientRange(WIDE_KEY_CLIENT),)),
    RowLayout(4, _NARROW_HEAD, struct.Struct("<ffff"), (ClientRange(3473, LAST_NARROW_KEY_CLIENT),)),
    RowLayout(3, _NARROW_HEAD, struct.Struct("<ffff"), (ClientRange(2726, 3464),), has_reward_counts=False),
    RowLayout(2, _NARROW_HEAD, struct.Struct("<fff"), (ClientRange(2612, 2717),), has_reward_counts=False),
    RowLayout(1, _HEAD_WITHOUT_PART, struct.Struct("<fff"), (ClientRange(2224, 2606),), has_reward_counts=False),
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


def _read_reward_keys(reader: RecordReader, count: int) -> list[dict]:
    """`count` item keys in the shape of `read_reward_items()`, with None as their count."""
    return [{"item_key": reader.unpack(_REWARD_KEY)[0], "count": None} for _ in range(count)]


def _read_row(reader: RecordReader, layout: RowLayout) -> dict:
    (
        character_key, character_key_dup, unlock_character_key, unlock_mental_card_key,
        offence_stat, defence_stat, element_type, level, group, is_boss, *part,
        show_reward_count,
    ) = reader.unpack(layout.head)
    read_items = read_reward_items if layout.has_reward_counts else _read_reward_keys
    show_rewards = read_items(reader, show_reward_count)
    # Older layouts have fewer tail fields.
    tail = {**dict.fromkeys(_TAIL_FIELDS), **dict(zip(_TAIL_FIELDS, reader.unpack(layout.tail), strict=False))}
    min_ap = tail["min_ap"]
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
        "monster_part": part[0] if part else None,
        "show_reward_count": show_reward_count,
        "show_rewards": show_rewards,
        **tail,
        "min_ap": None if min_ap is None else whole_float(min_ap),
    }


def parse_elementalmonsterstat_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout, in client order,
    whose rows end at the end of the file.

    Raises ValueError when no layout fits.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))


def _read_rows(data: bytes, layout: RowLayout) -> list[dict]:
    reader = RecordReader(data, 0, len(data), FILE_NAME)
    (count,) = reader.unpack(_COUNT)
    records = [_read_row(reader, layout) for _ in range(count)]
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME}: {reader.remaining():,} bytes left after {count:,} rows")
    return records


def boss_difficulties(data: bytes) -> dict[int, tuple[int | None, int]]:
    """Boss character key -> (monster_part, level), for the tables keyed by boss.

    `monster_part` is None in Layout 1, which does not have it.

    Raises ValueError as `parse_elementalmonsterstat_records` does.
    """
    return {
        r["character_key"]: (r["monster_part"], r["level"])
        for r in parse_elementalmonsterstat_records(data)
        if r["is_boss"]
    }
