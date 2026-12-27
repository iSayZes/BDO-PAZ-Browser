"""One skill tree grid in the 2016 cell format of `ge::UISkillTreeLayout_CellValue`.

`uiguildskilltreelayout.bss`, `uifusionskilltreelayout.bss`,
`uiproductskilltreelayout.bss` and the five
`ui_territorypolicyskilltree_*.bss` files hold one grid each:

    PABR | u32 width | u32 height | width * height x Cell | string table
    | u32 table_start | u32 0
    Cell (4 bytes): u8 cell_type | u8 arrow_type | u16 skill_no

Cells run column by column (cell index = column * height + row); cell type
`2` holds a skill. `uipracticeskilltreelayout.bss` keeps one such grid per
class and reads its cells with `read_cells`. That is Layout 2 (client 805 on).
Layout 1 (clients 457 to 794, the fusion tree from 485 on) is the two sizes and
the cells without the PABR frame. The territory policy files came later and
have Layout 2 only. Layouts in
docs/file-formats/bss/uiguildskilltreelayout_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import parse_with_layouts
from _common.pabr_frame import FrameLayout, frame_layouts
from _common.pabr_strings import checked_string_table_start
from _common.record_reader import RecordReader


TERRITORY_POLICY_FILES = tuple(
    f"ui_territorypolicyskilltree_{territory}.bss"
    for territory in ("balenos", "serendia", "calpheon", "media", "valencia")
)
SKILL_TREE_FILES = (
    "uiguildskilltreelayout.bss",
    "uifusionskilltreelayout.bss",
    "uiproductskilltreelayout.bss",
    *TERRITORY_POLICY_FILES,
)

LAYOUTS = frame_layouts(first_client=457)

# ge::UISkillTreeLayout_CellValueType_Blank and _Skill (2016 PDB).
CELL_TYPE_BLANK = 1
CELL_TYPE_SKILL = 2

_CELL = struct.Struct("<BBH")
_GRID_SIZE = struct.Struct("<II")
_MAGIC_SIZE = 4


@dataclass(frozen=True)
class Cell:
    cell_type: int
    arrow_type: int
    skill_no: int


@dataclass(frozen=True)
class SkillCell:
    column: int
    row: int
    arrow_type: int
    skill_no: int


@dataclass(frozen=True)
class SkillTree:
    width: int
    height: int
    # The skill cells only, in file order (column by column).
    skill_cells: tuple[SkillCell, ...]


def read_cells(reader: RecordReader, width: int, height: int, label: str) -> list[Cell]:
    """The `width * height` cells of one grid, in file order.

    Raises ValueError when the grid runs past the reader's end.
    """
    cell_count = width * height
    if cell_count * _CELL.size > reader.remaining():
        raise ValueError(f"{label} grid of {width} x {height} runs past the rows")
    return [Cell(*reader.unpack(_CELL)) for _ in range(cell_count)]


def parse_skill_tree(data: bytes, file_name: str) -> SkillTree:
    """The grid size and its skill cells.

    Raises ValueError when under neither layout the grid ends where the string
    table or the file does.
    """
    return parse_with_layouts(LAYOUTS, file_name, lambda layout: _read_tree(data, file_name, layout))


def _read_tree(data: bytes, file_name: str, layout: FrameLayout) -> SkillTree:
    start = _MAGIC_SIZE if layout.is_pabr else 0
    end = checked_string_table_start(data, file_name) if layout.is_pabr else len(data)
    reader = RecordReader(data, start, end, file_name)
    width, height = reader.unpack(_GRID_SIZE)
    cells = read_cells(reader, width, height, file_name)
    if not reader.at_end():
        raise ValueError(f"{file_name} grid ends at 0x{reader.pos:X}, not at 0x{end:X}")
    skill_cells = tuple(
        SkillCell(column=index // height, row=index % height, arrow_type=cell.arrow_type, skill_no=cell.skill_no)
        for index, cell in enumerate(cells)
        if cell.cell_type == CELL_TYPE_SKILL
    )
    return SkillTree(width=width, height=height, skill_cells=skill_cells)
