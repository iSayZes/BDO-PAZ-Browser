"""How the itemenchant.dbss blocks of the clients up to 1826 differ from the one of client 1784.

Every block of these clients keeps the same parts in the same order
(`class_array_block.py`). `ArrayShape` holds what a part gained or lost, with
the client 1784 block as its defaults, and each shape below starts from the
next newer one. The byte tables are in itemenchant_dbss.md.
"""

from __future__ import annotations

from dataclasses import dataclass, replace


# A class type has a skill key (u32), an item mesh key (u16) and on clients 1164 to
# 1246 a second skill key. A servant kind has a mesh key and, up to client 1246, a u32.
_SKILL_KEY_SIZE = 4
_MESH_KEY_SIZE = 2
_SERVANT_VALUE_SIZE = 4


@dataclass(frozen=True)
class ArrayShape:
    # Bytes of `extended_slots` and of the list after it, one per slot. The same number is the "no slot" value.
    slot_count: int = 32
    # The class types and servant kinds the Class Skill Block has keys for.
    class_count: int = 101
    servant_count: int = 31
    has_second_skill_keys: bool = False
    has_servant_values: bool = False
    # Two zero bytes after `special_event_type`.
    has_special_event_gap: bool = False
    # The bytes between `trade_type` and `required_level` after the class and servant masks.
    mask_padding: int = 5
    # Above 0, the masks are one byte per class type (32) and per servant kind (this many).
    servant_flags: int = 0
    # The size of the Tail part, and where `family_inventory` is in it, None when it is not stored.
    tail_size: int = 25
    family_inventory_at: int | None = 0x10
    # The entry size of the counted list before the Tail part.
    tail_entry_size: int = 4
    has_awaken_equip_type: bool = True
    has_event_param3: bool = True
    has_is_enchantable: bool = True
    # False when a plain u32 sits in the place of the fifth counted list.
    has_fifth_list: bool = True
    has_end_list: bool = True
    has_end_byte: bool = True
    # False when the block stores eight string table indexes in the place of its texts.
    has_inline_texts: bool = True
    # True when a flag byte before `has_class_skills` turns on a copy of the item's enchant record.
    has_inline_enchant: bool = False

    @property
    def class_mesh_keys_at(self) -> int:
        """Where the item mesh keys of the class types start in the Class Skill Block, after the skill keys."""
        return self.class_count * _SKILL_KEY_SIZE

    @property
    def second_skill_keys_at(self) -> int:
        """Where the second skill keys start in the Class Skill Block, after the servant values."""
        servant_size = _MESH_KEY_SIZE + (_SERVANT_VALUE_SIZE if self.has_servant_values else 0)
        return self.class_count * (_SKILL_KEY_SIZE + _MESH_KEY_SIZE) + self.servant_count * servant_size

    @property
    def class_skills_size(self) -> int:
        second_keys_size = self.class_count * _SKILL_KEY_SIZE if self.has_second_skill_keys else 0
        return self.second_skill_keys_at + second_keys_size


SHAPE_1754 = ArrayShape()
# The one newer than the defaults.
SHAPE_1790 = replace(SHAPE_1754, slot_count=34)
SHAPE_1717 = replace(SHAPE_1754, has_end_byte=False)
SHAPE_1537 = replace(SHAPE_1717, has_end_list=False)
# Client 1481 has 30 servant kinds and the gap, which adds up to the same size.
SHAPE_1500 = replace(SHAPE_1537, has_event_param3=False)
SHAPE_1485 = replace(SHAPE_1500, has_special_event_gap=True)
SHAPE_1462 = replace(SHAPE_1485, servant_count=30, tail_size=22)
SHAPE_1450 = replace(SHAPE_1462, tail_size=21)
SHAPE_1439 = replace(SHAPE_1450, has_fifth_list=False)
SHAPE_1421 = replace(SHAPE_1439, servant_count=29, tail_size=20)
SHAPE_1327 = replace(SHAPE_1421, tail_size=18, family_inventory_at=0x0F)
SHAPE_1321 = replace(SHAPE_1327, tail_entry_size=2)
SHAPE_1304 = replace(SHAPE_1321, tail_size=17)
SHAPE_1292 = replace(SHAPE_1304, tail_size=15, family_inventory_at=None)
SHAPE_1276 = replace(SHAPE_1292, mask_padding=4)
SHAPE_1267 = replace(SHAPE_1276, tail_size=14)
SHAPE_1256 = replace(SHAPE_1267, mask_padding=0, servant_flags=29)
SHAPE_1250 = replace(SHAPE_1256, tail_size=18)
SHAPE_1230 = replace(
    SHAPE_1250, has_is_enchantable=False, has_second_skill_keys=True, has_servant_values=True,
)
SHAPE_1217 = replace(SHAPE_1230, tail_size=14)
SHAPE_1210 = replace(SHAPE_1217, servant_flags=27, servant_count=27)
SHAPE_1203 = replace(SHAPE_1210, tail_size=4)
SHAPE_1192 = replace(SHAPE_1203, tail_size=2)
SHAPE_1183 = replace(SHAPE_1192, has_inline_texts=False)
SHAPE_1173 = replace(SHAPE_1183, has_awaken_equip_type=False)
SHAPE_1167 = replace(SHAPE_1173, tail_size=1)
SHAPE_1164 = replace(SHAPE_1167, class_count=32)
SHAPE_1156 = replace(SHAPE_1164, has_second_skill_keys=False, servant_flags=24, servant_count=24)
SHAPE_1118 = replace(SHAPE_1156, servant_flags=23, servant_count=23)
SHAPE_1096 = replace(SHAPE_1118, tail_size=0, has_inline_enchant=True)
