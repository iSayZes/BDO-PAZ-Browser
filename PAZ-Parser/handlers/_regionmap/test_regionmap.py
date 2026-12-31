from __future__ import annotations

import io
import struct

import numpy as np
import pytest

from _regionmap.palette_table import MapPaletteHandler
from _regionmap.parser import painted_rows, parse_palette, parse_runs, pixel_counts
from _regionmap.region_colors import region_colors
from _regionmap.view import MapImageHandler, map_rows, png_bytes
from _xml.regionclientdata.parser import parse_regionclientdata
from bdo_models import PazEntry
from tests.fixtures import fetch_missing, load_binary_fixture

_MAPS = ("regionmap_new.bmp", "siegemap.bmp", "greatseamap.bmp")
_FIXTURES = [f"{name}{suffix}" for name in _MAPS for suffix in (".bkd", ".rid")]
_SECTOR = 12_800
_WEST, _NORTH = -160, 160
_SECTORS_X, _SECTORS_Z = 272, 248


@pytest.fixture(scope="module", autouse=True)
def _map_files() -> None:
    fetch_missing([*_FIXTURES, "regioninfo.bss", "regionclientdata_en_.xml"])


def _entry(name: str) -> PazEntry:
    return PazEntry("pad00001.paz", f"ui_texture/minimap/area/{name}", 0, 0, 0, 0, 0)


def _with_footer(body: bytes) -> bytes:
    return body + struct.pack("<3I", 0, len(body), 0)


def _palette_file(values: list[int], width: int, height: int, code: str = "I") -> bytes:
    geometry = struct.pack("<Hiiiii4fB", 4, 112, -160, width * 3, width, height, 1, 1, 1, 1, 0)
    return _with_footer(b"PABR" + struct.pack(f"<I{len(values)}{code}", len(values), *values) + geometry)


def _runs_file(lists: list[list[tuple[int, int]]]) -> bytes:
    body = b"PABR" + struct.pack("<I", len(lists))
    for runs in lists:
        body += struct.pack("<I", len(runs)) + b"".join(struct.pack("<HH", *run) for run in runs)
    return _with_footer(body)


@pytest.mark.parametrize("name", _MAPS)
def test_the_runs_fill_the_bitmap_the_palette_describes(name: str) -> None:
    palette = parse_palette(load_binary_fixture(f"{name}.rid"))
    runs = parse_runs(load_binary_fixture(f"{name}.bkd"))
    pixels = palette.width * palette.height

    assert (np.diff(np.array(runs.starts)) > 0).all()
    assert runs.starts[0] == 0 and runs.starts[-1] < pixels
    assert 0 < sum(pixel_counts(runs, palette)) <= pixels


def test_most_npcs_stand_in_the_region_the_map_shows() -> None:
    palette = parse_palette(load_binary_fixture("regionmap_new.bmp.rid"))
    runs = parse_runs(load_binary_fixture("regionmap_new.bmp.bkd"))
    spawns = parse_regionclientdata(load_binary_fixture("regionclientdata_en_.xml"))
    x = np.array([spawn["x"] for spawn in spawns]) / _SECTOR
    z = np.array([spawn["z"] for spawn in spawns]) / _SECTOR
    columns = np.clip((x - _WEST) * palette.width / _SECTORS_X, 0, palette.width - 1).astype(np.int64)
    rows = np.clip((_NORTH - z) * palette.height / _SECTORS_Z, 0, palette.height - 1).astype(np.int64)
    found = np.searchsorted(np.array(runs.starts), rows * palette.width + columns, side="right") - 1
    keys = np.array(palette.region_keys)[np.array(runs.palette_indexes)[found]]

    assert (keys == [spawn["region_key"] for spawn in spawns]).mean() > 0.9


def test_a_region_map_takes_its_colors_from_regioninfo() -> None:
    palette = parse_palette(load_binary_fixture("regionmap_new.bmp.rid"))
    colors = region_colors(load_binary_fixture("regioninfo.bss"))

    assert set(palette.region_keys) <= set(colors)


def test_the_image_and_the_palette_table_render_from_the_client_files() -> None:
    companions = {name: load_binary_fixture(name) for name in (*_FIXTURES, "regioninfo.bss")}
    image = MapImageHandler().render(companions["siegemap.bmp.bkd"], _entry("siegemap.bmp.bkd"), companions)
    records = MapPaletteHandler().read_records(companions["siegemap.bmp.rid"], {
        "siegemap.bmp.bkd": companions["siegemap.bmp.bkd"]
    })

    assert "data:image/png;base64," in image
    assert all(record["color_hex"] and record["pixel_count"] for record in records)


def test_each_run_reaches_to_the_next_one_across_lists() -> None:
    # 512 x 128 pixels fill one list, so the second one is empty, as in greatseamap.bmp.
    palette = parse_palette(_palette_file([0x112233, 0xAABBCC], 512, 128))
    runs = parse_runs(_runs_file([[(0, 1), (512, 0), (1024, 0xFFFF)], []]))

    assert pixel_counts(runs, palette) == [512, 512]
    rows = list(painted_rows(runs, palette, 1, [b"a", b"b"], b"-"))
    assert [row[:1] for row in rows[:4]] == [b"b", b"a", b"-", b"-"]
    assert len(rows) == 128 and {len(row) for row in rows} == {512}


@pytest.mark.parametrize("step", [1, 2, 3, 4])
def test_a_smaller_image_holds_every_step_th_pixel(step: int) -> None:
    palette = parse_palette(_palette_file([1, 2, 3], 7, 5))
    runs = parse_runs(_runs_file([[(0, 0), (3, 1), (5, 2), (12, 0), (26, 1)]]))
    full = list(painted_rows(runs, palette, 1, [b"a", b"b", b"c"], b"-"))

    assert b"".join(full) == b"aaabb" + b"c" * 7 + b"a" * 14 + b"b" * 9
    assert list(painted_rows(runs, palette, step, [b"a", b"b", b"c"], b"-")) == [row[::step] for row in full[::step]]


def test_the_pixels_are_red_green_blue_and_clear_without_a_palette_entry() -> None:
    palette = parse_palette(_palette_file([0x112233], 2, 2))
    rows = map_rows(_runs_file([[(0, 0), (3, 0xFFFF)]]), palette, {}, step=1)

    assert rows == [bytes.fromhex("112233ff112233ff"), bytes.fromhex("112233ff00000000")]


def test_the_png_reads_back_as_the_same_pixels() -> None:
    image_module = pytest.importorskip("PIL.Image")
    rows = [bytes(range(12)), bytes(range(12, 24))]

    with image_module.open(io.BytesIO(png_bytes(rows))) as image:
        assert (image.size, image.mode, image.tobytes()) == ((3, 2), "RGBA", b"".join(rows))


@pytest.mark.parametrize("data", [
    b"", b"PABR", b"X" * 40,
    _with_footer(b"PABR" + struct.pack("<I", 1)),
    _runs_file([[(5, 0)]]),
    _runs_file([[(0, 0)]])[:-1],
])
def test_a_broken_runs_file_raises(data: bytes) -> None:
    with pytest.raises(ValueError):
        parse_runs(data)


def test_a_palette_of_a_wrong_size_raises() -> None:
    with pytest.raises(ValueError):
        parse_palette(_with_footer(_palette_file([1, 2], 2, 2)[:-13]))


def test_a_map_without_its_palette_says_so() -> None:
    html = MapImageHandler().render(_runs_file([[(0, 0)]]), _entry("x.bmp.bkd"), {})

    assert "x.bmp.rid" in html and 'class="error"' in html
