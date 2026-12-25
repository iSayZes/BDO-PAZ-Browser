"""Checks on small built files: clients up to 2919 ship the table, the live client has none."""

from __future__ import annotations

import struct

import pytest

from bdo_models import PazEntry

from .handler import InstanceFieldRankHandler
from .layouts import LAYOUTS, RankLayout
from .parser import FILE_NAME, parse_instancefieldrank_file


_ENTRY = PazEntry("", f"gamecommondata/binary/{FILE_NAME}", 0, 0, 0, 0, 0)
_KEY = struct.pack("<HH", 1, 4)
_TIER = 9
_KILL_POINT = 31
_FRAME = 77


def _pabr(body: bytes, strings: list[str]) -> bytes:
    raws = [text.encode("utf-16-le") for text in strings]
    table = struct.pack("<I", len(raws)) + b"".join(struct.pack("<BI", 1, len(raw)) + raw for raw in raws)
    return b"PABR" + body + table + struct.pack("<II", 4 + len(body), 0)


def _tail(fields: tuple[tuple[str, str], ...], values: dict[str, int]) -> bytes:
    """The fields a layout has, `values` or 0 each."""
    return b"".join(struct.pack(f"<{fmt}", values.get(name, 0)) for name, fmt in fields)


def _file(layout: RankLayout) -> bytes:
    """One mode option, a group of one tier point with one reward item, one tier check and one tier."""
    if not layout.has_values:
        return _pabr(b"", [])
    params = layout.tier_params + layout.session_params
    mode_option = _KEY + struct.pack(f"<{params}I", *range(params))
    mode_option += _tail(layout.mode_tail, {"tournament_kill_point": _KILL_POINT})
    tier_point = _KEY + struct.pack("<IiiqBI", 1, 50, -5, 60, 1, 1) + struct.pack("<Iq", 40, 3)
    tier_point += _tail(layout.point_tail, {})
    tier_check = _KEY + struct.pack("<BIi", _TIER, 0, 11) + _tail(layout.check_tail, {"rival_win_point": 12})
    tier = struct.pack("<BIq", _TIER, 0, 900) + _tail(layout.tier_tail, {"profile_frame_index": _FRAME})
    tier += struct.pack(f"<{len(layout.tier_strings)}I", *range(len(layout.tier_strings)))
    one = struct.pack("<I", 1)
    body = one + mode_option + one + one + tier_point + one + one + tier_check + one + tier
    return _pabr(body, list(layout.tier_strings))


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout-{layout.number}")
def test_every_layout_reads_its_own_rows(layout: RankLayout) -> None:
    rank = parse_instancefieldrank_file(_file(layout))
    if not layout.has_values:
        assert rank == ([], [], [], [])
        return

    (mode_option,), (point,), (check,), (tier,) = rank
    assert (mode_option["instance_mode"], mode_option["instance_type"]) == (1, 4)
    params = layout.tier_params + layout.session_params
    assert mode_option["tier_params"] + mode_option["session_params"] == list(range(params))
    assert mode_option["tournament_kill_point"] == (_KILL_POINT if len(layout.mode_tail) > 1 else None)
    assert (point["session_point"], point["reward_silver"]) == (-5, 60)
    assert point["reward_items"] == [{"item_key": 40, "item_count": 3}]
    assert (point["champion_point"] is None) == (len(layout.point_tail) < 3)
    assert (check["tier"], check["add_tier_point"]) == (_TIER, 11)
    assert check["rival_win_point"] == (12 if layout.check_tail else None)
    assert tier["profile_frame_index"] == (_FRAME if layout.tier_tail else None)
    assert (tier["rank_point"], tier["tier_icon_path"]) == (900, "tier_icon_path")
    assert tier["tier_name_kr"] == ("tier_name" if "tier_name" in layout.tier_strings else None)


def test_the_four_lists_share_one_table() -> None:
    handler = InstanceFieldRankHandler()
    handler.lang = "en"
    records = handler.get_records(_file(LAYOUTS[0]), _ENTRY, {})
    assert [record["kind"] for record in records] == ["modeOption", "tierPoint", "tierCheck", "tier"]
    # A tier check takes the name of its tier.
    assert records[2]["tier_name_kr"] == "tier_name"
    assert all(set(handler.sortable_fields()) <= record.keys() for record in records)
    html = handler.render_records_page(records, 0, len(records))
    assert "Placement Points" in html
    assert "x3" in html


def test_a_truncated_file_gives_the_error_record() -> None:
    data = _file(LAYOUTS[0])
    (record,) = InstanceFieldRankHandler().get_records(data[:40] + data[41:], _ENTRY, {})
    assert FILE_NAME in record["_error"]
    with pytest.raises(ValueError):
        parse_instancefieldrank_file(b"XXXX" + data[4:])
