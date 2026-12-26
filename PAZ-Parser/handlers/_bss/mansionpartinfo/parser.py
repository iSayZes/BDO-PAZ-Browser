"""`mansionpartinfo.bss`: the part blueprints of the manors in installation mode.

    PABR | u32 count | count x row | string table | u32 string_table_start | u32 0

Each row names the house character of a manor, a part index and a
string-table index for the part icon. Rows are 14 bytes in Layout 3 (client 3561
on), whose house character key is a u32. It is a u16 in the 12-byte rows of
Layout 2 (clients 1642 to 1731 and 2156 to 3537) and the 16-byte rows of Layout
1 (clients 1737 to 2151), which opens each row with a u32 `index`. A file is read with the first
layout, in client order, whose rows end where the string table starts. Full
layout in docs/file-formats/bss/mansionpartinfo_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import fixed_row_offsets, read_string_table, string_at
from _common.ui_texture import ui_texture_path


FILE_NAME = "mansionpartinfo.bss"

# character_id | u8 floor | u8 part_index | u32 icon_ref | u32 link_texture_ref
_PART = struct.Struct("<IBBII")
_PART_U16_KEY = struct.Struct("<HBBII")
_INDEX = struct.Struct("<I")


@dataclass(frozen=True)
class RowLayout:
    """One documented Manor Part Row shape. `number` is its Layout N in the doc."""

    number: int
    # character_id to link_texture_ref
    part: struct.Struct
    # Layout 1 only: the u32 index before character_id.
    has_index: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()

    @property
    def row_size(self) -> int:
        return self.part.size + (_INDEX.size if self.has_index else 0)


# Newest first. Clients 1737 to 2151 open each row with index. The clients
# 1642 to 1731 files hold no row, so every layout fits them.
LAYOUTS = (
    RowLayout(3, _PART, has_index=False, clients=(ClientRange(3561),)),
    RowLayout(2, _PART_U16_KEY, has_index=False, clients=(ClientRange(1642, 1731), ClientRange(2156, 3537))),
    RowLayout(1, _PART_U16_KEY, has_index=True, clients=(ClientRange(1737, 2151),)),
)
assert [layout.row_size for layout in LAYOUTS] == [14, 12, 16]


def _layout_offsets(data: bytes) -> tuple[RowLayout, range]:
    """The first layout, in client order, whose rows end where the string table starts."""
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: (layout, fixed_row_offsets(data, layout.row_size, FILE_NAME)),
    )


def parse_mansionpartinfo_records(data: bytes) -> list[dict]:
    """Every manor part row in file order, with its strings resolved.

    Raises ValueError on a bad magic, or when no layout's rows end where the
    string table starts: then the row size has changed and every field is suspect.
    """
    layout, offsets = _layout_offsets(data)
    part_shift = _INDEX.size if layout.has_index else 0
    strings = read_string_table(data)
    records: list[dict] = []
    for offset in offsets:
        character_id, floor, part_index, icon_ref, link_texture_ref = layout.part.unpack_from(
            data, offset + part_shift
        )
        icon = string_at(strings, icon_ref)
        records.append({
            "character_id": character_id,
            "floor": floor,
            "part_index": part_index,
            "icon_path": ui_texture_path(icon),
            "link_texture_name": string_at(strings, link_texture_ref),
            # None but on Layout 1, the only one that stores it.
            "index": _INDEX.unpack_from(data, offset)[0] if layout.has_index else None,
        })
    return records


def manor_part_key(character_id: int, part_index: int) -> int:
    """`IndexKind.MANOR_PART_ICON` key: the part above the u32 manor character."""
    return part_index << 32 | character_id


def build_manor_part_icon_index(data: bytes) -> dict[int, str]:
    """Part icon path by `manor_part_key()`, for `IndexKind.MANOR_PART_ICON`."""
    return {
        manor_part_key(record["character_id"], record["part_index"]): record["icon_path"]
        for record in parse_mansionpartinfo_records(data)
        if record["icon_path"]
    }
