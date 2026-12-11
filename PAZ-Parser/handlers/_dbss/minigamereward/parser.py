"""`minigamereward.dbss`: energy and drop group of the cow, herbal machine and extractor minigames.

A u32 row count, then 13-byte rows back to back to the end of the file: the
u16 minigame key, the same key again, the i16 energy on a success and on a
failure, the u32 `itemmaingroup.bss` drop group and the u8 vehicle type the
player must be on. That is Layout 2 (client 2726 on). Layout 1 (clients
1346 to 2717) stores the drop group as a u16, so a row is 11 bytes. Nothing
in the file names its layout, so it is read with the first layout, in
client order, whose rows fill the file. `minigamerewardoffset.dbss` points
2 bytes into a row, at the second key, so the walk from the start needs no
index. Layouts in docs/file-formats/dbss/minigamereward_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, client_order
from _common.counted_rows import parse_counted_rows


FILE_NAME = "minigamereward.dbss"
OFFSET_FILE = "minigamerewardoffset.dbss"

_FIELDS = ("minigame_key", "minigame_key_dup", "success_wp", "fail_wp", "drop_group", "check_vehicle_type")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # The `_FIELDS` in order.
    row: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 2726 widened drop_group from u16 to u32.
LAYOUTS = (
    RowLayout(2, struct.Struct("<HHhhIB"), (ClientRange(2726),)),
    RowLayout(1, struct.Struct("<HHhhHB"), (ClientRange(1346, 2717),)),
)
ROW_SIZE = LAYOUTS[0].row.size


def parse_minigamereward_records(data: bytes) -> list[dict]:
    """Every row, in file order, read with the first layout (in client order)
    whose rows fill the file.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    breaks: list[str] = []
    for layout in client_order(LAYOUTS, lambda layout: layout.clients):
        try:
            return parse_counted_rows(data, layout.row, _FIELDS, FILE_NAME)
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
    raise ValueError(f"{FILE_NAME} fits no known layout ({'; '.join(breaks)})")
