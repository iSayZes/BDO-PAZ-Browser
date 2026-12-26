"""`petaction.dbss` and `petactionoffset.dbss`: the actions of the pets.

    Record: u32 action_id | str8 action | u32 action_hash | str16 name_kr
            | str16 icon_path | str16 desc_kr | u32 unknown_desc_kr_00

The records fill the file from its first byte (Layout 3), so the offset file
lists them. Clients 1286 to 1341 put a u32 count in front (Layout 2), and
clients 1261 and 1267 also end the record after `desc_kr` (Layout 1). Full
layouts in docs/file-formats/dbss/petaction_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from pathlib import PureWindowsPath

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import PabrOffsetRow, check_payloads_fill_file, parse_bare_u32_offset_rows
from _common.record_reader import RecordReader


_FILE_NAME = "petaction.dbss"
_U32 = struct.Struct("<I")


@dataclass(frozen=True)
class ActionLayout:
    """One documented file. `number` is its Layout N in the doc."""

    number: int
    has_count: bool
    # The record ends with unknown_desc_kr_00.
    has_tail: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    ActionLayout(3, False, True, (ClientRange(1346),)),
    ActionLayout(2, True, True, (ClientRange(1286, 1341),)),
    ActionLayout(1, True, False, (ClientRange(1261, 1267),)),
)


def parse_petactionoffset_records(data: bytes) -> list[dict]:
    return [
        {"action_id": row.entry_id, "record_offset": row.offset, "record_size": row.size}
        for row in parse_bare_u32_offset_rows(data)
    ]


def _derive_action_name(icon_path: str) -> str:
    stem = PureWindowsPath(icon_path.replace("/", "\\")).stem
    parts = stem.split("_")
    if len(parts) >= 3 and parts[0].lower() == "action":
        return parts[-1]
    return stem


def _parse_record(data: bytes, offset_row: PabrOffsetRow, layout: ActionLayout) -> dict:
    label = f"pet action {offset_row.entry_id}"
    reader = RecordReader(data, offset_row.offset, offset_row.offset + offset_row.size, label)
    (action_id,) = reader.unpack(_U32)
    action = reader.text(wide=False)
    (action_hash,) = reader.unpack(_U32)
    name_kr = reader.text(wide=True)
    icon_path = reader.text(wide=True)
    desc_kr = reader.text(wide=True)
    unknown_desc_kr_00 = reader.unpack(_U32)[0] if layout.has_tail else None
    if not reader.at_end():
        raise ValueError(f"{label} has {reader.remaining()} bytes after its last field")

    return {
        "action_id": action_id,
        "action_name": _derive_action_name(icon_path),
        "action": action,
        "action_hash": action_hash,
        "name_kr": name_kr,
        "icon_path": icon_path,
        "desc_kr": desc_kr,
        "unknown_desc_kr_00": unknown_desc_kr_00,
        "record_offset": offset_row.offset,
        "record_size": offset_row.size,
        "action_id_match": action_id == offset_row.entry_id,
    }


def _parse_layout(data: bytes, rows: list[PabrOffsetRow], layout: ActionLayout) -> list[dict]:
    header_size = _U32.size if layout.has_count else 0
    check_payloads_fill_file(rows, data, _FILE_NAME, header_size=header_size, prefix_size=0)
    return [_parse_record(data, row, layout) for row in rows]


def parse_petaction_records(data: bytes, offset_data: bytes) -> list[dict]:
    """Every action by ID, read with the first layout, in client order, that fits.

    Raises ValueError, naming where each layout broke, when none does.
    """
    rows = parse_bare_u32_offset_rows(offset_data)
    records = parse_with_layouts(LAYOUTS, _FILE_NAME, lambda layout: _parse_layout(data, rows, layout))
    return sorted(records, key=lambda record: record["action_id"])
