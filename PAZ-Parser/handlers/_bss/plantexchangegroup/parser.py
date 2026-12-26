"""`plantexchangegroup.bss`: worker production groups.

    PABR | u32 count | count x row | string table | u32 string_table_start | u32 0
    row: u16 production_key | u16 production_key_dup | u16 last_exchange_slot
         | exchange_keys[21] | u32 name_ref

Each row maps a production key (the `plantzone.dbss` join) to the
`itemexchangesource.bss` exchange the node works, and carries a Korean
"node - work type" label. Only the first exchange slot is filled. The exchange
keys are u32 in Layout 3 (client 2726 on) and u16 in Layout 2 (clients 805 to
2717). Layout 1 (clients 435 to 794) has no PABR frame: a u32 count, then rows
with u16 exchange keys that hold their label as text. Nothing in the file names
its layout, so it is read with the first layout, in client order, whose rows end
where the string table or the file does. Layouts in
docs/file-formats/bss/plantexchangegroup_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Sequence
from dataclasses import dataclass
from functools import cached_property

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_strings import fixed_row_offsets, read_string_table, string_at
from _common.record_reader import RecordReader
from _bss.itemexchangesource.parser import parse_itemexchangesource_records
from _bss.itemmaingroup.drop_groups import DROP_GROUP_FILES, DropGroups, load_drop_groups


FILE_NAME = "plantexchangegroup.bss"


_EXCHANGE_SLOTS = 21


@dataclass(frozen=True)
class RowLayout:
    """One documented Production Group Row shape. `number` is its Layout N in the doc."""

    number: int
    # struct code of an exchange key.
    key_code: str
    # The PABR frame with a string table. Without it each row ends with its label.
    is_pabr: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()

    @cached_property
    def row(self) -> struct.Struct:
        """production_key to exchange_keys, and name_ref in a PABR file."""
        return struct.Struct(f"<HHH{_EXCHANGE_SLOTS}{self.key_code}{'I' if self.is_pabr else ''}")


# Newest first. Client 2726 widened the exchange keys, client 805 added the PABR frame.
LAYOUTS = (
    RowLayout(3, "I", is_pabr=True, clients=(ClientRange(2726),)),
    RowLayout(2, "H", is_pabr=True, clients=(ClientRange(805, 2717),)),
    RowLayout(1, "H", is_pabr=False, clients=(ClientRange(435, 794),)),
)


def parse_plantexchangegroup_records(data: bytes) -> list[dict]:
    """Every production group row in file order, with its label resolved.

    `exchange_key` is the first of the `exchange_keys` slots, the only one the
    files fill. Read with the first layout (in client order) whose rows end
    where the string table or the file does. Raises ValueError naming where each
    layout broke when none fits.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))


def _read_rows(data: bytes, layout: RowLayout) -> list[dict]:
    if not layout.is_pabr:
        return read_counted_records(data, lambda reader: _read_inline_row(reader, layout.row), FILE_NAME)
    offsets = fixed_row_offsets(data, layout.row.size, FILE_NAME)
    strings = read_string_table(data)
    records: list[dict] = []
    for offset in offsets:
        *values, name_ref = layout.row.unpack_from(data, offset)
        records.append(_record(values, string_at(strings, name_ref)))
    return records


def _read_inline_row(reader: RecordReader, row: struct.Struct) -> dict:
    values = reader.unpack(row)
    return _record(values, reader.text(wide=True))


def _record(values: Sequence[int], name_kr: str) -> dict:
    production_key, production_key_dup, last_exchange_slot, *exchange_keys = values
    return {
        "production_key": production_key,
        "production_key_dup": production_key_dup,
        "last_exchange_slot": last_exchange_slot,
        "exchange_key": exchange_keys[0],
        "exchange_keys": exchange_keys,
        "name_kr": name_kr,
    }


def build_production_item_index(
    groups: bytes,
    exchanges: bytes,
    maingroups: bytes,
    subgroups: bytes,
    subgroup_offsets: bytes,
) -> dict[int, tuple[int, ...]]:
    """The `PRODUCTION_ITEMS` index: each production key to its product drop group's packed item keys."""
    return _production_drop_items(groups, exchanges, (maingroups, subgroups, subgroup_offsets), is_luck=False)


def build_production_luck_item_index(
    groups: bytes,
    exchanges: bytes,
    maingroups: bytes,
    subgroups: bytes,
    subgroup_offsets: bytes,
) -> dict[int, tuple[int, ...]]:
    """The `PRODUCTION_LUCK_ITEMS` index: each production key to its luck drop group's packed item keys."""
    return _production_drop_items(groups, exchanges, (maingroups, subgroups, subgroup_offsets), is_luck=True)


def _production_drop_items(
    groups: bytes,
    exchanges: bytes,
    drop_group_files: tuple[bytes, bytes, bytes],
    is_luck: bool,
) -> dict[int, tuple[int, ...]]:
    """Each production key to the items of one drop group of its exchange.

        production_key -> exchange_key -> itemexchangesource.bss product or luck drop key
                       -> itemmaingroup.bss group -> itemsubgroup.dbss subgroups -> items

    `drop_group_files` are the payloads of `DROP_GROUP_FILES`, in that order.
    Only the production exchanges and their groups are kept, so no table that
    shows production items opens the 3 MB `itemexchangesource.bss` or the
    13 MB `itemsubgroup.dbss`. Production keys whose exchange, drop group or
    items are missing are left out.
    """
    rows = parse_plantexchangegroup_records(groups)
    wanted = {row["exchange_key"] for row in rows}
    drop_keys = {
        exchange.key: exchange.luck_drop_key if is_luck else exchange.product_drop_key
        for exchange in parse_itemexchangesource_records(exchanges)
        if exchange.key in wanted
    }
    found = _load_groups(drop_group_files, set(drop_keys.values()))
    index: dict[int, tuple[int, ...]] = {}
    for row in rows:
        item_keys = found.item_keys(drop_keys.get(row["exchange_key"], 0))
        if item_keys:
            index[row["production_key"]] = tuple(item_keys)
    return index


def _load_groups(drop_group_files: tuple[bytes, bytes, bytes], wanted: set[int]) -> DropGroups:
    companions: dict[str, bytes] = dict(zip(DROP_GROUP_FILES, drop_group_files, strict=True))
    return load_drop_groups(companions, wanted)
