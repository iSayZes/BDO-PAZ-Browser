"""`mansionpartinfo.bss`: the part blueprints of the manors in installation mode.

    PABR | u32 count | count x 12-byte row | string table | u32 string_table_start | u32 0

Each row names the house character of a manor, a part index and a
string-table index for the part icon. Rows are 12 bytes in Layout 2 (clients
1642 to 1731 and 2156 on) and 16 bytes in Layout 1 (clients 1737 to 2151),
which opens each row with a u32 `unknown_00`. A file is read with the first
layout, in client order, whose rows end where the string table starts. Full
layout in docs/file-formats/bss/mansionpartinfo_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, client_order
from _common.pabr_strings import fixed_row_offsets, read_string_table, string_at
from _common.ui_texture import ui_texture_path


FILE_NAME = "mansionpartinfo.bss"

# u16 character_id | u8 unknown_02 | u8 part_index | u32 icon_ref | u32 unknown_str_ref
_PART = struct.Struct("<HBBII")
_UNKNOWN_00 = struct.Struct("<I")


@dataclass(frozen=True)
class RowLayout:
    """One documented Manor Part Row shape. `number` is its Layout N in the doc."""

    number: int
    # Layout 1 only: the u32 unknown_00 before character_id.
    has_unknown_00: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()

    @property
    def row_size(self) -> int:
        return _PART.size + (_UNKNOWN_00.size if self.has_unknown_00 else 0)


# Newest first. Clients 1737 to 2151 open each row with unknown_00. The clients
# 1642 to 1731 files hold no row, so both layouts fit them.
LAYOUTS = (
    RowLayout(2, has_unknown_00=False, clients=(ClientRange(1642, 1731), ClientRange(2156))),
    RowLayout(1, has_unknown_00=True, clients=(ClientRange(1737, 2151),)),
)
assert [layout.row_size for layout in LAYOUTS] == [12, 16]


def _layout_offsets(data: bytes) -> tuple[RowLayout, range]:
    """The first layout, in client order, whose rows end where the string table starts."""
    breaks: list[str] = []
    for layout in client_order(LAYOUTS, lambda layout: layout.clients):
        try:
            return layout, fixed_row_offsets(data, layout.row_size, FILE_NAME)
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
    raise ValueError(f"{FILE_NAME} fits no known layout ({'; '.join(breaks)})")


def parse_mansionpartinfo_records(data: bytes) -> list[dict]:
    """Every manor part row in file order, with its strings resolved.

    Raises ValueError on a bad magic, or when no layout's rows end where the
    string table starts: then the row size has changed and every field is suspect.
    """
    layout, offsets = _layout_offsets(data)
    part_shift = _UNKNOWN_00.size if layout.has_unknown_00 else 0
    strings = read_string_table(data)
    records: list[dict] = []
    for offset in offsets:
        character_id, unknown_02, part_index, icon_ref, unknown_str_ref = _PART.unpack_from(data, offset + part_shift)
        icon = string_at(strings, icon_ref)
        records.append({
            "character_id": character_id,
            "part_index": part_index,
            "icon_path": ui_texture_path(icon),
            "unknown_02": unknown_02,
            "unknown_str": string_at(strings, unknown_str_ref),
            # None on Layout 2, which does not store it.
            "unknown_00": _UNKNOWN_00.unpack_from(data, offset)[0] if layout.has_unknown_00 else None,
        })
    return records


def manor_part_key(character_id: int, part_index: int) -> int:
    """`IndexKind.MANOR_PART_ICON` key: the part above the u16 manor character."""
    return part_index << 16 | character_id


def build_manor_part_icon_index(data: bytes) -> dict[int, str]:
    """Part icon path by `manor_part_key()`, for `IndexKind.MANOR_PART_ICON`."""
    return {
        manor_part_key(record["character_id"], record["part_index"]): record["icon_path"]
        for record in parse_mansionpartinfo_records(data)
        if record["icon_path"]
    }
