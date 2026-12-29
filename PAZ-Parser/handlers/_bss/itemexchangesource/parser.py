"""`itemexchangesource.bss`: item exchanges, the recipes of workers, houses, guilds and boxes.

    PABR | u32 count | count x row | string table | u32 string_table_start | u32 0

    row:  u32 key | u32 key_dup | u8 is_blocked_npc_work | u8 exchange_type
          | material crafting_recipe_item | material public_need_item | material private_need_item
          | u32 material_count | material_count x material
          | material source_item (copy of the first) | u8 product_category
          | i32 product_exp_skill_point | i64 exp | u64 product_time | i16 using_endurance
          | u32 product_drop_key | u32 luck_drop_key | u32 craft_character_key | u32 icon_ref
          | u32 description_ref | u32 detail_description_ref | i32[15] life_level_condition
          | u8 work_ani_type | i32 dynamic_enchant_level_index
          | u64 repeat_group_key_count | repeat_group_key_count x u16
          | i32 daily_working_count | i32 first_working_index | u32 contents_group_count
          | contents_group_count x u32 hash | u32 text_no
    material: u32 item_key | u64 count

That is Layout 3 (client 3561 on). `craft_character_key` is a u16 in Layout 2
(clients 2726 to 3537), and Layout 1 (clients 1280 to 2717) also stores
key, key_dup, product_drop_key and luck_drop_key as u16. Nothing in the file
names its layout, so it is read with the first layout, in client order, whose
rows end where the string table starts.

The `*_ref` fields index the string table. String 0 is empty. The three item
slots before the materials, the two experience fields and
`life_level_condition` are 0 on every client and skipped. Full layout in docs/file-formats/bss/itemexchangesource_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import (
    HEADER_SIZE,
    check_rows_end,
    checked_string_table_start,
    read_string_table,
)
from _common.record_reader import RecordReader

FILE_NAME = "itemexchangesource.bss"
_MATERIAL = struct.Struct("<IQ")
_TAIL = struct.Struct("<iiI")
_U32 = struct.Struct("<I")
_U16_SIZE = 2


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # key | key_dup | is_blocked_npc_work | exchange_type | three item slots (skipped) | material_count
    head: struct.Struct
    # From source_item (skipped, it repeats the first material) to repeat_group_key_count.
    body: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


def _row_layout(number: int, key_format: str, character_format: str, clients: tuple[ClientRange, ...]) -> RowLayout:
    """`key_format` is the struct code of key, key_dup and both drop keys, `character_format` that of craft_character_key."""
    return RowLayout(
        number,
        struct.Struct(f"<{key_format * 2}BB36xI"),
        struct.Struct(f"<12xB12xQh{key_format * 2}{character_format}III60xBiQ"),
        clients,
    )


# Newest first. Client 2726 widened the keys and both drop keys from u16 to u32,
# client 3561 craft_character_key.
LAYOUTS = (
    _row_layout(3, "I", "I", (ClientRange(3561),)),
    _row_layout(2, "I", "H", (ClientRange(2726, 3537),)),
    _row_layout(1, "H", "H", (ClientRange(1280, 2717),)),
)


@dataclass(frozen=True)
class Material:
    # enchant_level << 24 | item_id
    item_key: int
    count: int


@dataclass(frozen=True)
class ItemExchange:
    key: int
    exchange_type: int
    materials: tuple[Material, ...]
    product_category: int
    # Milliseconds; the worker windows show it divided by 1,000 as the workload.
    product_time: int
    product_drop_key: int
    luck_drop_key: int
    craft_character_key: int
    icon_path: str
    description_kr: str
    detail_description_kr: str
    work_ani_type: int
    # The slots as stored: a row with one key holds a 0 and the key.
    repeat_group_keys: tuple[int, ...]
    daily_working_count: int
    first_working_index: int
    contents_group_hashes: tuple[int, ...]
    is_blocked_npc_work: int
    using_endurance: int
    # The material slot with a dynamic enchant level, -1 for none.
    dynamic_enchant_level_index: int
    # Row number of the exchange's texts in Head_LanguageData_*.dbss (LOC type 24), 0 for none.
    text_no: int


def parse_itemexchangesource_records(data: bytes) -> list[ItemExchange]:
    """Every row in file order.

    Raises ValueError on a bad magic, a row that runs into the string table,
    a `key_dup` that differs from `key`, a string index past the table, or
    when the rows do not end where the string table starts.
    """
    end = checked_string_table_start(data, FILE_NAME)
    strings = read_string_table(data)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, end, strings, layout))


def build_exchange_name_kr_index(data: bytes) -> dict[int, str]:
    """The `EXCHANGE_NAME_KR` index: every exchange key to its Korean name, '' when it has none.

    Every row is kept, so the index also tells which keys have a row to link to.
    Read it through `_common/item_exchange.py`.
    """
    return {exchange.key: exchange.description_kr for exchange in parse_itemexchangesource_records(data)}


def _read_rows(data: bytes, end: int, strings: list[str], layout: RowLayout) -> list[ItemExchange]:
    pos = HEADER_SIZE
    rows: list[ItemExchange] = []
    for _ in range(u32(data, 4)):
        reader = RecordReader(data, pos, end, f"{FILE_NAME} row at 0x{pos:X}")
        rows.append(_read_row(reader, strings, layout))
        pos = reader.pos
    check_rows_end(data, pos, f"{FILE_NAME} rows")
    return rows


def _read_row(reader: RecordReader, strings: list[str], layout: RowLayout) -> ItemExchange:
    key, key_dup, is_blocked_npc_work, exchange_type, material_count = reader.unpack(layout.head)
    if key_dup != key:
        raise ValueError(f"{FILE_NAME} row {key} repeats its key as {key_dup}")
    materials = tuple(Material(*reader.unpack(_MATERIAL)) for _ in range(material_count))
    (
        product_category, product_time, using_endurance, product_drop_key, luck_drop_key,
        craft_character_key, icon_ref, description_ref, detail_description_ref,
        work_ani_type, dynamic_enchant_level_index, repeat_group_count,
    ) = reader.unpack(layout.body)
    if repeat_group_count * _U16_SIZE > reader.remaining():
        raise ValueError(f"{FILE_NAME} row {key} holds {repeat_group_count:,} repeat group keys, more than fit")
    repeat_group_keys = reader.unpack(struct.Struct(f"<{repeat_group_count}H"))
    daily_working_count, first_working_index, hash_count = reader.unpack(_TAIL)
    contents_group_hashes = reader.unpack(struct.Struct(f"<{hash_count}I"))
    (text_no,) = reader.unpack(_U32)
    return ItemExchange(
        key=key,
        exchange_type=exchange_type,
        materials=materials,
        product_category=product_category,
        product_time=product_time,
        product_drop_key=product_drop_key,
        luck_drop_key=luck_drop_key,
        craft_character_key=craft_character_key,
        icon_path=_string(strings, icon_ref, key),
        description_kr=_string(strings, description_ref, key),
        detail_description_kr=_string(strings, detail_description_ref, key),
        work_ani_type=work_ani_type,
        repeat_group_keys=repeat_group_keys,
        daily_working_count=daily_working_count,
        first_working_index=first_working_index,
        contents_group_hashes=contents_group_hashes,
        is_blocked_npc_work=is_blocked_npc_work,
        using_endurance=using_endurance,
        dynamic_enchant_level_index=dynamic_enchant_level_index,
        text_no=text_no,
    )


def _string(strings: list[str], index: int, key: int) -> str:
    if index >= len(strings):
        raise ValueError(f"{FILE_NAME} row {key} points at string {index}, past the string table")
    return strings[index]
