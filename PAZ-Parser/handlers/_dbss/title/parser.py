"""`title.dbss` records, located through `titleoffset.dbss`.

Each offset row points at a record's `contents_group_count`, and the record
reads straight from its counts:

    u32 contents_group_count | u32[contents_group_count] contents_group_hashes
    | u32 title_id | str16 title_text_kr | str16 requirement_text_kr
    | u32 title_type | u32 category_id | u32 parameter_1 | u32 parameter_2
    | u32 parameter_3 | u32 need_key | u32 need_count | i64 acquired_expiration_date
    | i64 apply_expiration_date | str8 effect_name | str8 color_argb
    | u32 color_value | u32 unknown_after_color_value | u64 authority_pointer

`str16` / `str8` are a u64 count, then UTF-16LE / ASCII text. The count of
`title_text_kr` is the title's length. Earlier readings took it for a style
value. Layout 1 (clients 1230 to 1690) has no `authority_pointer`. Layouts in
docs/file-formats/dbss/title_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.prefixed_string import read_prefixed_at
from .model import TitleRecord

FILE_NAME = "title.dbss"
_GROUP_HASHES = 4
_U32_SIZE = 4
# From the end of requirement_text_kr: title_type, category_id, parameter_1 to
# parameter_3, need_key, need_count.
_CONDITION = struct.Struct("<7I")
_EXPIRATION_DATES = 0x1C
# acquired_expiration_date, apply_expiration_date
_EXPIRATION_DATE_PAIR = struct.Struct("<qq")
_EFFECT_NAME = 0x2C
# Styled titles ("MASTER ...") colour their own name with PAColor tags.
_PA_TAG = "<PA"


@dataclass(frozen=True)
class TitleLayout:
    """One documented record. `number` is its Layout N in the doc."""

    number: int
    # Bytes after `color_value`, which end the record.
    end_size: int
    # The doc's Versions table. The ranges only order the tries.
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    TitleLayout(2, 12, (ClientRange(1698),)),
    TitleLayout(1, 4, (ClientRange(1230, 1690),)),
)


def _color_fields(color_argb: str) -> tuple[str, str]:
    """`0xAARRGGBB` and `#RRGGBB` for a stored colour, or two empty strings."""
    if not color_argb:
        return "", ""
    argb = color_argb.upper()
    return f"0x{argb}", f"#{argb[2:]}"


def parse_title_record(block: bytes, title_id: int, layout: TitleLayout) -> TitleRecord:
    """Read one record; `block` is exactly the bytes the offset row covers.

    Raises ValueError when the record does not repeat `title_id` or its
    fields do not end exactly at the end of the block.
    """
    end = len(block)
    contents_group_count = u32(block, 0)
    title_id_at = _GROUP_HASHES + contents_group_count * _U32_SIZE
    if title_id_at + _U32_SIZE > end or u32(block, title_id_at) != title_id:
        raise ValueError(f"title {title_id} record does not repeat its own ID")

    title_text_kr, pos = read_prefixed_at(block, title_id_at + _U32_SIZE, end, wide=True)
    requirement_text_kr, tail = read_prefixed_at(block, pos, end, wide=True)
    if tail + _EFFECT_NAME > end:
        raise ValueError(f"title {title_id} ends inside its tail")
    effect_name, pos = read_prefixed_at(block, tail + _EFFECT_NAME, end, wide=False)
    color_argb, pos = read_prefixed_at(block, pos, end, wide=False)
    fields_end = pos + _U32_SIZE + layout.end_size
    if fields_end != end:
        raise ValueError(f"title {title_id} record is {end} bytes, its fields end at {fields_end}")

    acquired_expiration_date, apply_expiration_date = _EXPIRATION_DATE_PAIR.unpack_from(block, tail + _EXPIRATION_DATES)
    title_type, category_id, parameter_1, parameter_2, parameter_3, need_key, need_count = _CONDITION.unpack_from(
        block, tail
    )
    title_color_argb, title_color_css = _color_fields(color_argb)
    return TitleRecord(
        contents_group_count=contents_group_count,
        contents_group_hashes=[u32(block, _GROUP_HASHES + index * _U32_SIZE) for index in range(contents_group_count)],
        title_id=title_id,
        title_text_kr=title_text_kr,
        requirement_text_kr=requirement_text_kr,
        is_styled_title=title_text_kr.startswith(_PA_TAG),
        title_type=title_type,
        category_id=category_id,
        parameter_1=parameter_1,
        parameter_2=parameter_2,
        parameter_3=parameter_3,
        need_key=need_key,
        need_count=need_count,
        acquired_expiration_date=acquired_expiration_date,
        apply_expiration_date=apply_expiration_date,
        title_color_argb=title_color_argb,
        title_color_css=title_color_css,
        title_effect_name=effect_name,
    )


def extract_title_records(
    data: bytes,
    offset_map: dict[int, tuple[int, int]],
) -> list[TitleRecord]:
    """Every record the offset table points at, in title ID order.

    Read with the first layout, in client order, that fits every record.
    Raises ValueError on a block that runs past the file, or, naming where
    each layout broke, when no layout reads every block to its size.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _records(data, offset_map, layout))


def _records(
    data: bytes,
    offset_map: dict[int, tuple[int, int]],
    layout: TitleLayout,
) -> list[TitleRecord]:
    records: list[TitleRecord] = []
    for title_id, (offset, size) in sorted(offset_map.items()):
        if offset + size > len(data):
            raise ValueError(f"title {title_id} block runs past the end of title.dbss")
        records.append(parse_title_record(data[offset:offset + size], title_id, layout))
    return records
