"""`quest.dbss`: quest definitions, read in `allquestlist.bss` order.

Thirteen layouts, newest first: Layouts 13 (the live client) to 2 of clients
2063 and later (`scanned.py`, `shapes.py`), whose walk scans for each record's
packed quest ID, and Layout 1 of clients 1717 to 2000 (`layout1.py`), read
field by field. `build_quest_index` keeps the first that reads the whole file;
the other functions dispatch on the index it returns.
Full layouts in docs/file-formats/dbss/quest_dbss.md.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from functools import partial

from _bss.allquestlist.parser import parse_allquestlist_records
from _common.client_versions import ClientRange, client_order
from _common.ui_texture import ui_texture_path
from .layout1 import QuestIndexLayout1, build_quest_index_layout1, parse_quest_record_layout1
from .model import QuestRecord
from .scanned import ScannedQuestIndex, build_scanned_index, parse_quest_record_scanned, quest_icon_path_scanned
from .shapes import (
    LAYOUT_2_SHAPE,
    LAYOUT_3_SHAPE,
    LAYOUT_4_SHAPE,
    LAYOUT_5_SHAPE,
    LAYOUT_6_SHAPE,
    LAYOUT_7_SHAPE,
    LAYOUT_8_SHAPE,
    LAYOUT_9_SHAPE,
    LAYOUT_10_SHAPE,
    LAYOUT_11_SHAPE,
    LAYOUT_12_SHAPE,
    LAYOUT_13_SHAPE,
    ScanShape,
)


QuestIndex = ScannedQuestIndex | QuestIndexLayout1


@dataclass(frozen=True)
class _Layout:
    """One documented Record shape and the walk that indexes it."""

    number: int
    build_index: Callable[[bytes, list[int]], QuestIndex]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs); they only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


def _scanned(number: int, shape: ScanShape, clients: ClientRange) -> _Layout:
    return _Layout(number, partial(build_scanned_index, shape=shape), (clients,))


# Newest first. check_docs cannot walk the scanned fields of Layouts 2 to 13,
# so their clients come from this walk over every NAEU test client: each
# reads by its layout alone. Clients 2005 to 2059 fit no layout.
_LAYOUTS = (
    _scanned(13, LAYOUT_13_SHAPE, ClientRange(3537)),
    _scanned(12, LAYOUT_12_SHAPE, ClientRange(3095, 3482)),
    _scanned(11, LAYOUT_11_SHAPE, ClientRange(2923, 3086)),
    _scanned(10, LAYOUT_10_SHAPE, ClientRange(2794, 2919)),
    _scanned(9, LAYOUT_9_SHAPE, ClientRange(2583, 2783)),
    _scanned(8, LAYOUT_8_SHAPE, ClientRange(2553, 2575)),
    _scanned(7, LAYOUT_7_SHAPE, ClientRange(2498, 2545)),
    _scanned(6, LAYOUT_6_SHAPE, ClientRange(2421, 2492)),
    _scanned(5, LAYOUT_5_SHAPE, ClientRange(2352, 2414)),
    _scanned(4, LAYOUT_4_SHAPE, ClientRange(2259, 2347)),
    _scanned(3, LAYOUT_3_SHAPE, ClientRange(2073, 2250)),
    _scanned(2, LAYOUT_2_SHAPE, ClientRange(2063, 2067)),
    _Layout(1, build_quest_index_layout1, clients=(ClientRange(1717, 2000),)),
)


def build_quest_index(data: bytes, allquestlist_ids: list[int]) -> QuestIndex:
    """Walk every record with the first layout that reads the whole file.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    breaks: list[str] = []
    for layout in client_order(_LAYOUTS, lambda layout: layout.clients):
        try:
            return layout.build_index(data, allquestlist_ids)
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
    raise ValueError(f"quest.dbss fits no known layout ({'; '.join(breaks)})")


def parse_quest_record(data: bytes, index: QuestIndex, row: int) -> QuestRecord:
    if isinstance(index, QuestIndexLayout1):
        return parse_quest_record_layout1(data, index, row)
    return parse_quest_record_scanned(data, index, row)


def _quest_icon_path(data: bytes, index: QuestIndex, row: int) -> str:
    if isinstance(index, QuestIndexLayout1):
        return parse_quest_record_layout1(data, index, row)["icon_path"]
    return quest_icon_path_scanned(data, index, row)


def build_quest_icon_index(data: bytes, allquestlist_data: bytes) -> dict[int, str]:
    """Map packed quest ID to icon path.

    `allquestlist.bss` names the record order the walk needs.
    """
    ids = [record["packed_quest_id"] for record in parse_allquestlist_records(allquestlist_data)]
    index = build_quest_index(data, ids)
    icons: dict[int, str] = {}
    for row, packed_quest_id in enumerate(index.packed_quest_ids):
        icon = _quest_icon_path(data, index, row)
        if icon:
            # A few stored paths carry a doubled separator, such as
            # "Icon/Quest//lost_wagon.dds", which can never match a PAZ entry.
            icons[packed_quest_id] = ui_texture_path(icon.replace("//", "/"))
    return icons
