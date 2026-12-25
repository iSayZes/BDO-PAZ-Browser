"""`weatheractor.dbss`: the characters tied to the weather system.

A u32 row count, then 79-byte rows with no `PABR` magic and no string
table: a u32 key, the character key, the weather type, the radius, rain,
cloud and damage values, a skill key with its apply rate, and a few fields
whose meaning is open. `weatheractoroffset.dbss`
points past the key of each row. That is Layout 3 (client 3561 on). Layout 2
(clients 1790 to 3537) has u16 keys, a 75-byte row. Layout 1 (clients 1529 to
1784) has them too and holds 4 bytes (`unknown_old_2a`) where
Layout 2 holds `unknown_2a`, `unknown_2e` and `unknown_32`, a 59-byte row.
Nothing in the file names its layout, so it is read with the first layout,
in client order, whose rows end at the last byte. A field the layout lacks
is None. Layouts in docs/file-formats/dbss/weatheractor_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts


# gc::EWeatherType member names of the 2016 client (eWeatherType_ prefix
# dropped); the file also stores 3 and 4, which came later.
WEATHER_TYPE_NAMES: tuple[str, ...] = ("Cyclone", "DesertWind", "Weather")

FILE_NAME = "weatheractor.dbss"
OFFSET_FILE = "weatheractoroffset.dbss"

_COUNT_SIZE = 4
_HEAD_FIELDS = (
    "key",
    "unknown_02",
    "character_key",
    "weather_type",
    "radius",
    "rain_amount",
    "cloud_rate",
    "damage_max",
    "damage_radius",
    "damage_radius_rate",
    "push_pull_speed",
    "skill_key",
    "skill_apply_rate",
)
_TAIL_FIELDS = ("unknown_3e", "unknown_40", "unknown_44", "unknown_46", "unknown_4a")
_HEAD = "<IBIB7fII"
_HEAD_U16_KEYS = "<HBHB7fII"
_TAIL = "HfH4sB"


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    fields: tuple[str, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


_FIELDS_FROM_1790 = (*_HEAD_FIELDS, "unknown_2a", "unknown_2e", "unknown_32", *_TAIL_FIELDS)

# Newest first. Client 3561 widened both keys to u32. Client 1790 replaced the 4
# bytes after skill_apply_rate with 20.
LAYOUTS = (
    RowLayout(3, struct.Struct(_HEAD + "If12s" + _TAIL), _FIELDS_FROM_1790, (ClientRange(3561),)),
    RowLayout(2, struct.Struct(_HEAD_U16_KEYS + "If12s" + _TAIL), _FIELDS_FROM_1790, (ClientRange(1790, 3537),)),
    RowLayout(
        1,
        struct.Struct(_HEAD_U16_KEYS + "4s" + _TAIL),
        (*_HEAD_FIELDS, "unknown_old_2a", *_TAIL_FIELDS),
        (ClientRange(1529, 1784),),
    ),
)
assert [layout.row.size for layout in LAYOUTS] == [79, 75, 59]
# Every field of any layout, so each record has the same keys.
_FIELDS = (*_HEAD_FIELDS, "unknown_old_2a", "unknown_2a", "unknown_2e", "unknown_32", *_TAIL_FIELDS)


def parse_weatheractor_records(data: bytes) -> list[dict]:
    """Every row, in file order, read with the first layout (in client order)
    whose rows end at the last byte. Byte runs become hex text.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    if len(data) < _COUNT_SIZE:
        raise ValueError(f"{FILE_NAME} is too short to hold its row count")
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))


def _read_rows(data: bytes, layout: RowLayout) -> list[dict]:
    """Every row under `layout`. Raises ValueError when the file is not exactly the count and its rows."""
    count = u32(data, 0)
    expected_size = _COUNT_SIZE + count * layout.row.size
    if len(data) != expected_size:
        raise ValueError(
            f"{FILE_NAME} declares {count:,} rows ({expected_size:,} bytes) but holds {len(data):,} bytes"
        )
    empty = dict.fromkeys(_FIELDS)
    return [
        {
            **empty,
            **{field: value.hex() if isinstance(value, bytes) else value for field, value in zip(layout.fields, row)},
        }
        for row in layout.row.iter_unpack(data[_COUNT_SIZE:])
    ]
