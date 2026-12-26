"""The `*offset.dbss` indexes of the tables in `tables.py`: a u32 count, then key, offset and size per row."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from pathlib import Path
from types import MappingProxyType

from _common.offset_table import OffsetTableHandler, keyed_offset_handler
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows, parse_bare_u32_offset_rows


_LANG_DIR = Path(__file__).parent / "lang"

# File name -> its reader, the record field of the key and the key's label.
_OffsetSpec = tuple[Callable[[bytes], list[PabrOffsetRow]], str, str]
_OFFSET_FILES: Mapping[str, _OffsetSpec] = MappingProxyType(
    {
        "battleroyaleitemoffset.dbss": (parse_bare_u32_offset_rows, "item_key", "itemId"),
        "rankingscoreoffset.dbss": (parse_bare_u32_offset_rows, "rank", "rank"),
        "shadowarenaproficiencyoffset.dbss": (parse_bare_u32_offset_rows, "level", "level"),
        "nationsiegestatusoffset.dbss": (parse_bare_offset_rows, "territory_key", "territoryKey"),
    }
)


def value_offset_handlers() -> dict[str, OffsetTableHandler]:
    """The handler of each offset file, by file name."""
    return {
        file_name: keyed_offset_handler(_LANG_DIR, parse_rows, key_field, label)
        for file_name, (parse_rows, key_field, label) in _OFFSET_FILES.items()
    }
