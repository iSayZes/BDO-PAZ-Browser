"""`battletier.dbss`: the rank tiers of Shadow Arena.

    u32 count | count x row

    Layout 3: u32 key | u8 tier | i64 rank_minus_point
              | i64 rank_upgrade_default_point | str16 rank_upgrade_condition
              | six str8 texture and effect names
    Layout 2: u8 tier | i64 rank_minus_point | i64 rank_upgrade_default_point
              | str16 rank_upgrade_condition
    Layout 1: u32 tier | i64 rank_minus_point | str16 rank_upgrade_condition
              | u32 rank_ratio_min | u32 rank_ratio_max

Nothing in the file names its layout, so it is read with the first layout, in
client order, whose rows end at the last byte. Its index is `tieroffset.dbss`
(u32 count, then u32 key, offset and size per row): the offset points at `tier`,
past the key of Layout 3. Layouts in docs/file-formats/dbss/battletier_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.record_reader import RecordReader


FILE_NAME = "battletier.dbss"
OFFSET_FILE = "tieroffset.dbss"
KEY_FIELD = "tier"

_NO_VALUES = struct.Struct("<")


@dataclass(frozen=True)
class TierLayout:
    """One documented row: fixed fields, the UTF-16LE condition, fixed fields, ASCII texts.

    `number` is its Layout N in the doc.
    """

    number: int
    head: struct.Struct
    head_fields: tuple[str, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]
    tail: struct.Struct = _NO_VALUES
    tail_fields: tuple[str, ...] = ()
    text_fields: tuple[str, ...] = ()


_POINTS = ("rank_minus_point", "rank_upgrade_default_point")

# Newest first.
LAYOUTS = (
    TierLayout(
        3,
        struct.Struct("<IBqq"),
        ("key", KEY_FIELD, *_POINTS),
        (ClientRange(1346, 2919),),
        text_fields=(
            "tier_icon_path",
            "tier_bg_path",
            "tier_effect_path",
            "tier_effect_bg_path",
            "upgrade_tier_effect_path",
            "upgrade_tier_effect_bg_path",
        ),
    ),
    TierLayout(2, struct.Struct("<Bqq"), (KEY_FIELD, *_POINTS), (ClientRange(1321, 1341),)),
    TierLayout(
        1,
        struct.Struct("<Iq"),
        (KEY_FIELD, "rank_minus_point"),
        (ClientRange(1318, 1319),),
        tail=struct.Struct("<II"),
        tail_fields=("rank_ratio_min", "rank_ratio_max"),
    ),
)


def _read_row(reader: RecordReader, layout: TierLayout) -> dict:
    head = dict(zip(layout.head_fields, reader.unpack(layout.head), strict=True))
    condition = reader.text(wide=True)
    tail = dict(zip(layout.tail_fields, reader.unpack(layout.tail), strict=True))
    texts = {field: reader.text(wide=False) for field in layout.text_fields}
    return {**head, "rank_upgrade_condition": condition, **tail, **texts}


def parse_battletier_records(data: bytes) -> list[dict]:
    """Every tier in file order, read with the first layout (in client order)
    whose rows end at the last byte of the file.

    A field an older layout lacks is missing from its records. Raises
    ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_counted_records(data, lambda reader: _read_row(reader, layout), FILE_NAME),
    )
