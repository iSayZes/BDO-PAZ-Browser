"""The documented row shapes of `instancefieldrank.bss`, one `RankLayout` per Layout N.

A row is a run of fixed fields. Each layout names its fields in file order
with their `struct` formats, and a field a layout lacks is None on its
records. Full layouts in docs/file-formats/bss/instancefieldrank_bss.md.
"""

from __future__ import annotations

from dataclasses import dataclass, replace

from _common.client_versions import ClientRange


# (field name, struct format) in file order.
Fields = tuple[tuple[str, str], ...]

_RIVAL_TIER_GAP: Fields = (("rival_tier_gap_cannot_promotion", "B"),)
_TOURNAMENT_KILL: Fields = (("tournament_kill_point", "I"),)
_TOURNAMENT_POINTS: Fields = (("tournament_win_point", "i"), ("restore_bonus_point", "i"))
_CHAMPION_POINT: Fields = (("champion_point", "i"),)
_RIVAL_WIN: Fields = (("rival_win_point", "i"),)
_RIVAL_KILL: Fields = (("rival_direct_kill_point", "i"),)
_PROFILE_FRAME: Fields = (("profile_frame_index", "H"),)

# The string-table indexes of a tier. Layouts 2 and 3 have no name and no middle icon.
_TIER_NAME: tuple[str, ...] = ("tier_name",)
_TIER_IMAGES: tuple[str, ...] = (
    "tier_icon_path",
    "tier_bg_path",
    "tier_effect_path",
    "tier_effect_bg_path",
    "upgrade_tier_effect_path",
    "upgrade_tier_effect_bg_path",
    "small_icon",
)
_MIDDLE_ICON: tuple[str, ...] = ("mid_icon",)


@dataclass(frozen=True)
class RankLayout:
    """One documented shape. `number` is its Layout N in the doc."""

    number: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]
    tier_params: int = 0
    session_params: int = 0
    mode_tail: Fields = ()
    point_tail: Fields = ()
    check_tail: Fields = ()
    tier_tail: Fields = ()
    tier_strings: tuple[str, ...] = ()
    # Layout 1 is a PABR file with no values between the magic and the string table.
    has_values: bool = True


_LAYOUT_11 = RankLayout(
    11,
    (ClientRange(1743, 2919),),
    tier_params=12,
    session_params=19,
    mode_tail=_RIVAL_TIER_GAP + _TOURNAMENT_KILL,
    point_tail=_TOURNAMENT_POINTS + _CHAMPION_POINT,
    check_tail=_RIVAL_WIN + _RIVAL_KILL,
    tier_tail=_PROFILE_FRAME,
    tier_strings=_TIER_NAME + _TIER_IMAGES + _MIDDLE_ICON,
)
_LAYOUT_10 = replace(_LAYOUT_11, number=10, clients=(ClientRange(1685, 1737),), tier_tail=())
_LAYOUT_9 = replace(_LAYOUT_10, number=9, clients=(ClientRange(1636, 1680),), tier_params=11, session_params=18)
_LAYOUT_8 = replace(_LAYOUT_9, number=8, clients=(ClientRange(1554, 1628),), tier_params=9)
_LAYOUT_7 = replace(_LAYOUT_8, number=7, clients=(ClientRange(1474, 1547),), tier_params=5)
_LAYOUT_6 = replace(_LAYOUT_7, number=6, clients=(ClientRange(1453, 1466),), point_tail=_TOURNAMENT_POINTS)
_LAYOUT_5 = replace(_LAYOUT_6, number=5, clients=(ClientRange(1421, 1450),), tier_params=2, session_params=17)
_LAYOUT_4 = replace(
    _LAYOUT_5,
    number=4,
    clients=(ClientRange(1405, 1417),),
    session_params=13,
    mode_tail=_RIVAL_TIER_GAP,
    point_tail=(),
)
_LAYOUT_3 = replace(
    _LAYOUT_4,
    number=3,
    clients=(ClientRange(1401, 1401),),
    mode_tail=(),
    check_tail=_RIVAL_WIN,
    tier_strings=_TIER_IMAGES,
)
_LAYOUT_2 = replace(_LAYOUT_3, number=2, clients=(ClientRange(1390, 1396),), check_tail=())
_LAYOUT_1 = RankLayout(1, (ClientRange(1381, 1386),), has_values=False)

# Newest first.
LAYOUTS: tuple[RankLayout, ...] = (
    _LAYOUT_11,
    _LAYOUT_10,
    _LAYOUT_9,
    _LAYOUT_8,
    _LAYOUT_7,
    _LAYOUT_6,
    _LAYOUT_5,
    _LAYOUT_4,
    _LAYOUT_3,
    _LAYOUT_2,
    _LAYOUT_1,
)
