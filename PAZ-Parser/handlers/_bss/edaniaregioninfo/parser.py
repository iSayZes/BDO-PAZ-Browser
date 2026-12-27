"""`edaniaregioninfo.bss`: one row per Edania region (castle domain) and a "none" row.

    PABR | u32 count | count x 9-byte row | u32 0 (empty string table)
    | u32 string_table_start | u32 0

A row is the region map colour and a copy, each a u32 `0x00rrggbb`, and the
`__eEdaniaRegion` value at +0x08. Full layout in docs/file-formats/bss/edaniaregioninfo_bss.md.
"""

from __future__ import annotations

from _common.binary import u8, u32
from _bss.pabr_values.names import rgb_text
from _common.pabr_strings import fixed_row_offsets


ROW_SIZE = 9

# Row field offsets.
_MAP_COLOR = 0x00
_MAP_COLOR_DUP = 0x04
_EDANIA_REGION = 0x08

# The __eEdaniaRegion names in value order, without the prefix. The client Lua
# lists them in this order and loops 0..Zephyros for the first Edana group and
# Aphrodon..Count-1 for the second; the value after Voidekaia is _Count, which
# ToClient_GetEdaniaRegion returns for "no Edania region".
EDANIA_REGION_NAMES: tuple[str, ...] = (
    "Aetherion", "Nymphamare", "Orbita", "Tenebraum", "Zephyros",
    "Aphrodon", "Hermesia", "Magaia", "Aresion", "Voidekaia",
)


def _parse_row(data: bytes, pos: int) -> dict:
    return {
        "edania_region": u8(data, pos + _EDANIA_REGION),
        "map_color": rgb_text(u32(data, pos + _MAP_COLOR)),
        "map_color_dup": rgb_text(u32(data, pos + _MAP_COLOR_DUP)),
    }


def parse_edaniaregioninfo_records(data: bytes) -> list[dict]:
    """Every row in file order.

    Raises ValueError on a missing magic or a row count that does not end
    where the trailer says the string table starts.
    """
    return [_parse_row(data, pos) for pos in fixed_row_offsets(data, ROW_SIZE, "edaniaregioninfo.bss")]
