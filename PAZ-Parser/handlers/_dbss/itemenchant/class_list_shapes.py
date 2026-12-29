"""How the itemenchant.dbss blocks of the clients from 1832 on differ from the one of client 3435.

Every block of these clients keeps the same parts in the same order, only the
texts after the icon moved twice (`class_list_block.py`). `BlockShape` holds what
a part gained or lost, with the client 3435 block as its defaults, and each older
shape below starts from the next newer one. The byte tables are in
itemenchant_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass, replace

from .class_array_shapes import SHAPE_1754, ArrayShape
from .life_slots import NO_LIFE_EQUIP_TYPE


# The Message Tail holds `is_removable` from this offset on, when it is long enough.
_IS_REMOVABLE_IN_TAIL = 0x11
# The Message Tail is this long once it holds `enhancement_type`.
_TAIL_WITH_ENHANCEMENT_TYPE = 0x11


@dataclass(frozen=True)
class TextOrder:
    """The texts after the icon: those before the Message Tail and those after the lists.

    `late` has one entry per text, True for UTF-16 and False for ASCII (`back_parts`).
    """

    message_count: int
    late: tuple[bool, ...]


# Three messages first, then the use condition, `acquire_action` and the description.
_MESSAGES_FIRST = TextOrder(3, (True, False, True))
# The description, then the three messages.
_DESCRIPTION_FIRST = TextOrder(4, (True, False))
# All six late, in the order of the clients up to 1784.
_ALL_LATE = TextOrder(0, (True, True, True, False, True, True))


@dataclass(frozen=True)
class BlockShape:
    # Bytes of `extended_slots`, one per slot. The same number is the "no slot" value.
    slot_count: int = 46
    # True when a u32 count and that many bytes follow the masks, False for a single byte.
    has_counted_5d: bool = True
    # Each of the three contents event parameters.
    event_param: struct.Struct = struct.Struct("<q")
    # A byte between `is_enchantable` and `is_term`.
    has_byte_after_a5: bool = False
    character_id: struct.Struct = struct.Struct("<H")
    # The entries of the two lists of the Class Skill Block: a class type (u8) and an
    # item mesh key in the first, a servant kind (u8) and its mesh key in the second.
    mesh_entry: struct.Struct = struct.Struct("<BI")
    # Set when the Class Skill Block stores arrays per class type in the place of the lists.
    class_arrays: ArrayShape | None = None
    # A second counted list, of u16, between the u32 list and `enchant_key`.
    has_second_value_list: bool = False
    icon_tail: int = 18
    texts: TextOrder = _MESSAGES_FIRST
    # The size of the Message Tail, up to the second list of one byte per slot.
    message_tail: int = 0x2B
    # Counted from its start, None when the block does not store them.
    life_equip_type_at: int | None = 0x29
    life_restrict_type_at: int | None = 0x2A
    # What `life_equip_type` holds on an item that is not Life Skill gear.
    no_life_equip_type: int = NO_LIFE_EQUIP_TYPE
    # The bytes between that slot list and `item_access_level`.
    slot_gap: int = 1
    # The fixed parts after them, each up to the count of the next list.
    price_part: int = 107
    jewel_part: int = 32
    # True when the popup result items have a u64 count and 16 bytes each, False for a u32 count and 12 bytes.
    has_wide_popup_items: bool = False
    character_entry: int = 4
    window_part: int = 35
    fairy_part: int = 14
    # Where the named fields of those parts are, each counted from the start of its part (`back_fields.py`).
    collect_tool_type_at: int = 0x06
    need_contribute_at: int = 0x13
    target_type_at: int = 0x17
    enchant_difficulty_at: int = 0x09
    expiration_period_at: int = 0x0A
    # After the last text: the bytes between the two lists, and those up to the block end.
    restore_part: int = 1
    restore_type_at: int = 0x00
    end_part: int = 16
    # The crystal group counted from the block end, None when it is not stored.
    crystal_group_from_end: int | None = 2

    @property
    def is_removable_at(self) -> int:
        """Where `is_removable` is, from the start of the Message Tail."""
        if self.message_tail > _IS_REMOVABLE_IN_TAIL:
            return _IS_REMOVABLE_IN_TAIL
        # The last byte before `item_access_level`.
        return self.message_tail + self.slot_count + self.slot_gap - 1

    @property
    def has_enhancement_type(self) -> bool:
        return self.message_tail >= _TAIL_WITH_ENHANCEMENT_TYPE


SHAPE_3435 = BlockShape()
SHAPE_3561 = replace(SHAPE_3435, slot_count=47, character_id=struct.Struct("<I"), character_entry=8)
SHAPE_3426 = replace(SHAPE_3435, message_tail=0x2E, life_restrict_type_at=0x2D, no_life_equip_type=36)
SHAPE_3412 = replace(SHAPE_3426, message_tail=0x29, life_equip_type_at=None, life_restrict_type_at=None)
SHAPE_3402 = replace(
    SHAPE_3412, message_tail=0x14, slot_gap=3, jewel_part=36, window_part=41, fairy_part=15,
    restore_part=5, end_part=18, need_contribute_at=0x14, target_type_at=0x1A,
    enchant_difficulty_at=0x0C, expiration_period_at=0x0F, restore_type_at=0x03,
)
SHAPE_3396 = replace(SHAPE_3402, message_tail=0x12, end_part=20, crystal_group_from_end=4)
SHAPE_3387 = replace(SHAPE_3396, message_tail=0x11, slot_gap=4, price_part=108)
SHAPE_3381 = replace(SHAPE_3387, mesh_entry=struct.Struct("<BH"))
SHAPE_3203 = replace(SHAPE_3381, event_param=struct.Struct("<i"))
SHAPE_3177 = replace(SHAPE_3203, has_counted_5d=False)
SHAPE_3037 = replace(SHAPE_3177, has_wide_popup_items=True)
SHAPE_2900 = replace(SHAPE_3037, icon_tail=17)
SHAPE_2601 = replace(SHAPE_2900, window_part=43)
SHAPE_2498 = replace(SHAPE_2601, slot_count=45)
SHAPE_2444 = replace(SHAPE_2498, restore_part=6, restore_type_at=0x04)
SHAPE_2302 = replace(SHAPE_2444, message_tail=0x09)
SHAPE_2259 = replace(SHAPE_2302, slot_count=34)
SHAPE_2218 = replace(
    SHAPE_2259, icon_tail=21, slot_gap=5, jewel_part=40, end_part=19, crystal_group_from_end=3,
    collect_tool_type_at=0x0A, need_contribute_at=0x18, target_type_at=0x1E,
)
SHAPE_2196 = replace(SHAPE_2218, message_tail=0x08)
SHAPE_2189 = replace(SHAPE_2196, class_arrays=replace(SHAPE_1754, has_second_skill_keys=True))
SHAPE_2151 = replace(SHAPE_2189, has_byte_after_a5=True, has_second_value_list=True)
SHAPE_2142 = replace(SHAPE_2151, class_arrays=SHAPE_1754)
SHAPE_2107 = replace(SHAPE_2142, end_part=18, crystal_group_from_end=2)
SHAPE_2089 = replace(SHAPE_2107, message_tail=0, fairy_part=23, crystal_group_from_end=6)
SHAPE_2073 = replace(SHAPE_2089, end_part=16, crystal_group_from_end=None)
SHAPE_1996 = replace(SHAPE_2073, end_part=12, texts=_DESCRIPTION_FIRST)
SHAPE_1933 = replace(SHAPE_1996, end_part=0, texts=_ALL_LATE)
SHAPE_1832 = replace(SHAPE_1933, price_part=84)
