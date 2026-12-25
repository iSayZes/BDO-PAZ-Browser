"""`itemscore.dbss`, read from files built here: the live client does not ship it."""

from __future__ import annotations

import struct

import pytest

from bdo_models import PazEntry
from bdo_preview import set_handler_client

from .handler import ItemScoreHandler, item_score_offset_handler
from .parser import FILE_NAME, parse_itemscore_records


_ENTRY = PazEntry("", f"gamecommondata/binary/{FILE_NAME}", 0, 0, 0, 0, 0)
_COUNT = struct.pack("<I", 2)
_LAYOUT_2 = _COUNT + struct.pack("<8I", 725501, 725501, 3, 0, 725506, 725506, 0, 100_000)
_LAYOUT_1 = _COUNT + struct.pack("<6I", 725501, 3, 0, 725506, 0, 100_000)


@pytest.mark.parametrize(("client", "data"), [(1784, _LAYOUT_2), (1341, _LAYOUT_1)], ids=["layout 2", "layout 1"])
def test_each_layout_reads_the_same_points(client: int, data: bytes) -> None:
    for number in (client, None):
        set_handler_client(number)
        records = parse_itemscore_records(data)
        assert [r["item_key"] for r in records] == [725501, 725506]
        assert [(r["add_rank_point"], r["add_rank_point_rate"]) for r in records] == [(3, 0), (0, 100_000)]


def test_the_page_shows_the_rate_as_a_percentage() -> None:
    handler = ItemScoreHandler()
    html = handler.render_records_page(handler.get_records(_LAYOUT_2, _ENTRY, {}), 0, 10)
    assert "10%" in html


@pytest.mark.parametrize("data", [_LAYOUT_2[:-1], _LAYOUT_1 + b"\x00"], ids=["truncated", "longer"])
def test_a_wrong_size_gives_the_error_record(data: bytes) -> None:
    with pytest.raises(ValueError):
        parse_itemscore_records(data)
    (record,) = ItemScoreHandler().get_records(data, _ENTRY, {})
    assert FILE_NAME in record["_error"]


def test_the_index_is_keyed_by_the_item() -> None:
    data = struct.pack("<I", 1) + struct.pack("<III", 725501, 8, 12)
    (record,) = item_score_offset_handler().get_records(data, _ENTRY, {})
    assert record == {"item_key": 725501, "data_offset": 8, "data_size": 12}
