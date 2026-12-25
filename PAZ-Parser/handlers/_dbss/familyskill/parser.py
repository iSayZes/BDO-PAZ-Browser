"""`familyskill.dbss`: the family skills, one row per skill level.

    u32 row_count | row_count x Row
    Row: u32 family_skill_key | u32 level | str16 name_kr | str16 description_kr
    | u8 module_no | u32 module_param | u32 need_point | u32 limit_grade
    | str8 icon_path | str8 icon_background_path | u32[4] background_uv
    | u32[4] default_background_uv | u32 unknown_icon_background_path_20

That is Layout 2 (client 1280 on). Layout 1 (clients 1267 to 1276) has no
`unknown_icon_background_path_20`, and its records leave the field out.
`level` counts from 0. `familyskilloffset.dbss` is a `PABR` index (u32 key,
offset and size per row) that points at the row start.
Full layout in docs/file-formats/dbss/familyskill_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.record_reader import RecordReader


FILE_NAME = "familyskill.dbss"
OFFSET_FILE = "familyskilloffset.dbss"
KEY_FIELD = "family_skill_key"

_HEAD = struct.Struct("<II")
_MODULE = struct.Struct("<BIII")
_MODULE_FIELDS = ("module_no", "module_param", "need_point", "limit_grade")
_REGION = struct.Struct("<4I")
_U32 = struct.Struct("<I")


@dataclass(frozen=True)
class FamilySkillLayout:
    """One documented row shape. `number` is its Layout N in the doc."""

    number: int
    has_tail: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first. Client 1280 added the u32 after the icon areas.
LAYOUTS = (
    FamilySkillLayout(2, True, (ClientRange(1280),)),
    FamilySkillLayout(1, False, (ClientRange(1267, 1276),)),
)


def _read_row(reader: RecordReader, layout: FamilySkillLayout) -> dict:
    key, level = reader.unpack(_HEAD)
    name_kr = reader.text(wide=True)
    description_kr = reader.text(wide=True)
    module = dict(zip(_MODULE_FIELDS, reader.unpack(_MODULE), strict=True))
    icon_path = reader.text(wide=False)
    icon_background_path = reader.text(wide=False)
    background_uv = list(reader.unpack(_REGION))
    default_background_uv = list(reader.unpack(_REGION))
    tail = dict(zip(("unknown_icon_background_path_20",), reader.unpack(_U32))) if layout.has_tail else {}
    return {
        KEY_FIELD: key,
        "level": level,
        "name_kr": name_kr,
        "description_kr": description_kr,
        **module,
        "icon_path": icon_path,
        "icon_background_path": icon_background_path,
        "background_uv": background_uv,
        "default_background_uv": default_background_uv,
        **tail,
    }


def parse_familyskill_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout (in client order)
    whose rows end at the last byte of the file.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_counted_records(data, lambda reader: _read_row(reader, layout), FILE_NAME),
    )
