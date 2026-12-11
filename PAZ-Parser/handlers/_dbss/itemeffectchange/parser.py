"""`itemeffectchange.dbss`: the model an item mesh uses at each enhancement level.

    u32 group_count | group_count x Group
    Group: u32 entry_count | entry_count x (mesh_key | u8 enchant_level | str8 mesh_file)

`itemeffectchangeoffset.dbss` has the same groups in another order, each a
u32 row count, the mesh key and (u32 enchant_level, offset, size) rows.

Layout 2 (client 3387 on) stores `mesh_key` as a u32 in both files, Layout 1
(clients 1276 to 3381) as a u16. A file is read with the first layout, in
client order, whose groups end at the last byte. Full layout in
docs/file-formats/dbss/itemeffectchange_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass

from _common.client_versions import ClientRange, client_order
from _common.counted_rows import read_counted_records
from _common.record_reader import RecordReader


FILE_NAME = "itemeffectchange.dbss"
OFFSET_FILE = "itemeffectchangeoffset.dbss"

_U32 = struct.Struct("<I")
_INDEX_ROW = struct.Struct("<III")


@dataclass(frozen=True)
class MeshKeyLayout:
    """One documented `mesh_key` width. `number` is its Layout N in the doc."""

    number: int
    # Entry head: mesh_key | enchant_level.
    entry_head: struct.Struct
    # Index Group head: row_count | mesh_key.
    index_group_head: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 3387 widened mesh_key from u16 to u32.
LAYOUTS = (
    MeshKeyLayout(2, struct.Struct("<IB"), struct.Struct("<II"), (ClientRange(3387),)),
    MeshKeyLayout(1, struct.Struct("<HB"), struct.Struct("<IH"), (ClientRange(1276, 3381),)),
)
assert [layout.entry_head.size for layout in LAYOUTS] == [5, 3]
assert [layout.index_group_head.size for layout in LAYOUTS] == [8, 6]


def _group_reader(layout: MeshKeyLayout) -> Callable[[RecordReader], dict]:
    def read_group(reader: RecordReader) -> dict:
        (entry_count,) = reader.unpack(_U32)
        entries = []
        for _ in range(entry_count):
            mesh_key, enchant_level = reader.unpack(layout.entry_head)
            entries.append({
                "mesh_key": mesh_key,
                "enchant_level": enchant_level,
                "entry_count": entry_count,
                "mesh_file": reader.text(wide=False),
            })
        return {"entries": entries}

    return read_group


def _index_group_reader(layout: MeshKeyLayout) -> Callable[[RecordReader], dict]:
    def read_index_group(reader: RecordReader) -> dict:
        row_count, mesh_key = reader.unpack(layout.index_group_head)
        rows = []
        for _ in range(row_count):
            enchant_level, offset, size = reader.unpack(_INDEX_ROW)
            rows.append({"mesh_key": mesh_key, "enchant_level": enchant_level, "offset": offset, "size": size})
        return {"entries": rows}

    return read_index_group


def _read_first_fitting(
    data: bytes,
    file_name: str,
    group_reader: Callable[[MeshKeyLayout], Callable[[RecordReader], dict]],
) -> list[dict]:
    """The rows of every group, read with the first layout (in client order) that fits."""
    breaks: list[str] = []
    for layout in client_order(LAYOUTS, lambda layout: layout.clients):
        try:
            groups = read_counted_records(data, group_reader(layout), file_name)
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
            continue
        return [row for group in groups for row in group["entries"]]
    raise ValueError(f"{file_name} fits no known layout ({'; '.join(breaks)})")


def parse_itemeffectchange_records(data: bytes) -> list[dict]:
    """Every entry in file order, with its group's `entry_count`.

    Raises ValueError when in no layout the groups end at the last byte.
    """
    return _read_first_fitting(data, FILE_NAME, _group_reader)


def parse_itemeffectchangeoffset_records(data: bytes) -> list[dict]:
    """Every index row in file order, with its group's `mesh_key`.

    Raises ValueError like `parse_itemeffectchange_records()`.
    """
    return _read_first_fitting(data, OFFSET_FILE, _index_group_reader)
