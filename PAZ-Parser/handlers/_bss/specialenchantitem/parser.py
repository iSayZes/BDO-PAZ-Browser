"""`specialenchantitem.bss`: the items whose name or icon changes per level.

    PABR | u32 count | count x row | string table | u32 string_table_start | u32 0

Each row holds a packed item key, the level the client shows, and string-table
indices for the icon path and the Korean name of that level. It copies the
per-level icons of `itemenchant.dbss` for these items. Layout 2 rows (client
1731 on) are 19 bytes and end in `hide_enchant_level` and `is_godr_ayed`.
Clients 1731 to 1908 have rows of the same size that end in
`family_name_exception` alone. The file does not show which of the two it holds,
so the client picks the order, and without a known client it is the newer one.
Layout 1 rows (clients 1348 to 1725 and 1921) are 18 bytes, without
`is_godr_ayed`. Up to client 1725 the row has no flag, and the byte read as it is
0. Layouts in
docs/file-formats/bss/specialenchantitem_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.item_key import split_item_key
from _common.pabr_strings import fixed_row_offsets, read_string_table, string_at
from _common.ui_texture import UI_TEXTURE_ICON_ROOT, ui_texture_path


FILE_NAME = "specialenchantitem.bss"

# u32 item_key | u8 display_level | u32 icon_ref | u32 name_ref, 4 or 5 bytes that
# are always 0 (skipped), then the flags of the layout.
_FIELDS_LAYOUT_1 = struct.Struct("<IBII4xB")
_FIELDS_LAYOUT_2 = struct.Struct("<IBII4xBB")
_FIELDS_LAYOUT_2_FLAG_LAST = struct.Struct("<IBII5xB")
# Every flag of any layout, so each record has the same keys.
_FLAG_FIELDS = ("family_name_exception", "hide_enchant_level", "is_godr_ayed")


@dataclass(frozen=True)
class RowLayout:
    """One documented Item Level Row shape. `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    flags: tuple[str, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    # Layout 2 twice: rows of one size, with the flags in the newer and the older order.
    RowLayout(2, _FIELDS_LAYOUT_2, ("hide_enchant_level", "is_godr_ayed"), (ClientRange(1927),)),
    RowLayout(2, _FIELDS_LAYOUT_2_FLAG_LAST, ("family_name_exception",), (ClientRange(1731, 1908),)),
    RowLayout(1, _FIELDS_LAYOUT_1, ("hide_enchant_level",), (ClientRange(1348, 1725), ClientRange(1921, 1921))),
)
assert [layout.row.size for layout in LAYOUTS] == [19, 19, 18]


def parse_specialenchantitem_records(data: bytes) -> list[dict]:
    """Every item level row in file order, with its strings resolved.

    Raises ValueError on a bad magic, or when the rows do not end where the
    string table starts in any layout: then the row size has changed and every
    field is suspect.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))


def _read_rows(data: bytes, layout: RowLayout) -> list[dict]:
    """Every row under one layout. Raises ValueError when the rows do not fill the file."""
    offsets = fixed_row_offsets(data, layout.row.size, FILE_NAME)
    strings = read_string_table(data)
    records: list[dict] = []
    for offset in offsets:
        item_key, display_level, icon_ref, name_ref, *flags = layout.row.unpack_from(data, offset)
        item_id, enchant_level = split_item_key(item_key)
        records.append({
            "item_key": item_key,
            "item_id": item_id,
            "enchant_level": enchant_level,
            "display_level": display_level,
            # Stored relative to ui_texture/icon/, as in itemenchant.dbss.
            "icon_path": ui_texture_path(string_at(strings, icon_ref), UI_TEXTURE_ICON_ROOT),
            "name_kr": string_at(strings, name_ref),
            **dict.fromkeys(_FLAG_FIELDS),
            **dict(zip(layout.flags, flags, strict=True)),
        })
    return records


def build_item_key_icon_index(data: bytes) -> dict[int, str]:
    """Icon path by packed item key, for `IndexKind.ITEM_KEY_ICON`."""
    return {
        record["item_key"]: record["icon_path"]
        for record in parse_specialenchantitem_records(data)
        if record["icon_path"]
    }
