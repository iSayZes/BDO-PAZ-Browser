"""`ui_skillgroup_*.bss`: the skill window layout of every class.

    PABR | u32 class_count | class_count x grid
    | u32 tab_class_count | tab_class_count x tabs
    | u32 class_slots | class_slots x u16 root_skill_group_no | string table | trailer

    grid: u8 class_type | u32 width | u32 height | width*height x cell,
          column by column (cell index = column * height + row)
    cell: u32 type_count | type_count x u8 type | u16 group_no | u8 is_succession | u8 subgroup
    tabs: u8 class_type | u64 tab_count | tab_count x (u32 string_index | u8 subgroup)

Cell type 2 holds a `skillgroup.bss` group; the others draw the tree lines.
The grid is the developer sheet's cell grid: skill cards sit in sheet columns
0, 3 and 6, the three card columns of the skill window.

That is Layout 4 in docs/file-formats/bss/ui_skillgroup_bss.md. Going back,
Layout 3 (clients 1351 to 1360) has no class table, Layout 2 (client 1348) one
tab list for every class and cells of one type, and Layout 1 (clients 1313 to
1346) no tabs and no `subgroup`, which is then None. Nothing in the file names
its layout, so it is read with the first layout, in client order, that ends
where the string table starts.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import read_string_table, string_at, string_table_start

_MAGIC = b"PABR"
_U32 = struct.Struct("<I")
_GRID_HEADER = struct.Struct("<BII")
_CELL_TAIL = struct.Struct("<HBB")
# type, group_no, is_succession, subgroup, u8
_LAYOUT_2_CELL = struct.Struct("<BHBBB")
# type, group_no
_LAYOUT_1_CELL = struct.Struct("<BH")
_TABS_HEADER = struct.Struct("<BQ")
_TAB = struct.Struct("<IB")
_CELL_TYPE_SKILL_GROUP = 2
CARD_COLUMNS = 3


@dataclass(frozen=True)
class FileLayout:
    """One documented file shape. `number` is its Layout N in the doc.

    `cell` is a cell of one drawing type and None when each cell counts its
    types. Without `has_class_tabs`, `has_shared_tabs` says whether one tab
    list for every class follows the grids.
    """

    number: int
    cell: struct.Struct | None = None
    has_class_tabs: bool = True
    has_shared_tabs: bool = False
    has_class_table: bool = False
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    FileLayout(4, has_class_table=True, clients=(ClientRange(1363),)),
    FileLayout(3, clients=(ClientRange(1351, 1360),)),
    FileLayout(
        2, cell=_LAYOUT_2_CELL, has_class_tabs=False, has_shared_tabs=True, clients=(ClientRange(1348, 1348),)
    ),
    FileLayout(1, cell=_LAYOUT_1_CELL, has_class_tabs=False, clients=(ClientRange(1313, 1346),)),
)


@dataclass(frozen=True)
class SkillCell:
    row: int
    column: int
    group_no: int
    # None in Layout 1, which has no tabs.
    subgroup: int | None


@dataclass(frozen=True)
class ClassGrid:
    class_type: int
    width: int
    height: int
    # Skill group cells only, column by column.
    cells: tuple[SkillCell, ...]


@dataclass(frozen=True)
class Tab:
    key: str
    subgroup: int


@dataclass(frozen=True)
class SkillWindow:
    grids: tuple[ClassGrid, ...]
    tabs: dict[int, tuple[Tab, ...]]
    # The class's succession or awakening skill group by class type, 0 for a class without one.
    root_skill_group_nos: tuple[int, ...] = ()


def card_column(column: int, width: int) -> int:
    """The card column (0 left, 1 middle, 2 right) a grid column is shown in."""
    return column * CARD_COLUMNS // width


def _check(end: int, limit: int, what: str) -> None:
    if end > limit:
        raise ValueError(f"{what} runs past 0x{limit:X}")


def _parse_cell(data: bytes, pos: int, limit: int, cell: struct.Struct | None, what: str) -> tuple[bytes, int, int | None, int]:
    """A cell's drawing types, `group_no` and `subgroup`, and where it ends."""
    if cell is not None:
        end = pos + cell.size
        _check(end, limit, what)
        cell_type, group_no, *rest = cell.unpack_from(data, pos)
        return bytes((cell_type,)), group_no, rest[1] if rest else None, end
    types_start = pos + _U32.size
    _check(types_start, limit, what)
    types_end = types_start + _U32.unpack_from(data, pos)[0]
    _check(types_end + _CELL_TAIL.size, limit, what)
    group_no, _is_succession, subgroup = _CELL_TAIL.unpack_from(data, types_end)
    return data[types_start:types_end], group_no, subgroup, types_end + _CELL_TAIL.size


