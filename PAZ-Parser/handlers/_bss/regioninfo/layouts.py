"""The two documented `regioninfo.bss` record layouts.

Field offsets in `parser.py` are Layout 2 (client 2978 on) offsets, which name
the unconfirmed fields. A layout maps each of them to where it sits in its own
head or tail, through `Span`s. Layout 1 (clients 1762 to 1838) has no
`unknown_16`, stores 152 more head bytes (`unknown_b8`) before `unknown_b9`,
a counted list of region keys at tail `+0x31` and two more tail fields before
`unknown_tail_45`, and ends its tail after `unknown_tail_7a`.
Full layouts in docs/file-formats/bss/regioninfo_bss.md.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import NamedTuple

from _common.client_versions import ClientRange


@dataclass(frozen=True)
class Span:
    """Layout 2 offsets `first` up to `end` sit `shift` bytes later in a layout."""

    first: int
    end: int
    shift: int = 0


class UnknownFields(NamedTuple):
    """Offsets of unconfirmed fields in one block, grouped by type."""

    u8: tuple[int, ...] = ()
    u16: tuple[int, ...] = ()
    u32: tuple[int, ...] = ()
    f32: tuple[int, ...] = ()
    f32_arrays: dict[int, int] = {}
    u32_arrays: dict[int, int] = {}


@dataclass(frozen=True)
class RegionLayout:
    """One documented Region shape. `number` is its Layout N in the doc."""

    number: int
    head_size: int
    head_spans: tuple[Span, ...]
    # Fixed tail bytes; Layout 1 adds the tail list to them.
    tail_size: int
    tail_spans: tuple[Span, ...]
    # Layout 1 stores a u64-counted list of u16 region keys at tail +0x31.
    has_tail_list: bool = False
    # Unconfirmed fields only this layout has, by their offset in its own head.
    head_extras: UnknownFields = UnknownFields()
    # The same after the tail list, by their offset from the list end.
    after_list_extras: UnknownFields = UnknownFields()
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Tail offset of the Layout 1 list count, and where the list starts.
TAIL_LIST_COUNT = 0x31
TAIL_LIST = 0x39

_LAYOUT_2_HEAD_SIZE = 0xD2
_LAYOUT_2_TAIL_SIZE = 0xAB
# Layout 1 head: no unknown_16, then 38 u32 (unknown_b8) before unknown_b9.
_UNKNOWN_16 = 0x16
_UNKNOWN_B9 = 0xB9
_UNKNOWN_B8_COUNT = 38
_UNKNOWN_B8 = _UNKNOWN_B9 - 1
_B8_BYTES = 4 * _UNKNOWN_B8_COUNT
# Layout 1 tail: a u8 and an f32 more before unknown_tail_45, nothing from unknown_tail_86 on.
_UNKNOWN_TAIL_45 = 0x45
_UNKNOWN_TAIL_86 = 0x86
_AFTER_LIST_EXTRA_BYTES = 5
_AFTER_LIST_U8 = 0x0C
_AFTER_LIST_F32 = 0x0D

# Newest first.
LAYOUTS = (
    RegionLayout(
        2,
        _LAYOUT_2_HEAD_SIZE,
        (Span(0, _LAYOUT_2_HEAD_SIZE),),
        _LAYOUT_2_TAIL_SIZE,
        (Span(0, _LAYOUT_2_TAIL_SIZE),),
        clients=(ClientRange(2978),),
    ),
    RegionLayout(
        1,
        _LAYOUT_2_HEAD_SIZE - 1 + _B8_BYTES,
        (
            Span(0, _UNKNOWN_16),
            Span(_UNKNOWN_16 + 1, _UNKNOWN_B9, -1),
            Span(_UNKNOWN_B9, _LAYOUT_2_HEAD_SIZE, _B8_BYTES - 1),
        ),
        _UNKNOWN_TAIL_86 + _AFTER_LIST_EXTRA_BYTES,
        (
            Span(0, TAIL_LIST_COUNT),
            Span(TAIL_LIST, _UNKNOWN_TAIL_45),
            Span(_UNKNOWN_TAIL_45, _UNKNOWN_TAIL_86, _AFTER_LIST_EXTRA_BYTES),
        ),
        has_tail_list=True,
        head_extras=UnknownFields(u32_arrays={_UNKNOWN_B8: _UNKNOWN_B8_COUNT}),
        after_list_extras=UnknownFields(u8=(_AFTER_LIST_U8,), f32=(_AFTER_LIST_F32,)),
        clients=(ClientRange(1762, 1838),),
    ),
)


def moved(spans: tuple[Span, ...], offset: int) -> int | None:
    """Where the Layout 2 `offset` sits under `spans`, or None when the layout lacks it."""
    for span in spans:
        if span.first <= offset < span.end:
            return offset + span.shift
    return None
