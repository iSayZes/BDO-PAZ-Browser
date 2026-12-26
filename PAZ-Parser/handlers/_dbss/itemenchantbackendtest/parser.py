"""itemenchantbackendtest.dbss: the itemenchant.dbss blocks up to Message Tail `+0x2B`.

The file has no offset index: a u32 count, then the blocks back to back in
the order of itemenchantoffset.dbss. Each block ends where
`_dbss.itemenchant.class_list_block.front_end` finds the end of its Message Tail part,
so the walk reads every block's lists and strings
(itemenchantbackendtest_dbss.md).
"""

from __future__ import annotations

from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import PabrOffsetRow
from _dbss.itemenchant.class_list_block import front_end
from _dbss.itemenchant.class_list_shapes import SHAPE_3426, SHAPE_3435, SHAPE_3561, BlockShape
from _dbss.itemenchant.parser import base_records, offset_record

FILE_NAME = "itemenchantbackendtest.dbss"

_COUNT_SIZE = 4
_KEY_SIZE = 4


@dataclass(frozen=True)
class FrontLayout:
    """One documented block. `number` is its Layout N in the doc."""

    number: int
    shape: BlockShape
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    FrontLayout(3, SHAPE_3561, (ClientRange(3561),)),
    FrontLayout(2, SHAPE_3435, (ClientRange(3435, 3537),)),
    FrontLayout(1, SHAPE_3426, (ClientRange(3426, 3426),)),
)


def front_block_rows(data: bytes) -> list[dict]:
    """The blocks as itemenchantoffset.dbss rows, in the first layout that walks them all."""
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _block_rows(data, layout.shape))


def _block_rows(data: bytes, shape: BlockShape) -> list[dict]:
    """Every block's key, item ID, enchant level, offset and size, in file order.

    The rows have the shape of `parse_itemenchantoffset_records`. Raises
    ValueError when a block runs past the file or the blocks do not end at
    its last byte.
    """
    if len(data) < _COUNT_SIZE:
        raise ValueError(f"{FILE_NAME} is too short to hold its block count")

    rows: list[dict] = []
    pos = _COUNT_SIZE
    for index in range(u32(data, 0)):
        if pos + _KEY_SIZE > len(data):
            raise ValueError(f"{FILE_NAME}: block {index:,} starts at {pos:,}, past the end of the file")
        try:
            end = front_end(data, pos, len(data), shape)
        except ValueError as error:
            raise ValueError(f"{FILE_NAME} block {index:,}: {error}") from error
        rows.append(offset_record(PabrOffsetRow(u32(data, pos), pos, end - pos)))
        pos = end

    if pos != len(data):
        raise ValueError(f"{FILE_NAME}: the blocks end at {pos:,} but the file is {len(data):,} bytes")
    return rows


def parse_itemenchantbackendtest_records(data: bytes) -> list[dict]:
    """One record per item from its level-0 block, with its highest level.

    The fields are those `parse_itemenchant_records` reads up to
    `life_restrict_type`; the crystal group and `second_string` sit in the
    part of the block this file does not store.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _records(data, layout.shape))


def _records(data: bytes, shape: BlockShape) -> list[dict]:
    return [
        {**fields, "block_size": row["data_size"]}
        for row, fields, _ in base_records(data, _block_rows(data, shape), FILE_NAME, shape)
    ]
