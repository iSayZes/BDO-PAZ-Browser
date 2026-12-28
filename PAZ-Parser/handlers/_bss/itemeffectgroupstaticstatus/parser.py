"""`itemeffectgroupstaticstatus.bss`: the glow effects of each item group type.

    u32 group_count | group_count x Group
    Group: u32 item_group_type | u32 effect_count | effect_count x Effect
    Effect: u32 effect_index | u8 unknown_04 | str8 color | bytes[3] color_rgb
    | u32 name | u32 dye_item_id

No PABR magic and no string table. `item_group_type` is an
`itemgroupingstaticstatus.bss` group type, `color` hex text (`1D3F48`),
`color_rgb` the same colour as three bytes (`00 00 00` where the text is set)
and `name` the `RESOURCE` sheet string hash of the effect name.

That is Layout 4 (client 3302 on). Layout 3 (clients 3186 to 3293) has no
`dye_item_id`, Layout 2 (clients 3169 to 3177) no `color` either. Layout 1
(clients 2503 to 3158) also has a u64 `unknown_old_04` in place of
`unknown_04`. A field its layout does not have is None. Layouts in
docs/file-formats/bss/itemeffectgroupstaticstatus_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from functools import partial

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.record_reader import RecordReader


FILE_NAME = "itemeffectgroupstaticstatus.bss"
KEY_FIELD = "item_group_type"

_U32 = struct.Struct("<I")
_EFFECT_INDEX = _U32
_UNKNOWN_04 = struct.Struct("<B")
_UNKNOWN_OLD_04 = struct.Struct("<Q")
_COLOR_RGB_AND_NAME = struct.Struct("<3sI")


@dataclass(frozen=True)
class EffectLayout:
    """One documented Effect. `number` is its Layout N in the doc."""

    number: int
    has_color_text: bool
    has_dye_item: bool
    # The u8 unknown_04, or the u64 unknown_old_04 in its place.
    has_unknown_04: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    EffectLayout(4, True, True, True, (ClientRange(3302),)),
    EffectLayout(3, True, False, True, (ClientRange(3186, 3293),)),
    EffectLayout(2, False, False, True, (ClientRange(3169, 3177),)),
    EffectLayout(1, False, False, False, (ClientRange(2503, 3158),)),
)


def _read_effect(reader: RecordReader, layout: EffectLayout) -> dict:
    (effect_index,) = reader.unpack(_EFFECT_INDEX)
    (flag,) = reader.unpack(_UNKNOWN_04 if layout.has_unknown_04 else _UNKNOWN_OLD_04)
    color = reader.text(wide=False) if layout.has_color_text else None
    color_rgb, name = reader.unpack(_COLOR_RGB_AND_NAME)
    return {
        "effect_index": effect_index,
        "unknown_04": flag if layout.has_unknown_04 else None,
        "unknown_old_04": None if layout.has_unknown_04 else flag,
        "color": color,
        # RRGGBB, the form of `color`.
        "color_rgb": color_rgb.hex().upper(),
        "name": name,
        "dye_item_id": reader.unpack(_U32)[0] if layout.has_dye_item else None,
    }


def _read_group(reader: RecordReader, layout: EffectLayout) -> dict:
    (item_group_type,) = reader.unpack(_U32)
    (effect_count,) = reader.unpack(_U32)
    return {KEY_FIELD: item_group_type, "effects": [_read_effect(reader, layout) for _ in range(effect_count)]}


def parse_itemeffectgroup_effects(data: bytes) -> list[dict]:
    """Every effect of every group in file order, each with its group's `item_group_type`,
    read with the first layout, in client order, that fits.

    Raises ValueError when under every layout an effect runs past the file or
    the groups end before it.
    """
    groups = parse_with_layouts(
        LAYOUTS, FILE_NAME, lambda layout: read_counted_records(data, partial(_read_group, layout=layout), FILE_NAME)
    )
    return [{KEY_FIELD: group[KEY_FIELD], **effect} for group in groups for effect in group["effects"]]
