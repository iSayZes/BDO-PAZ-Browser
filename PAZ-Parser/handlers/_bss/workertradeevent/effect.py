"""Text of the Effect column of `workertradeevent.bss`.

The meaning of the values per event type follows the developer comments of the
source sheet (workertradeevent_bss.md, Event Types).
"""

from __future__ import annotations

from _common.item_key import item_count_text
from _common.rate import rate_percent


GOODS_BREAK = 1
PRICE_UP = 2
SPEED_UP = 3
MONEY_GAINED = 4
PRICE_DOWN = 5
SPEED_DOWN = 6
ITEM_GAINED = 7
_RATE_TYPES = frozenset({PRICE_UP, SPEED_UP, PRICE_DOWN, SPEED_DOWN})


def effect_text(record: dict) -> str:
    """`50% (≤ 30%)`, `3%`, `10,000` or `Silver x1`, or the bare first value of an unknown type."""
    event_type, value, second = record["event_type"], record["event_value_1"], record["event_value_2"]
    if event_type == GOODS_BREAK:
        return f"{rate_percent(value)} (≤ {rate_percent(second)})"
    if event_type in _RATE_TYPES:
        return rate_percent(value)
    if event_type == ITEM_GAINED:
        return item_count_text(value, second)
    return f"{value:,}"
