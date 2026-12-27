"""The documented itemenchant.dbss block layouts, and which one a file has.

The parser reads every block with the layout picked here. The pick tries
the layouts in client order (`client_versions.py`) on base blocks spread over
the file and keeps the first that reads all of them. Both readers
(`class_array_block.py`, `class_list_block.py`) walk a block to its end and must
stop at its last byte. A few blocks are not enough: neighbouring layouts can
differ in the entries of one list that 9% of the blocks fill.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from _common.client_versions import ClientRange, client_order
from _common.pabr_strings import read_string_table, string_table_start
from .class_array_block import read_block as read_array_block
from .class_array_shapes import (
    SHAPE_1096,
    SHAPE_1118,
    SHAPE_1156,
    SHAPE_1164,
    SHAPE_1167,
    SHAPE_1173,
    SHAPE_1183,
    SHAPE_1192,
    SHAPE_1203,
    SHAPE_1210,
    SHAPE_1217,
    SHAPE_1230,
    SHAPE_1250,
    SHAPE_1256,
    SHAPE_1267,
    SHAPE_1276,
    SHAPE_1292,
    SHAPE_1304,
    SHAPE_1321,
    SHAPE_1327,
    SHAPE_1421,
    SHAPE_1439,
    SHAPE_1450,
    SHAPE_1462,
    SHAPE_1485,
    SHAPE_1500,
    SHAPE_1537,
    SHAPE_1717,
    SHAPE_1754,
    SHAPE_1790,
    ArrayShape,
)
from .class_list_block import check_block
from .class_list_shapes import (
    SHAPE_1832,
    SHAPE_1933,
    SHAPE_1996,
    SHAPE_2073,
    SHAPE_2089,
    SHAPE_2107,
    SHAPE_2142,
    SHAPE_2151,
    SHAPE_2189,
    SHAPE_2196,
    SHAPE_2218,
    SHAPE_2259,
    SHAPE_2302,
    SHAPE_2444,
    SHAPE_2498,
    SHAPE_2601,
    SHAPE_2900,
    SHAPE_3037,
    SHAPE_3177,
    SHAPE_3203,
    SHAPE_3381,
    SHAPE_3387,
    SHAPE_3396,
    SHAPE_3402,
    SHAPE_3412,
    SHAPE_3426,
    SHAPE_3435,
    SHAPE_3561,
    BlockShape,
)


@dataclass(frozen=True)
class BlockLayout:
    """One documented block shape. `number` is its Layout N in the doc."""

    number: int
    shape: BlockShape | ArrayShape
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


@dataclass(frozen=True)
class FileLayout:
    """The layout of one file, with what its blocks need from the rest of the file."""

    shape: BlockShape | ArrayShape
    # The string table that blocks without inline texts point into, empty on the other layouts.
    strings: tuple[str, ...] = ()


# Newest first.
LAYOUTS = (
    BlockLayout(58, SHAPE_3561, (ClientRange(3561),)),
    BlockLayout(57, SHAPE_3435, (ClientRange(3435, 3537),)),
    BlockLayout(56, SHAPE_3426, (ClientRange(3426, 3426),)),
    BlockLayout(55, SHAPE_3412, (ClientRange(3412, 3418),)),
    BlockLayout(54, SHAPE_3402, (ClientRange(3402, 3402),)),
    BlockLayout(53, SHAPE_3396, (ClientRange(3396, 3396),)),
    BlockLayout(52, SHAPE_3387, (ClientRange(3387, 3387),)),
    BlockLayout(51, SHAPE_3381, (ClientRange(3381, 3381),)),
    BlockLayout(50, SHAPE_3203, (ClientRange(3203, 3373),)),
    BlockLayout(49, SHAPE_3177, (ClientRange(3177, 3193),)),
    BlockLayout(48, SHAPE_3037, (ClientRange(3037, 3169),)),
    BlockLayout(47, SHAPE_2900, (ClientRange(2900, 3030),)),
    BlockLayout(46, SHAPE_2601, (ClientRange(2601, 2891),)),
    BlockLayout(45, SHAPE_2498, (ClientRange(2498, 2592),)),
    BlockLayout(44, SHAPE_2444, (ClientRange(2444, 2492),)),
    BlockLayout(43, SHAPE_2302, (ClientRange(2302, 2438),)),
    BlockLayout(42, SHAPE_2259, (ClientRange(2259, 2295),)),
    BlockLayout(41, SHAPE_2218, (ClientRange(2218, 2250),)),
    BlockLayout(40, SHAPE_2196, (ClientRange(2196, 2215),)),
    BlockLayout(39, SHAPE_2189, (ClientRange(2189, 2192),)),
    BlockLayout(38, SHAPE_2151, (ClientRange(2151, 2183),)),
    BlockLayout(37, SHAPE_2142, (ClientRange(2142, 2147),)),
    BlockLayout(36, SHAPE_2107, (ClientRange(2107, 2138),)),
    BlockLayout(35, SHAPE_2089, (ClientRange(2089, 2098),)),
    BlockLayout(34, SHAPE_2073, (ClientRange(2073, 2081),)),
    BlockLayout(33, SHAPE_1996, (ClientRange(1996, 2067),)),
    BlockLayout(32, SHAPE_1933, (ClientRange(1933, 1991),)),
    BlockLayout(31, SHAPE_1832, (ClientRange(1832, 1927),)),
    BlockLayout(30, SHAPE_1790, (ClientRange(1790, 1826),)),
    BlockLayout(29, SHAPE_1754, (ClientRange(1754, 1784),)),
    BlockLayout(28, SHAPE_1717, (ClientRange(1717, 1749),)),
    BlockLayout(27, SHAPE_1537, (ClientRange(1537, 1710),)),
    BlockLayout(26, SHAPE_1500, (ClientRange(1500, 1529), ClientRange(1481, 1481))),
    BlockLayout(25, SHAPE_1485, (ClientRange(1485, 1493),)),
    BlockLayout(24, SHAPE_1462, (ClientRange(1462, 1474),)),
    BlockLayout(23, SHAPE_1450, (ClientRange(1450, 1459),)),
    BlockLayout(22, SHAPE_1439, (ClientRange(1439, 1445),)),
    BlockLayout(21, SHAPE_1421, (ClientRange(1421, 1433),)),
    BlockLayout(20, SHAPE_1327, (ClientRange(1327, 1417),)),
    BlockLayout(19, SHAPE_1321, (ClientRange(1321, 1324),)),
    BlockLayout(18, SHAPE_1304, (ClientRange(1304, 1319),)),
    BlockLayout(17, SHAPE_1292, (ClientRange(1292, 1292),)),
    BlockLayout(16, SHAPE_1276, (ClientRange(1276, 1286),)),
    BlockLayout(15, SHAPE_1267, (ClientRange(1267, 1267),)),
    BlockLayout(14, SHAPE_1256, (ClientRange(1256, 1261),)),
    BlockLayout(13, SHAPE_1250, (ClientRange(1250, 1250),)),
    BlockLayout(12, SHAPE_1230, (ClientRange(1230, 1246),)),
    BlockLayout(11, SHAPE_1217, (ClientRange(1217, 1226),)),
    BlockLayout(10, SHAPE_1210, (ClientRange(1210, 1211),)),
    BlockLayout(9, SHAPE_1203, (ClientRange(1203, 1208),)),
    BlockLayout(8, SHAPE_1192, (ClientRange(1192, 1197),)),
    BlockLayout(7, SHAPE_1183, (ClientRange(1183, 1187),)),
    BlockLayout(6, SHAPE_1173, (ClientRange(1173, 1177),)),
    BlockLayout(5, SHAPE_1167, (ClientRange(1167, 1167),)),
    BlockLayout(4, SHAPE_1164, (ClientRange(1164, 1164),)),
    BlockLayout(3, SHAPE_1156, (ClientRange(1156, 1156),)),
    BlockLayout(2, SHAPE_1118, (ClientRange(1118, 1149),)),
    BlockLayout(1, SHAPE_1096, (ClientRange(1096, 1109),)),
)

# How many base blocks a layout must read to be picked, spread over the file.
_SAMPLE_BLOCKS = 256


def sized_rows(data: bytes, offset_rows: list[dict]) -> list[dict]:
    """`offset_rows` with the size of every block.

    The offset file of clients up to 1187 stores size 0 in every row. A block
    ends there at the next one, and the last at the string table.
    """
    if any(row["data_size"] for row in offset_rows):
        return offset_rows
    starts = sorted(row["data_offset"] for row in offset_rows)
    size_at = {start: end - start for start, end in zip(starts, [*starts[1:], string_table_start(data)])}
    return [{**row, "data_size": size_at[row["data_offset"]]} for row in offset_rows]


def _strings(data: bytes, shape: BlockShape | ArrayShape) -> tuple[str, ...]:
    if isinstance(shape, BlockShape) or shape.has_inline_texts:
        return ()
    return tuple(read_string_table(data))


def _break(layout: BlockLayout, strings: tuple[str, ...], data: bytes, sample: Sequence[dict]) -> str | None:
    """Where `layout` fails on the `sample` rows, or None when it reads them all."""
    for row in sample:
        start = row["data_offset"]
        end = start + row["data_size"]
        try:
            if isinstance(layout.shape, BlockShape):
                check_block(data, start, end, layout.shape)
            else:
                read_array_block(data, start, end, layout.shape, strings)
        except ValueError as error:
            return f"key {row['key']}: {error}"
    return None


def _sample(data: bytes, base_rows: Sequence[dict]) -> list[dict]:
    """Up to `_SAMPLE_BLOCKS` rows spread over those whose block lies inside the file."""
    inside = [row for row in base_rows if row["data_offset"] + row["data_size"] <= len(data)]
    step = -(-len(inside) // _SAMPLE_BLOCKS) or 1
    return inside[::step]


def file_layout(data: bytes, base_rows: Sequence[dict]) -> FileLayout:
    """The layout of the file `data`, from its level-0 offset rows `base_rows`.

    Rows whose block runs past the file are left out of the sample. Raises
    ValueError, naming where each layout broke, when none fits.
    """
    sample = _sample(data, base_rows)
    breaks: list[str] = []
    for layout in client_order(LAYOUTS, lambda layout: layout.clients):
        try:
            strings = _strings(data, layout.shape)
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
            continue
        broke = _break(layout, strings, data, sample)
        if broke is None:
            return FileLayout(layout.shape, strings)
        breaks.append(f"Layout {layout.number}: {broke}")
    raise ValueError(f"itemenchant.dbss fits no known layout ({'; '.join(breaks)})")
