"""`intimacyrelation.dbss`: the first meeting with each NPC, keyed by NPC character key.

    u32 count | count x (key_prefix | row)
    row: npc_key | str16 covered_dialog_kr | str8 discover_cutscene
         | str16 discover_dialog_kr | str16 discover_function
         | [u32 npc_importance] | str16[5] discover_conditions
         | str16[5] discover_dialogs_kr | u32 unknown_discover_dialogs_kr_00

`key_prefix` repeats `npc_key`. Both are u32 in Layout 4 (client 3561 on) and
u16 in the older layouts. Layout 3 covers clients 2583 to 3537. Layout 2
(clients 1346 to 2575) adds the u32 `npc_importance` after
`discover_function`. Layout 1 (clients 1246 to 1341) has the Layout 2 row
with no key prefix in front of it. Nothing in the file names its layout, so
it is read with the first layout, in client order, whose rows end at the
last byte. `intimacyrelationoffset.dbss` (u32 count, then key, u32
offset and u32 size per row, no PABR magic) points at the row, past the key
prefix. Full layouts in docs/file-formats/dbss/intimacyrelation_dbss.md.
"""

from __future__ import annotations

import re
import struct
from dataclasses import dataclass

from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "intimacyrelation.dbss"
OFFSET_FILE = "intimacyrelationoffset.dbss"
KEY_FIELD = "npc_key"
# discover_conditions and discover_dialogs_kr hold this many strings each.
DIALOG_LINE_COUNT = 5

_U32 = struct.Struct("<I")
# `Pushknowledge(<knowledge key>,0)`, spelled in three cases.
_PUSH_KNOWLEDGE = re.compile(r"pushknowledge\((\d+)\s*,", re.IGNORECASE)


@dataclass(frozen=True)
class RelationLayout:
    """One documented record shape. `number` is its Layout N in the doc."""

    number: int
    has_key_prefix: bool
    has_npc_importance: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    # npc_key and key_prefix.
    key: struct.Struct = struct.Struct("<H")


# Newest first. Client 3561 widened the key, client 2583 dropped npc_importance, client 1346 added the key prefix.
LAYOUTS = (
    RelationLayout(
        4,
        has_key_prefix=True,
        has_npc_importance=False,
        clients=(ClientRange(WIDE_KEY_CLIENT),),
        key=struct.Struct("<I"),
    ),
    RelationLayout(3, has_key_prefix=True, has_npc_importance=False, clients=(ClientRange(2583, LAST_NARROW_KEY_CLIENT),)),
    RelationLayout(2, has_key_prefix=True, has_npc_importance=True, clients=(ClientRange(1346, 2575),)),
    RelationLayout(1, has_key_prefix=False, has_npc_importance=True, clients=(ClientRange(1246, 1341),)),
)


def _read_texts(reader: RecordReader) -> list[str]:
    return [reader.text(wide=True) for _ in range(DIALOG_LINE_COUNT)]


def _read_npc_key(reader: RecordReader, layout: RelationLayout) -> int:
    if not layout.has_key_prefix:
        return reader.unpack(layout.key)[0]
    (key_prefix,) = reader.unpack(layout.key)
    (npc_key,) = reader.unpack(layout.key)
    if key_prefix != npc_key:
        raise ValueError(f"{FILE_NAME} row {npc_key} follows the key prefix {key_prefix}")
    return npc_key


def _read_row(reader: RecordReader, layout: RelationLayout) -> dict:
    npc_key = _read_npc_key(reader, layout)
    covered_dialog_kr = reader.text(wide=True)
    discover_cutscene = reader.text(wide=False)
    discover_dialog_kr = reader.text(wide=True)
    discover_function = reader.text(wide=True)
    importance = {"npc_importance": reader.unpack(_U32)[0]} if layout.has_npc_importance else {}
    discover_conditions = _read_texts(reader)
    discover_dialogs_kr = _read_texts(reader)
    (unknown_discover_dialogs_kr_00,) = reader.unpack(_U32)
    return {
        KEY_FIELD: npc_key,
        "covered_dialog_kr": covered_dialog_kr,
        "discover_cutscene": discover_cutscene,
        "discover_dialog_kr": discover_dialog_kr,
        "discover_function": discover_function,
        **importance,
        "discover_conditions": discover_conditions,
        "discover_dialogs_kr": discover_dialogs_kr,
        "unknown_discover_dialogs_kr_00": unknown_discover_dialogs_kr_00,
    }


def parse_intimacyrelation_records(data: bytes) -> list[dict]:
    """Every NPC row in file order, read with the first layout (in client order)
    whose rows end at the last byte of the file. Layout 1 and 2 rows add
    `npc_importance`.

    Raises ValueError, naming where each layout broke, when none fits: a row
    runs past the file, its key prefix differs from its key, or the rows end
    before the last byte.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_counted_records(data, lambda reader: _read_row(reader, layout), FILE_NAME),
    )


def parse_intimacyrelationoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row: NPC key, row offset and row size. Raises ValueError on a count the file cannot hold."""
    return parse_bare_offset_rows(data)


def knowledge_key_of(discover_function: str) -> int | None:
    """The knowledge key a `Pushknowledge(<key>,0)` script grants, or None for any other script."""
    match = _PUSH_KNOWLEDGE.search(discover_function)
    return int(match.group(1)) if match else None
