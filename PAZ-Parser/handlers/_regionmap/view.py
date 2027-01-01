"""`.bkd` preview: the map bitmap as an image, every fourth pixel of it."""

from __future__ import annotations

import codecs
import struct
import zlib
from collections.abc import Sequence
from pathlib import Path

from bdo_models import PazEntry
from bdo_preview import ViewHandler, image_meta, image_view_html

from _bss.regioninfo.parser import FILE_NAME as REGIONINFO_FILE
from _common.html import error
from .parser import PALETTE_SUFFIX, RUNS_SUFFIX, MapPalette, parse_palette, parse_runs, painted_rows
from .region_colors import REGIONINFO, region_colors

# The full 11,560 x 10,540 bitmap would take 487 MB in the browser.
_STEP = 4
_UNKNOWN_REGION = 0x808080
_OPAQUE = b"\xff"
_CLEAR = bytes(4)
_NO_FILTER = b"\0"  # the filter type byte before each PNG row
_PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
_PNG_RGBA_8 = bytes((8, 6, 0, 0, 0))  # bit depth, colour type RGBA, compression, filter, interlace


class MapImageHandler(ViewHandler):
    view_label_key = "preview.tabImage"

    def companions(self, entry: PazEntry) -> list[str]:
        return [entry.internal_path.removesuffix(RUNS_SUFFIX) + PALETTE_SUFFIX, REGIONINFO]

    def render(self, data: bytes, entry: PazEntry, companions: dict[str, bytes]) -> str:
        name = Path(entry.internal_path).name
        palette_name = name.removesuffix(RUNS_SUFFIX) + PALETTE_SUFFIX
        palette_data = companions.get(palette_name)
        if palette_data is None:
            return error(f"{name} needs {palette_name}, which this client does not have")
        try:
            palette = parse_palette(palette_data)
            rows = map_rows(data, palette, region_colors(companions.get(REGIONINFO_FILE)))
        except ValueError as ex:
            return error(f"{name} could not be parsed: {ex}")
        source = "data:image/png;base64," + codecs.encode(png_bytes(rows), "base64").decode().replace("\n", "")
        return image_view_html(source, name, image_meta(palette.width, palette.height, data, f"1:{_STEP}"))


def map_rows(data: bytes, palette: MapPalette, colors_by_region: dict[int, int], step: int = _STEP) -> list[bytes]:
    """The map as rows of RGBA pixels; a pixel without a palette entry is transparent."""
    colors = palette.colors or [colors_by_region.get(key, _UNKNOWN_REGION) for key in palette.region_keys]
    paints = [(color & 0xFFFFFF).to_bytes(3, "big") + _OPAQUE for color in colors]
    return list(painted_rows(parse_runs(data), palette, step, paints, _CLEAR))


def png_bytes(rows: Sequence[bytes]) -> bytes:
    """Rows of RGBA pixels as a PNG file; handler code cannot import Pillow."""
    width, height = len(rows[0]) // len(_CLEAR), len(rows)
    body = b"".join(_NO_FILTER + row for row in rows)
    return (
        _PNG_SIGNATURE
        + _png_chunk(b"IHDR", struct.pack(">II", width, height) + _PNG_RGBA_8)
        + _png_chunk(b"IDAT", zlib.compress(body))
        + _png_chunk(b"IEND", b"")
    )


def _png_chunk(kind: bytes, body: bytes) -> bytes:
    return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))
