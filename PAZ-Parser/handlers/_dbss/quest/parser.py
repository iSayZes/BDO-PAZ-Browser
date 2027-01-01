"""`quest.dbss`: quest definitions, read field by field from the first record on.

A u32 count, then the records back to back. Each holds its packed quest ID, and
from client 2059 on a second copy of it near its end, so the file needs no
companion. `build_quest_index` keeps the first of the layouts (`layouts.py`)
that reads the whole file; the other functions read single records through it.
Full layouts in docs/file-formats/dbss/quest_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Iterator
from dataclasses import dataclass
from functools import partial
from typing import Any, cast

from _common.client_versions import parse_with_layouts
from _common.inline_text import decode_inline_text
from _common.record_reader import RecordReader
from _common.shared_parse import shared_parse
from _common.ui_texture import ui_texture_path
from .family_stat import family_stats
from .layouts import LAYOUTS, QuestLayout
from .model import QuestRecord


_COUNT = struct.Struct("<I")
_ID_FIELDS = frozenset(("packed_quest_id", "packed_quest_id_echo"))
_ICON_FIELDS = frozenset(("packed_quest_id", "icon_path", "growth_pass_icon_path"))
# Every field of every layout, None until the file's own layout fills it.
_NOT_STORED: dict[str, Any] = dict.fromkeys(sorted(frozenset().union(*(layout.names for layout in LAYOUTS))))


@dataclass(frozen=True)
class QuestIndex:
    """Where each record starts; built once per file by one walk."""

    layout: QuestLayout
    packed_quest_ids: list[int]
    record_starts: list[int]

    def __len__(self) -> int:
        return len(self.record_starts)


def _read_fields(reader: RecordReader, layout: QuestLayout, wanted: frozenset[str]) -> dict[str, Any]:
    """The fields of the parts that hold a `wanted` name; the other parts are skipped."""
    fields: dict[str, Any] = {}
    for part in layout.parts:
        if wanted.isdisjoint(part.names):
            part.skip(reader)
        else:
            fields.update(part.read(reader))
    return fields


def _reader(data: bytes, start: int, row: int) -> RecordReader:
    return RecordReader(data, start, len(data), f"quest.dbss record {row} at 0x{start:X}")


def _walk(data: bytes, layout: QuestLayout) -> QuestIndex:
    """Find every record.

    Raises ValueError when a field runs past the file, the two copies of a
    packed quest ID differ, or the last record does not end the file.
    """
    if len(data) < _COUNT.size:
        raise ValueError("quest.dbss is too small for its header")
    (count,) = _COUNT.unpack_from(data)

    ids: list[int] = []
    starts: list[int] = []
    start = _COUNT.size
    for row in range(count):
        reader = _reader(data, start, row)
        fields = _read_fields(reader, layout, _ID_FIELDS)
        packed_quest_id = fields["packed_quest_id"]
        echo = fields.get("packed_quest_id_echo", packed_quest_id)
        if echo != packed_quest_id:
            raise ValueError(f"quest.dbss record {row} at 0x{start:X} holds the IDs {packed_quest_id} and {echo}")
        ids.append(packed_quest_id)
        starts.append(start)
        start = reader.pos
    if start != len(data):
        raise ValueError(f"quest.dbss records end at 0x{start:X}, the file at 0x{len(data):X}")
    return QuestIndex(layout, ids, starts)


@shared_parse
def build_quest_index(data: bytes) -> QuestIndex:
    """Walk every record with the first layout that reads the whole file.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(LAYOUTS, "quest.dbss", partial(_walk, data))


def parse_quest_record(data: bytes, index: QuestIndex, row: int) -> QuestRecord:
    start = index.record_starts[row]
    reader = _reader(data, start, row)
    fields = _read_fields(reader, index.layout, index.layout.names)
    packed_quest_id = fields["packed_quest_id"]
    return cast(QuestRecord, {
        **_NOT_STORED,
        **fields,
        "row": row,
        "offset": start,
        "size": reader.pos - start,
        "quest_chain_id": packed_quest_id & 0xFFFF,
        "quest_id": packed_quest_id >> 16,
        "objective_text_kr": decode_inline_text(fields["objective_text_kr"]),
        "family_stats": family_stats(fields["base_rewards"]),
    })


def read_quest_fields(data: bytes, index: QuestIndex, wanted: frozenset[str]) -> Iterator[dict[str, Any]]:
    """Per record the fields of the parts that hold a `wanted` name; a field the layout lacks is left out."""
    for row, start in enumerate(index.record_starts):
        yield _read_fields(_reader(data, start, row), index.layout, wanted)


def build_quest_icon_index(data: bytes) -> dict[int, str]:
    """Map packed quest ID to icon path; Growth Pass quests have only the second path."""
    index = build_quest_index(data)
    icons: dict[int, str] = {}
    for fields in read_quest_fields(data, index, _ICON_FIELDS):
        icon = fields["icon_path"] or fields["growth_pass_icon_path"]
        if icon:
            # A few stored paths carry a doubled separator, such as
            # "Icon/Quest//lost_wagon.dds", which can never match a PAZ entry.
            icons[fields["packed_quest_id"]] = ui_texture_path(icon.replace("//", "/"))
    return icons
