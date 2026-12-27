"""`petoldfusion.dbss`: the old pet exchange, result tiers per fusion key.

    u32 count | Row[count]
    Row (40 bytes): u32 key_prefix | u8 variant | u8 species | u8 padding_06 | u8 tier
                    | 4 x (u8 select_tier | bytes[3] padding | u32 select_rate)

`petoldfusionoffset.dbss` is a bare u32-keyed offset table into it (u32
count, then u32 fusion key, u32 offset, u32 size per row); each offset points
past the row's key prefix. Tiers are stored from 0 (Tier 1), rates on the
1,000,000 = 100% scale. That is Layout 2 (client 1346 on); a Layout 1 row
(clients 1261 to 1341) has no key prefix. Full layouts in
docs/file-formats/dbss/petoldfusion_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import counted_row_values
from _common.pabr_offset import parse_bare_u32_offset_rows


FILE_NAME = "petoldfusion.dbss"
OFFSET_FILE = "petoldfusionoffset.dbss"

KEY_PREFIX_SIZE = 4
# The four results of a row: (select_tier, padding, select_rate), the padding
# named by its offset in the row.
SELECT_FIELDS = (
    ("select_tier_0", "padding_09", "select_rate_0"),
    ("select_tier_1", "padding_11", "select_rate_1"),
    ("select_tier_2", "padding_19", "select_rate_2"),
    ("select_tier_3", "padding_21", "select_rate_3"),
)
# The fusion key as one u32 and as its four bytes, then per select: tier, 3 padding bytes, rate.
_KEY = struct.Struct("<I")
_KEY_BYTES = struct.Struct("<4B")
_ROW_CODES = "4s" + "B3sI" * len(SELECT_FIELDS)


@dataclass(frozen=True)
class OldFusionLayout:
    """One documented row. `number` is its Layout N in the doc."""

    number: int
    has_key_prefix: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]

    @property
    def row(self) -> struct.Struct:
        return struct.Struct("<" + ("4s" if self.has_key_prefix else "") + _ROW_CODES)


# Newest first.
LAYOUTS = (
    OldFusionLayout(2, True, (ClientRange(1346),)),
    OldFusionLayout(1, False, (ClientRange(1261, 1341),)),
)
ROW_SIZE = LAYOUTS[0].row.size


def _select_values(values: tuple) -> dict[str, object]:
    """The select fields of one row, with each padding run as hex text."""
    record: dict[str, object] = {}
    for index, (tier_field, padding_field, rate_field) in enumerate(SELECT_FIELDS):
        tier, padding, rate = values[index * 3 : index * 3 + 3]
        record |= {tier_field: tier, padding_field: padding.hex(" "), rate_field: rate}
    return record


def _read_row(values: tuple, layout: OldFusionLayout) -> dict:
    key_bytes, *selects = values[1:] if layout.has_key_prefix else values
    variant, species, padding_06, tier = _KEY_BYTES.unpack(key_bytes)
    return {
        "fusion_key": _KEY.unpack(key_bytes)[0],
        "key_prefix": _KEY.unpack(values[0])[0] if layout.has_key_prefix else None,
        "variant": variant,
        "species": species,
        "padding_06": padding_06,
        "tier": tier,
        **_select_values(tuple(selects)),
    }


def parse_petoldfusion_records(data: bytes) -> list[dict]:
    """Every row in file order, with its four key bytes as one u32 (`fusion_key`).

    Raises ValueError when the file is shorter or longer than its count says
    under both layouts.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: [_read_row(values, layout) for values in counted_row_values(data, layout.row, FILE_NAME)],
    )


def parse_petoldfusionoffset_records(data: bytes) -> list[dict]:
    """Every index row: the fusion key, where its row starts past the key prefix, and its size.

    Raises ValueError on a count the file cannot hold.
    """
    return [
        {"fusion_key": row.entry_id, "offset": row.offset, "size": row.size}
        for row in parse_bare_u32_offset_rows(data)
    ]
