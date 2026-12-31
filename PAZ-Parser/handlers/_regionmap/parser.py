"""The map bitmaps the game looks a world position up in: `<name>.bmp.bkd` holds the
pixels as runs of palette indexes, `<name>.bmp.rid` the palette and the size.

The palette holds the u16 region keys of a region map, else one u32 colour
(`0x00rrggbb`) per entry. Full description in docs/file-formats/other/regionmap_bkd.md,
regionmap_rid.md and mapcolor_rid.md.
"""

from __future__ import annotations

import struct
from collections.abc import Iterator, Sequence
from dataclasses import dataclass

MAP_FOLDER = "ui_texture/minimap/area"
RUNS_SUFFIX = ".bkd"
PALETTE_SUFFIX = ".rid"

_MAGIC = b"PABR"
_U32 = struct.Struct("<I")
_HEADER_SIZE = 8  # magic, count
# string_count (0), string_table_start, zero
_FOOTER = struct.Struct("<3I")
# map index, sector_end_x, sector_start_x, bytes per bitmap row, width, height,
# world units per pixel (x, y), sectors per pixel (x, y), one unknown byte
_GEOMETRY = struct.Struct("<Hiiiii4fB")
_REGION_KEY_SIZE = 2
_COLOR_SIZE = 4
_PIXELS_PER_LIST = 1 << 16


@dataclass(frozen=True)
class MapPalette:
    """The `.rid` of a map: what each palette index stands for, and the bitmap's size in pixels."""

    map_index: int
    width: int
    height: int
    region_keys: tuple[int, ...]  # empty on a map of colours
    colors: tuple[int, ...]  # 0xrrggbb, empty on a region map


@dataclass(frozen=True)
class MapRuns:
    """The `.bkd` of a map: run `i` covers the pixels from `starts[i]` to the next start, row by row from the north."""

    starts: list[int]
    palette_indexes: list[int]


def parse_palette(data: bytes) -> MapPalette:
    """Raises ValueError when the file is no palette."""
    count, body_end = _count_and_end(data)
    palette_end = body_end - _GEOMETRY.size
    palette_size = palette_end - _HEADER_SIZE
    if palette_size not in (count * _REGION_KEY_SIZE, count * _COLOR_SIZE):
        raise ValueError(f"{palette_size} bytes do not hold {count} region keys or colours")
    is_region_map = palette_size == count * _REGION_KEY_SIZE
    values = struct.unpack_from(f"<{count}{'H' if is_region_map else 'I'}", data, _HEADER_SIZE)
    map_index, _, _, _, width, height, *_ = _GEOMETRY.unpack_from(data, palette_end)
    if width <= 0 or height <= 0:
        raise ValueError(f"the bitmap is {width} x {height} pixels")
    return MapPalette(map_index, width, height, values if is_region_map else (), () if is_region_map else values)


def parse_runs(data: bytes) -> MapRuns:
    """Raises ValueError when the lists do not fill the file or a list with runs does not start at its first pixel."""
    list_count, body_end = _count_and_end(data)
    starts: list[int] = []
    palette_indexes: list[int] = []
    pos = _HEADER_SIZE
    for number in range(list_count):
        if pos + _U32.size > body_end:
            raise ValueError(f"list {number} of {list_count} starts past the end of the lists")
        run_count = _U32.unpack_from(data, pos)[0]
        pos += _U32.size
        if pos + run_count * 4 > body_end:
            raise ValueError(f"list {number} at 0x{pos:X} has {run_count} runs, more than fit")
        # The last list is empty when the bitmap ends on a list border (greatseamap.bmp).
        if not run_count:
            continue
        values = struct.unpack_from(f"<{run_count * 2}H", data, pos)
        if values[0]:
            raise ValueError(f"list {number} at 0x{pos:X} starts at pixel {values[0]}")
        first_pixel = number * _PIXELS_PER_LIST
        starts.extend(first_pixel + pixel_low for pixel_low in values[::2])
        palette_indexes.extend(values[1::2])
        pos += run_count * 4
    if pos != body_end or not starts:
        raise ValueError(f"the lists end at 0x{pos:X}, the file says 0x{body_end:X}")
    return MapRuns(starts, palette_indexes)


def pixel_counts(runs: MapRuns, palette: MapPalette) -> list[int]:
    """How many pixels of the full bitmap show each palette entry."""
    counts = [0] * len(palette.region_keys or palette.colors)
    ends = [*runs.starts[1:], palette.width * palette.height]
    for start, end, index in zip(runs.starts, ends, runs.palette_indexes, strict=True):
        if index < len(counts):
            counts[index] += end - start
    return counts


def painted_rows(
    runs: MapRuns, palette: MapPalette, step: int, paints: Sequence[bytes], no_entry: bytes,
) -> Iterator[bytes]:
    """Every `step`-th row from the north, `paints[palette index]` for every `step`-th pixel of it.

    A pixel whose index has no palette entry gets `no_entry`.
    """
    width = palette.width
    ends = [*runs.starts[1:], width * palette.height]
    run = 0
    for row_start in range(0, width * palette.height, width * step):
        while ends[run] <= row_start:
            run += 1
        parts: list[bytes] = []
        column = 0
        current = run
        while column < width:
            end = min(ends[current] - row_start, width)
            index = runs.palette_indexes[current]
            paint = paints[index] if index < len(paints) else no_entry
            parts.append(paint * (_samples_before(end, step) - _samples_before(column, step)))
            column = end
            current += 1
        yield b"".join(parts)


def _samples_before(column: int, step: int) -> int:
    """How many of the columns 0, `step`, 2 x `step`, ... are left of `column`."""
    return (column + step - 1) // step


def _count_and_end(data: bytes) -> tuple[int, int]:
    """The u32 count after the magic and the offset the body ends at, both checked against the file."""
    body_end = len(data) - _FOOTER.size
    if data[:4] != _MAGIC or body_end < _HEADER_SIZE:
        raise ValueError("it does not start with PABR")
    string_count, table_start, _ = _FOOTER.unpack_from(data, body_end)
    if string_count or table_start != body_end:
        raise ValueError(f"the string table is at 0x{table_start:X} with {string_count} strings, not empty at 0x{body_end:X}")
    return _U32.unpack_from(data, 4)[0], body_end
