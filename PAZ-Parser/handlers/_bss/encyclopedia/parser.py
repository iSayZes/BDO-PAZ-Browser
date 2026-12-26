"""`encyclopedia.bss`: the entries of the Fishing Encyclopedia.

    PABR | u32 count | count x row | string table
    | u32 string_table_start | u32 0
    row: u16 key | u32 item_id | u32 type | u8 category | u8 rareness
         | base_size | u64 fish_exp_rate | u32 fish_exp_type
         | u32 desc_ref | u32 image_ref | 5 x (u32 count, u32 sides, i32 bonus)
         | u32 text_no

Layout 3 (client 2849 on) stores `base_size` as an f32 followed by the f32
`unknown_10`, a 104-byte row. Layout 2 (clients 1280 to 2844) stores
`base_size` as a u16 and has no `unknown_10`, a 98-byte row. Layout 1
(clients 805 to 1276) also ends before `text_no`, a 94-byte row. A field an
older layout lacks is None. A file is read with the first layout, in client order,
whose rows end where the string table starts.

`desc_ref` and `image_ref` index the string table: the Korean description
and the artwork path under `ui_texture/`. The five dice are the server-only
`VarySize_0` to `_4` rolls, `1D1+0` on every client row. Full layout in
docs/file-formats/bss/encyclopedia_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import fixed_row_offsets, read_string_table, string_at
from _common.ui_texture import ui_texture_path


FILE_NAME = "encyclopedia.bss"

_DICE = struct.Struct("<IIi")
_DICE_COUNT = 5
_TEXT_NO = struct.Struct("<I")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # The fields up to the dice: key to image_ref, with `unknown_10` after
    # base_size only when `has_unknown_10`.
    head: struct.Struct
    has_unknown_10: bool
    has_text_no: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()

    @property
    def row_size(self) -> int:
        return self.head.size + _DICE_COUNT * _DICE.size + (_TEXT_NO.size if self.has_text_no else 0)


# Newest first. Client 2849 widened base_size from u16 to f32 and added unknown_10, client 1280 added text_no.
LAYOUTS = (
    RowLayout(3, struct.Struct("<HIIBBffQIII"), True, True, (ClientRange(2849),)),
    RowLayout(2, struct.Struct("<HIIBBHQIII"), False, True, (ClientRange(1280, 2844),)),
    RowLayout(1, struct.Struct("<HIIBBHQIII"), False, False, (ClientRange(805, 1276),)),
)


def _read_dice(data: bytes, offset: int) -> list[dict]:
    """The five size rolls from `offset`, as the sheet's count, sides and bonus."""
    return [
        dict(zip(("count", "sides", "bonus"), _DICE.unpack_from(data, offset + i * _DICE.size)))
        for i in range(_DICE_COUNT)
    ]


def _read_head(data: bytes, offset: int, layout: RowLayout) -> tuple:
    """The head fields in Layout 3 order, with None for an `unknown_10` the layout lacks."""
    fields = layout.head.unpack_from(data, offset)
    if layout.has_unknown_10:
        return fields
    return (*fields[:6], None, *fields[6:])


def _read_row(data: bytes, offset: int, strings: list[str], layout: RowLayout) -> dict:
    (
        key, item_id, type_, category, rareness, base_size, unknown_10,
        fish_exp_rate, fish_exp_type, desc_ref, image_ref,
    ) = _read_head(data, offset, layout)
    dice_offset = offset + layout.head.size
    text_no = _TEXT_NO.unpack_from(data, dice_offset + _DICE_COUNT * _DICE.size)[0] if layout.has_text_no else None
    return {
        "key": key,
        "item_id": item_id,
        "type": type_,
        "category": category,
        "rareness": rareness,
        "base_size": base_size,
        "fish_exp_rate": fish_exp_rate,
        "fish_exp_type": fish_exp_type,
        "description_kr": string_at(strings, desc_ref).strip(),
        "image_path": ui_texture_path(string_at(strings, image_ref)),
        "vary_sizes": _read_dice(data, dice_offset),
        "unknown_10": unknown_10,
        "text_no": text_no,
    }


def _parse_layout(data: bytes, layout: RowLayout) -> list[dict]:
    offsets = fixed_row_offsets(data, layout.row_size, FILE_NAME)
    strings = read_string_table(data)
    return [_read_row(data, offset, strings, layout) for offset in offsets]


def parse_encyclopedia_records(data: bytes) -> list[dict]:
    """Every entry in file order, with its strings resolved.

    Raises ValueError, naming where each layout broke, on a bad magic or
    when no layout's rows end where the string table starts.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_layout(data, layout))
