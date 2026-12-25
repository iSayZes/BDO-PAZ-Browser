"""`sessionleveloption.bss`, read from files built here: the live client does not ship it."""

from __future__ import annotations

import struct

import pytest

from bdo_models import PazEntry
from bdo_preview import set_handler_client

from .handler import SessionLevelOptionBssHandler
from .parser import FILE_NAME, parse_sessionleveloption_records


_U32 = struct.Struct("<I")
_PLAYERS = [struct.pack("<BIII", level, 100_000, 4, 300) for level in (1, 2)]
_RATES = [struct.pack("<III", level, 100_000, 300_000) for level in (1, 2)]
_RATE_LISTS = [struct.pack("<IIIII", level, 100_000, 2, 0, 1_000_000) for level in (1, 2)]
_PLAIN = [struct.pack("<II", level, 100_000) for level in (1, 2)]
_SOLO = {"add_rank_point_rate": 100_000, "enter_ratio": 4, "min_user_count": 300}
_DUO = {f"{field}_duo": value for field, value in _SOLO.items()}


def _list(rows: list[bytes]) -> bytes:
    return _U32.pack(len(rows)) + b"".join(rows)


def _file(*lists: list[bytes]) -> bytes:
    head = b"PABR" + b"".join(_list(rows) for rows in lists)
    return head + _U32.pack(0) + _U32.pack(len(head)) + _U32.pack(0)


@pytest.mark.parametrize(
    ("client", "data", "fields"),
    [
        pytest.param(1784, _file(_PLAYERS, _PLAYERS), {**_SOLO, **_DUO}, id="layout 5"),
        pytest.param(1346, _file(_PLAYERS), _SOLO, id="layout 4"),
        pytest.param(1329, _file(_RATES), {"add_rank_point_rate": 100_000, "enter_rate": 300_000}, id="layout 3"),
        pytest.param(1316, _file(_RATE_LISTS), {"add_rank_point_rate": 100_000, "unknown_rates": [0, 1_000_000]}, id="layout 2"),
        pytest.param(1304, _file(_PLAIN), {"add_rank_point_rate": 100_000}, id="layout 1"),
    ],
)
def test_each_layout_reads_its_levels(client: int, data: bytes, fields: dict) -> None:
    set_handler_client(client)

    assert parse_sessionleveloption_records(data) == [{"session_level": level, **fields} for level in (1, 2)]


def test_a_layout_shows_its_missing_fields_empty() -> None:
    handler = SessionLevelOptionBssHandler()
    html = handler.render_records_page(parse_sessionleveloption_records(_file(_PLAIN)), 0, 1)
    assert "10%" in html and "<td class=\"num\">-</td>" in html


def test_a_truncated_file_gives_the_error_record() -> None:
    data = _file(_PLAYERS, _PLAYERS)
    entry = PazEntry("", f"gamecommondata/binary/{FILE_NAME}", 0, 0, 0, 0, 0)
    (record,) = SessionLevelOptionBssHandler().get_records(data[:12] + data[13:], entry, {})
    assert FILE_NAME in record["_error"]


def test_lists_with_other_levels_raise() -> None:
    with pytest.raises(ValueError, match="other session levels"):
        parse_sessionleveloption_records(_file(_PLAYERS, _PLAYERS[::-1]))
