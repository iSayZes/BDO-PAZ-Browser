"""The three documented `regioninfo.bss` record layouts.

Field offsets in `parser.py` are Layout 2 (clients 2978 to 3537) offsets, which name
the unconfirmed fields. A layout maps each of them to where it sits in its own
head or tail, through `Span`s. Layout 1 (clients 1762 to 1838) has no
`unknown_16`, stores 152 more head bytes (the music slots) before `warehouse_npc_key`,
a counted list of region keys at tail `+0x31` and two more tail fields before
`is_pve_arena_zone`, and ends its tail after `siege_freecam_position`.
Layout 3 (client 3561 on) stores the seven character keys as u32 and adds one
more NPC (`unknown_layout_3_cb`, `unknown_layout_3_cf`) after the stable keeper. Full layouts in docs/file-formats/bss/regioninfo_bss.md.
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
    i64: tuple[int, ...] = ()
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
    # Layout 1 stores a u64-counted list of u16 region keys at tail +0x31, and the music slots in its head.
    has_tail_list: bool = False
    # The town NPC keys and the guild wharf manager key are u32.
    has_u32_npc_keys: bool = False
    # Unconfirmed fields only this layout has, by their offset in its own head.
    head_extras: UnknownFields = UnknownFields()
    # Before their offset in the record key, so they stay apart from the Layout 2 offsets of the other fields.
    head_extras_prefix: str = "unknown_"
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Tail offset of the Layout 1 list count, and where the list starts.
TAIL_LIST_COUNT = 0x31
TAIL_LIST = 0x39

_LAYOUT_2_HEAD_SIZE = 0xD2
_LAYOUT_2_TAIL_SIZE = 0xAB
# Layout 1 head: no unknown_16, then the music slots before warehouse_npc_key:
# bank_no_environment, a bank and a track number per slot, unknown_14c and 3 bytes of padding.
_UNKNOWN_16 = 0x16
_WAREHOUSE_NPC_KEY = 0xB9
# The BankNo_* and MusicIdx_* columns of Region_Table, in file order.
MUSIC_SLOTS: tuple[str, ...] = (
    "NormaiDay", "NormaiNight", "CombatLv1", "CombatLv2", "CombatNightLv1", "CombatNightLv2",
    "CombatBoss", "CombatHpLow", "Riding", "Racing", "VillageSiege", "Siegewarfare",
    "GuildTeamBattle", "BattleRoyale", "BattleRoyaleLobby", "BattleRoyaleLostRegion",
    "NationSiegeStart", "Undersea",
)
# Where they start in the Layout 1 head.
MUSIC = _WAREHOUSE_NPC_KEY - 1
_MUSIC_BYTES = 4 * (2 + 2 * len(MUSIC_SLOTS))
# Layout 1 tail: a u8 and an f32 more before is_pve_arena_zone, nothing from unknown_tail_86 on.
_IS_PVE_ARENA_ZONE = 0x45
_UNKNOWN_TAIL_86 = 0x86
_AFTER_LIST_EXTRA_BYTES = 5

# Layout 3 head: each NPC key is 2 bytes wider, and a u32 key with its u16
# sits between stable_npc_dialog_index and wharf_npc_key.
_NEW_NPC_KEY = 0xCB
_NEW_NPC_AFTER_KEY = 0xCF
_LAYOUT_3_HEAD_SPANS = (
    Span(0, 0xBB),
    Span(0xBB, 0xBF, 2),
    Span(0xBF, 0xC3, 4),
    Span(0xC3, 0xC5, 6),
    Span(0xC5, 0xC7, 12),
    Span(0xC7, 0xCB, 14),
    Span(0xCB, 0xCF, 16),
    Span(0xCF, _LAYOUT_2_HEAD_SIZE, 18),
)

# Newest first.
LAYOUTS = (
    RegionLayout(
        3,
        _LAYOUT_2_HEAD_SIZE + 18,
        _LAYOUT_3_HEAD_SPANS,
        _LAYOUT_2_TAIL_SIZE + 2,
        (Span(0, _LAYOUT_2_TAIL_SIZE),),
        has_u32_npc_keys=True,
        head_extras=UnknownFields(u16=(_NEW_NPC_AFTER_KEY,), u32=(_NEW_NPC_KEY,)),
        head_extras_prefix="unknown_layout_3_",
        clients=(ClientRange(3561),),
    ),
    RegionLayout(
        2,
        _LAYOUT_2_HEAD_SIZE,
        (Span(0, _LAYOUT_2_HEAD_SIZE),),
        _LAYOUT_2_TAIL_SIZE,
        (Span(0, _LAYOUT_2_TAIL_SIZE),),
        clients=(ClientRange(2978, 3537),),
    ),
    RegionLayout(
        1,
        _LAYOUT_2_HEAD_SIZE - 1 + _MUSIC_BYTES,
        (
            Span(0, _UNKNOWN_16),
            Span(_UNKNOWN_16 + 1, _WAREHOUSE_NPC_KEY, -1),
            Span(_WAREHOUSE_NPC_KEY, _LAYOUT_2_HEAD_SIZE, _MUSIC_BYTES - 1),
        ),
        _UNKNOWN_TAIL_86 + _AFTER_LIST_EXTRA_BYTES,
        (
            Span(0, TAIL_LIST_COUNT),
            Span(TAIL_LIST, _IS_PVE_ARENA_ZONE),
            Span(_IS_PVE_ARENA_ZONE, _UNKNOWN_TAIL_86, _AFTER_LIST_EXTRA_BYTES),
        ),
        has_tail_list=True,
        clients=(ClientRange(1762, 1838),),
    ),
)


def moved(spans: tuple[Span, ...], offset: int) -> int | None:
    """Where the Layout 2 `offset` sits under `spans`, or None when the layout lacks it."""
    for span in spans:
        if span.first <= offset < span.end:
            return offset + span.shift
    return None