def _parse_grid(data: bytes, pos: int, limit: int, layout: FileLayout) -> tuple[ClassGrid, int]:
    _check(pos + _GRID_HEADER.size, limit, f"class grid at 0x{pos:X}")
    class_type, width, height = _GRID_HEADER.unpack_from(data, pos)
    pos += _GRID_HEADER.size
    cells: list[SkillCell] = []
    for index in range(width * height):
        types, group_no, subgroup, pos = _parse_cell(data, pos, limit, layout.cell, f"class {class_type} cell {index}")
        if _CELL_TYPE_SKILL_GROUP in types:
            column, row = divmod(index, height)
            cells.append(SkillCell(row=row, column=column, group_no=group_no, subgroup=subgroup))
    return ClassGrid(class_type=class_type, width=width, height=height, cells=tuple(cells)), pos


def _parse_tabs(data: bytes, pos: int, limit: int, tab_count: int, strings: list[str]) -> tuple[tuple[Tab, ...], int]:
    end = pos + tab_count * _TAB.size
    _check(end, limit, f"{tab_count:,} tabs at 0x{pos:X}")
    tabs = tuple(
        Tab(key=string_at(strings, string_index), subgroup=subgroup)
        for string_index, subgroup in _TAB.iter_unpack(data[pos:end])
    )
    return tabs, end


def _parse_class_tabs(data: bytes, pos: int, limit: int, strings: list[str]) -> tuple[dict[int, tuple[Tab, ...]], int]:
    _check(pos + _U32.size, limit, "tab directory")
    (tab_class_count,) = _U32.unpack_from(data, pos)
    pos += _U32.size
    tabs: dict[int, tuple[Tab, ...]] = {}
    for _ in range(tab_class_count):
        _check(pos + _TABS_HEADER.size, limit, f"tab entry at 0x{pos:X}")
        class_type, tab_count = _TABS_HEADER.unpack_from(data, pos)
        tabs[class_type], pos = _parse_tabs(data, pos + _TABS_HEADER.size, limit, tab_count, strings)
    return tabs, pos


def _parse_class_table(data: bytes, pos: int, limit: int) -> tuple[tuple[int, ...], int]:
    _check(pos + _U32.size, limit, "class table")
    (class_slots,) = _U32.unpack_from(data, pos)
    root_groups = struct.Struct(f"<{class_slots}H")
    pos += _U32.size
    _check(pos + root_groups.size, limit, "class table")
    return root_groups.unpack_from(data, pos), pos + root_groups.size


def _parse(data: bytes, layout: FileLayout) -> SkillWindow:
    limit = string_table_start(data)
    strings = read_string_table(data)
    (class_count,) = _U32.unpack_from(data, 4)
    pos = 8
    grids: list[ClassGrid] = []
    for _ in range(class_count):
        grid, pos = _parse_grid(data, pos, limit, layout)
        grids.append(grid)

    tabs: dict[int, tuple[Tab, ...]] = {}
    if layout.has_class_tabs:
        tabs, pos = _parse_class_tabs(data, pos, limit, strings)
    elif layout.has_shared_tabs:
        _check(pos + _U32.size, limit, "tab count")
        (tab_count,) = _U32.unpack_from(data, pos)
        shared_tabs, pos = _parse_tabs(data, pos + _U32.size, limit, tab_count, strings)
        tabs = {grid.class_type: shared_tabs for grid in grids}

    root_skill_group_nos: tuple[int, ...] = ()
    if layout.has_class_table:
        root_skill_group_nos, pos = _parse_class_table(data, pos, limit)
    if pos != limit:
        raise ValueError(f"the fields end at 0x{pos:X}, the string table starts at 0x{limit:X}")
    return SkillWindow(grids=tuple(grids), tabs=tabs, root_skill_group_nos=root_skill_group_nos)


def parse_ui_skillgroup(data: bytes) -> SkillWindow:
    """Every class grid, tab list and root skill group, read with the first layout that fits.

    Raises ValueError on a bad magic, or, naming where each layout broke, when
    in every layout a field runs past the string table or the fields end
    before it.
    """
    if data[:4] != _MAGIC:
        raise ValueError("ui_skillgroup file does not start with PABR")
    return parse_with_layouts(LAYOUTS, "ui_skillgroup file", lambda layout: _parse(data, layout))
