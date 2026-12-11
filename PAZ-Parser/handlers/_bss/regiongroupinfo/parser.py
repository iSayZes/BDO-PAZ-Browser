"""`regiongroupinfo.bss`: the region groups that `regioninfo.bss` regions join.

    PABR | u32 count | count x row | u32 0 (empty string table)
    | u32 string_table_start | u32 0

Rows are byte-packed, so fields sit at odd offsets. Each row stores the
members of the 2016 gc::RegionGroupInfo in order: the user limit, the
worldmap node (LOC type 29) of the group's main region, three enable flags,
the display position and the productivity values. Layout 2 (client 2122 on)
rows are 51 bytes and end with `unknown_31` and `unknown_32`; Layout 1
(clients 805 to 2107) rows are 49 bytes and end after the productivity
values. A file is read with the first layout, in client order, whose rows end
where the string table starts.
Full layout in docs/file-formats/bss/regiongroupinfo_bss.md.
"""

from __future__ import annotations

from dataclasses import dataclass

from _common.binary import f32, u8, u16, u32
from _common.client_versions import ClientRange, client_order
from _common.pabr_strings import fixed_row_offsets


FILE_NAME = "regiongroupinfo.bss"

# Row field offsets.
_REGION_GROUP_KEY = 0x00
_CONCURRENT_PLAYABLE_USER_COUNT = 0x03
_NODE_KEY = 0x05
_ENABLE_CORP_PRODUCTIVITY = 0x09
_ENABLE_FISHING_PRODUCTIVITY = 0x0A
_ENABLE_LOYALTY = 0x0B
_POSITION = 0x0C
_CORP_PRODUCTIVITY = 0x19
_FISHING_PRODUCTIVITY = 0x1D
_LOYALTY = 0x21
_UNKNOWN_31 = 0x31

_AXES = ("pos_x", "pos_y", "pos_z")
_AXIS_SIZE = 4


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape; `number` is its Layout N in the doc."""

    number: int
    row_size: int
    # Layout 2 rows end with unknown_31 and unknown_32; Layout 1 rows end after varied_productivity.
    has_unknown_31: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs); they only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 2122 added the two trailing bytes.
LAYOUTS = (
    RowLayout(2, 51, True, (ClientRange(2122),)),
    RowLayout(1, 49, False, (ClientRange(805, 2107),)),
)


def _position(data: bytes, pos: int) -> dict[str, float | None]:
    """The world position, or None on every axis for the all-zero "none" value."""
    axes = [f32(data, pos + _POSITION + i * _AXIS_SIZE) for i in range(len(_AXES))]
    if not any(axes):
        return dict.fromkeys(_AXES)
    return dict(zip(_AXES, axes))


def _parse_row(data: bytes, pos: int, layout: RowLayout) -> dict:
    node_key = u32(data, pos + _NODE_KEY)
    record = {
        "region_group_key": u16(data, pos + _REGION_GROUP_KEY),
        "node_key": node_key or None,
        **_position(data, pos),
        "concurrent_playable_user_count": u16(data, pos + _CONCURRENT_PLAYABLE_USER_COUNT),
        "enable_corp_productivity": bool(u8(data, pos + _ENABLE_CORP_PRODUCTIVITY)),
        "enable_fishing_productivity": bool(u8(data, pos + _ENABLE_FISHING_PRODUCTIVITY)),
        "enable_loyalty": bool(u8(data, pos + _ENABLE_LOYALTY)),
        "corp_productivity": u32(data, pos + _CORP_PRODUCTIVITY),
        "fishing_productivity": u32(data, pos + _FISHING_PRODUCTIVITY),
        "loyalty": u32(data, pos + _LOYALTY),
    }
    if layout.has_unknown_31:
        record["unknown_31"] = u8(data, pos + _UNKNOWN_31)
    return record


def _layout_offsets(data: bytes) -> tuple[RowLayout, range]:
    """The first layout, in client order, whose rows end where the string table starts."""
    breaks: list[str] = []
    for layout in client_order(LAYOUTS, lambda layout: layout.clients):
        try:
            return layout, fixed_row_offsets(data, layout.row_size, FILE_NAME)
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
    raise ValueError(f"{FILE_NAME} fits no known layout ({'; '.join(breaks)})")


def parse_regiongroupinfo_records(data: bytes) -> list[dict]:
    """Every row in file order; Layout 1 rows have no `unknown_31`.

    Raises ValueError on a missing magic, or when in no layout the rows end
    where the trailer says the string table starts.
    """
    layout, offsets = _layout_offsets(data)
    return [_parse_row(data, pos, layout) for pos in offsets]
