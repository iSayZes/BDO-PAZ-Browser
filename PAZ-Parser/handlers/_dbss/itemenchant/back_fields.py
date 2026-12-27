"""The named fields of the part of an itemenchant.dbss block after its Message Tail.

`itemenchantbackend.dbss` stores this part of each block a second time, and its
records have the same names (itemenchantbackend_dbss.md). Clients up to 1826 store
the fields before the name instead (`class_array_block.py`) and give them the same
order through `BACK_FIELD_NAMES`. The values are the stored ones.
"""

from __future__ import annotations

import struct

from .class_list_block import BackParts
from .class_list_shapes import BlockShape


BACK_FIELD_NAMES = (
    "item_access_level",
    "repair_time",
    "maxest_percent_for_item_market",
    "minest_percent_for_item_market",
    "base_price_for_item_market",
    "max_register_count_for_item_market",
    "jewel_equip_type",
    "jewel_color_type",
    # Out of 1,000,000.
    "jewel_demolition_rate",
    "collect_tool_type",
    "collect_time",
    # Contribution Points.
    "need_contribute",
    "target_type",
    # See `enchant_difficulty.py`.
    "enchant_difficulty",
    "expiration_period_type",
    "expiration_period_param1",
    "expiration_period_param2",
    # See `connect_ui.py`.
    "connect_ui",
    "market_filter_1",
    "market_filter_2",
    "item_properties",
    "fairy_feed_key",
    # None on clients up to 1292, which do not store it.
    "restore_type",
)

# `item_access_level`, six rates, `repair_time`, four i64 and the Central Market fields.
_PRICE = struct.Struct("<B24xq32xiiqH")
_JEWEL = struct.Struct("<BBi")
# `collect_tool_type` and `collect_time`.
_COLLECT = struct.Struct("<Bq")
_NEED_CONTRIBUTE = struct.Struct("<h")
# `expiration_period_type` to `item_properties`.
_WINDOW = struct.Struct("<BiqiBB4xB")
_FAIRY_FEED_KEY = struct.Struct("<H")


def back_fields(data: bytes, parts: BackParts, shape: BlockShape) -> dict:
    """The fields of the block whose walk found `parts`."""
    return dict(zip(BACK_FIELD_NAMES, (
        *_PRICE.unpack_from(data, parts.price),
        *_JEWEL.unpack_from(data, parts.jewel),
        *_COLLECT.unpack_from(data, parts.jewel + shape.collect_tool_type_at),
        *_NEED_CONTRIBUTE.unpack_from(data, parts.jewel + shape.need_contribute_at),
        data[parts.jewel + shape.target_type_at],
        data[parts.window + shape.enchant_difficulty_at],
        *_WINDOW.unpack_from(data, parts.window + shape.expiration_period_at),
        # The last field before the texts.
        *_FAIRY_FEED_KEY.unpack_from(data, parts.fairy + shape.fairy_part - _FAIRY_FEED_KEY.size),
        data[parts.restore + shape.restore_type_at],
    ), strict=True))
