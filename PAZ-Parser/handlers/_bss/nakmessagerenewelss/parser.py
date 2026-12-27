"""`nakmessagerenewelss.bss`: the look of every screen-wide message (NAK) of `Panel_NakMessage_Renewel`.

    u32 count | count x row
    row: u8[7] is_exist flags | u32 nak_message_type | u16 | f32 ani_time
         | u8[5] | u32 | u32 contents_group_hash
         | background main_bg | background sub_bg
         | text main_text | text sub_text | text sub_text2 | text sub_text3
         | u32 count x effect | u32 count x sound | icon tail (28 bytes)
    background: str8 texture_id | u8 use_grid | f32[4] x 4 grid | f32 span_y | f32[2] size
    text: str16 text_kr | str8 font | str8 color | u8 send_chat | f32 span_x | f32 span_y
    effect: str8 effect_name | u8 loop | i16 pos_x | i16 pos_y
    sound: u16 audio_index | u16 audio_index_b | u8 console_play

That is Layout 4 (client 3402 on). Layout 3 (clients 3381 to 3396) has no
`sub_text2` and `sub_text3`, none of their flags and no `span_x`. Layout 2
(clients 2987 to 3373) also lacks `unknown_13`. Layout 1 (clients 2970 to 2978)
also has no grid in a background and only `icon_span_y` in the icon tail. A field
its layout does not have is None. The files of clients 2923 to 2959 have no rows,
so every layout reads them. Layouts in
docs/file-formats/bss/nakmessagerenewelss_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from functools import partial

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records, read_counted_structs
from _common.record_reader import RecordReader


FILE_NAME = "nakmessagerenewelss.bss"

# The seven presence flags at the row start, in file order.
EXIST_FIELDS = (
    "is_exist_sub_bg",
    "is_exist_sub_text",
    "is_exist_sub_text2",
    "is_exist_sub_text3",
    "is_exist_effect_bg",
    "is_exist_sound_list",
    "is_exist_icon",
)
TEXT_FIELDS = ("main_text", "sub_text", "sub_text2", "sub_text3")
# The fields up to the backgrounds, with their struct codes.
_HEAD_CODES = {
    **dict.fromkeys(EXIST_FIELDS, "B"),
    "nak_message_type": "I",
    "unknown_0b": "H",
    "ani_time": "f",
    "unknown_11": "B",
    "unknown_12": "B",
    "unknown_13": "B",
    "unknown_14": "B",
    "unknown_15": "B",
    "unknown_16": "I",
    "contents_group_hash": "I",
}
_EXTRA_TEXT_FLAGS = ("is_exist_sub_text2", "is_exist_sub_text3")
_GRID_FIELDS = ("grid_pos_x", "grid_pos_y", "grid_uv_x", "grid_uv_y")
_GRID = struct.Struct("<4f")
_BG_TAIL = struct.Struct("<f2f")
_U8 = struct.Struct("<B")
_U32 = struct.Struct("<I")
_F32 = struct.Struct("<f")
_EFFECT_TAIL = struct.Struct("<Bhh")
_SOUND = struct.Struct("<HHB")
_SOUND_FIELDS = ("audio_index", "audio_index_b", "console_play")
_ICON_SIZES = struct.Struct("<8s2f2f")


@dataclass(frozen=True)
class NakLayout:
    """One documented row. `number` is its Layout N in the doc."""

    number: int
    # The fields of _HEAD_CODES the row does not have.
    missing_head: tuple[str, ...]
    # The text lines of the row, the first of TEXT_FIELDS.
    text_count: int
    has_span_x: bool
    # use_grid and the four grid lists of a background.
    has_grid: bool
    # The fields after icon_span_y.
    has_icon_sizes: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


_NO_UNKNOWN_13 = (*_EXTRA_TEXT_FLAGS, "unknown_13")
# Newest first.
LAYOUTS = (
    NakLayout(4, (), 4, True, True, True, (ClientRange(2923, 2959), ClientRange(3402))),
    NakLayout(3, _EXTRA_TEXT_FLAGS, 2, False, True, True, (ClientRange(3381, 3396),)),
    NakLayout(2, _NO_UNKNOWN_13, 2, False, True, True, (ClientRange(2987, 3373),)),
    NakLayout(1, _NO_UNKNOWN_13, 2, False, False, False, (ClientRange(2970, 2978),)),
)


def _read_head(reader: RecordReader, layout: NakLayout) -> dict:
    fields = [field for field in _HEAD_CODES if field not in layout.missing_head]
    values = reader.unpack(struct.Struct("<" + "".join(_HEAD_CODES[field] for field in fields)))
    head = dict(zip(fields, values, strict=True))
    return {
        **dict.fromkeys(_HEAD_CODES),
        **{field: bool(value) if field in EXIST_FIELDS else value for field, value in head.items()},
    }


def _read_grid(reader: RecordReader, layout: NakLayout) -> dict:
    if not layout.has_grid:
        return {"use_grid": None, **dict.fromkeys(_GRID_FIELDS)}
    (use_grid,) = reader.unpack(_U8)
    return {"use_grid": bool(use_grid), **{field: list(reader.unpack(_GRID)) for field in _GRID_FIELDS}}


def _read_background(reader: RecordReader, layout: NakLayout) -> dict:
    texture_id = reader.text(wide=False)
    grid = _read_grid(reader, layout)
    span_y, size_x, size_y = reader.unpack(_BG_TAIL)
    return {
        "texture_id": texture_id,
        **grid,
        "span_y": span_y,
        "size": [size_x, size_y],
    }


def _read_text(reader: RecordReader, layout: NakLayout) -> dict:
    text_kr = reader.text(wide=True)
    font = reader.text(wide=False)
    color = reader.text(wide=False)
    (send_chat,) = reader.unpack(_U8)
    span_x = reader.unpack(_F32)[0] if layout.has_span_x else None
    (span_y,) = reader.unpack(_F32)
    return {
        "text_kr": text_kr,
        "font": font,
        "color": color,
        "send_chat": bool(send_chat),
        "span_x": span_x,
        "span_y": span_y,
    }


def _read_effects(reader: RecordReader) -> list[dict]:
    (count,) = reader.unpack(_U32)
    effects = []
    for _ in range(count):
        effect_name = reader.text(wide=False)
        loop, pos_x, pos_y = reader.unpack(_EFFECT_TAIL)
        effects.append({"effect_name": effect_name, "loop": bool(loop), "pos_x": pos_x, "pos_y": pos_y})
    return effects


def _read_icon_tail(reader: RecordReader, layout: NakLayout) -> dict:
    (icon_span_y,) = reader.unpack(_F32)
    if not layout.has_icon_sizes:
        return {
            "icon_span_y": icon_span_y,
            "unknown_sounds_04": None,
            "unknown_sounds_0c": None,
            "unknown_sounds_14": None,
        }
    unknown_sounds_04, *sizes = reader.unpack(_ICON_SIZES)
    return {
        "icon_span_y": icon_span_y,
        "unknown_sounds_04": unknown_sounds_04.hex(),
        "unknown_sounds_0c": sizes[0:2],
        "unknown_sounds_14": sizes[2:4],
    }


def _read_row(reader: RecordReader, layout: NakLayout) -> dict:
    # The dict reads its values in file order.
    return {
        **_read_head(reader, layout),
        "main_bg": _read_background(reader, layout),
        "sub_bg": _read_background(reader, layout),
        **dict.fromkeys(TEXT_FIELDS),
        **{field: _read_text(reader, layout) for field in TEXT_FIELDS[: layout.text_count]},
        "effects": _read_effects(reader),
        "sounds": [
            {**sound, "console_play": bool(sound["console_play"])}
            for sound in read_counted_structs(reader, _SOUND, _SOUND_FIELDS, "sound list")
        ],
        **_read_icon_tail(reader, layout),
    }


def parse_nakmessagerenewelss_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout, in client order, that fits.

    Raises ValueError when under every layout a row runs past the file or the rows end early.
    """
    return parse_with_layouts(
        LAYOUTS, FILE_NAME, lambda layout: read_counted_records(data, partial(_read_row, layout=layout), FILE_NAME)
    )
