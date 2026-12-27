"""`effectfilename.bss`: the hit and footstep effect grids.

    PABR | Attack Table[10] | Special Table[10] | Ground Row[30]
         | String Table | u32 string_table_start | u32 0
    Attack Table: Weapon Row[100]     Special Table: Weapon Row[501]
    Weapon Row: u32[100] effect_refs (one per armor type)
    Ground Row: u32[5] effect_refs (one per movement column)

No row count follows the magic: the grids have a fixed size. Every ref
indexes the string table; a ref to the empty string is an empty cell. That is
Layout 6 (client 1481 on). The older layouts have fewer or smaller grids:

    Layout 5 (1462 to 1474)  Special Table: Weapon Row[100]
    Layout 4 (1069 to 1459)  no Special Table
    Layout 3 (805 to 1064)   one Attack Table and no Special Table
    Layout 2 (531 to 794)    Layout 3 with no PABR magic and no string table,
                             each cell a str8 with its effects
    Layout 1 (485 to 526)    Layout 2 with an Attack Table of 35 x 35 cells

Layouts in docs/file-formats/bss/effectfilename_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Iterable, Iterator
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import check_pabr, check_rows_end, read_string_table
from _common.record_reader import RecordReader


FILE_NAME = "effectfilename.bss"

# Grid names, as the doc's File Layout fields.
ATTACK_TABLES = "attack_tables"
SPECIAL_ATTACK_TABLES = "special_attack_tables"
GROUND_ROWS = "ground_rows"

_MAGIC_SIZE = 4
_REF_SIZE = 4
_TABLE_COUNT = 10
_ATTACK_WEAPON_ROWS = 100
_ARMOR_CELLS = 100
_GROUND_ROW_COUNT = 30
_GROUND_COLUMNS = 5


@dataclass(frozen=True)
class _Grid:
    """One grid: `tables` x `rows` x `columns` refs (`tables` is 0 for no table level)."""

    name: str
    tables: int
    rows: int
    columns: int

    @property
    def ref_count(self) -> int:
        return max(self.tables, 1) * self.rows * self.columns


@dataclass(frozen=True)
class EffectLayout:
    """One documented file shape. `number` is its Layout N in the doc."""

    number: int
    # In file order.
    grids: tuple[_Grid, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]
    # The PABR frame with a string table. Without it each cell holds its text.
    is_pabr: bool = True


_ATTACK_GRID = _Grid(ATTACK_TABLES, _TABLE_COUNT, _ATTACK_WEAPON_ROWS, _ARMOR_CELLS)
_ONE_ATTACK_GRID = _Grid(ATTACK_TABLES, 1, _ATTACK_WEAPON_ROWS, _ARMOR_CELLS)
_GROUND_GRID = _Grid(GROUND_ROWS, 0, _GROUND_ROW_COUNT, _GROUND_COLUMNS)


def _special_grid(rows: int) -> _Grid:
    return _Grid(SPECIAL_ATTACK_TABLES, _TABLE_COUNT, rows, _ARMOR_CELLS)


# Newest first.
LAYOUTS = (
    EffectLayout(6, (_ATTACK_GRID, _special_grid(501), _GROUND_GRID), (ClientRange(1481),)),
    EffectLayout(5, (_ATTACK_GRID, _special_grid(100), _GROUND_GRID), (ClientRange(1462, 1474),)),
    EffectLayout(4, (_ATTACK_GRID, _GROUND_GRID), (ClientRange(1069, 1459),)),
    EffectLayout(3, (_ONE_ATTACK_GRID, _GROUND_GRID), (ClientRange(805, 1064),)),
    EffectLayout(2, (_ONE_ATTACK_GRID, _GROUND_GRID), (ClientRange(531, 794),), is_pabr=False),
    EffectLayout(1, (_Grid(ATTACK_TABLES, 1, 35, 35), _GROUND_GRID), (ClientRange(485, 526),), is_pabr=False),
)


def _grid_cells(grid: _Grid, cells: Iterable[tuple[int | None, str]]) -> Iterator[dict]:
    """The filled cells of one grid in file order, from the string index and effect of every cell."""
    for index, (ref, effect) in enumerate(cells):
        if not effect:
            continue
        table, rest = divmod(index, grid.rows * grid.columns)
        row, column = divmod(rest, grid.columns)
        yield {
            "grid": grid.name,
            "table_index": table if grid.tables else None,
            "row_index": row,
            "column_index": column,
            "effect_ref": ref,
            "effect": effect,
        }


def parse_effectfilename_cells(data: bytes) -> list[dict]:
    """Every cell that names an effect, grid by grid in file order.

    `effect_ref`, the string table index, is None in Layouts 1 and 2. Raises
    ValueError on a ref past the string table, or when under no layout the
    grids end where the string table or the file does.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: _read_pabr_cells(data, layout) if layout.is_pabr else _read_text_cells(data, layout),
    )


def _read_pabr_cells(data: bytes, layout: EffectLayout) -> list[dict]:
    check_pabr(data, FILE_NAME)
    ref_count = sum(grid.ref_count for grid in layout.grids)
    check_rows_end(data, _MAGIC_SIZE + ref_count * _REF_SIZE, f"{FILE_NAME} grids")
    strings = read_string_table(data)
    cells: list[dict] = []
    pos = _MAGIC_SIZE
    for grid in layout.grids:
        refs = struct.unpack_from(f"<{grid.ref_count}I", data, pos)
        pos += grid.ref_count * _REF_SIZE
        bad = next((ref for ref in refs if ref >= len(strings)), None)
        if bad is not None:
            raise ValueError(f"{FILE_NAME} {grid.name} ref {bad} is past the {len(strings)} strings")
        cells.extend(_grid_cells(grid, ((ref, strings[ref]) for ref in refs)))
    return cells


def _read_text_cells(data: bytes, layout: EffectLayout) -> list[dict]:
    reader = RecordReader(data, 0, len(data), FILE_NAME)
    cells: list[dict] = []
    for grid in layout.grids:
        cells.extend(_grid_cells(grid, ((None, reader.text(wide=False)) for _ in range(grid.ref_count))))
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME} grids end at 0x{reader.pos:X}, the file at 0x{len(data):X}")
    return cells
