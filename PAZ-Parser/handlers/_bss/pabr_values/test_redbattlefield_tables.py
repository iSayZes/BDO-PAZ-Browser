"""Checks of the older layouts in `redbattlefield_tables.py`, from files built here."""

from __future__ import annotations

import struct

import pytest

from bdo_preview import set_handler_client
from tests.table_builders import file_html, file_records, pabr_file

from .redbattlefield_tables import RED_BATTLEFIELD


_NAME = RED_BATTLEFIELD.file_name
_WIN = struct.pack("<IIQIQ", 2, 767689, 25, 61, 1)
_LOSE = struct.pack("<IIQIQ", 2, 767689, 10, 62, 1)
_REWARDS = {"win_reward_items": [[767689, 25], [61, 1]], "lose_reward_items": [[767689, 10], [62, 1]]}

# The settings every layout has: +0x04 to +0x10, then +0x12 to +0x36.
_START = struct.pack("<IQH", 300, 120, 1)
_LIMITS = struct.pack("<H3fHI3fIQ", 426, 200, 180, 580, 16, 100, 999, 999, 999, 20, 60)
_TWO_KEYS = struct.pack("<HH", 1623, 1)

# (layout, client, the values after unknown_36, by field).
_LAYOUTS: list[tuple[int, int, list[tuple[str, str, int]]]] = [
    (1, 2803, []),
    (2, 2811, [("46", "Q", 300), ("4e", "I", 1), ("56", "I", 2)]),
    (
        3,
        2819,
        [("3e", "Q", 30), ("46", "Q", 300), ("4e", "I", 1), ("56", "I", 2), ("5a", "I", 20), ("5e", "I", 16), ("62", "Q", 300)],
    ),
]
_LAYOUTS.append((4, 2844, _LAYOUTS[-1][2]))
_LAYOUTS.append((5, 2849, [*_LAYOUTS[-1][2], ("6a", "Q", 900)]))
_LAYOUTS.append((6, 3235, [*_LAYOUTS[-1][2][:3], ("52", "I", 3), *_LAYOUTS[-1][2][3:]]))
_LAYOUTS.append((7, 3242, [*_LAYOUTS[-1][2], ("72", "I", 3), ("76", "I", 4), ("7a", "I", 1000), ("7e", "I", 1200)]))
_LAYOUTS.append((8, 3258, [*_LAYOUTS[-1][2], ("82", "I", 5)]))
_LAST_WITH_TWO_KEYS = 3


def _file(layout: int, settings: list[tuple[str, str, int]]) -> bytes:
    keys = _TWO_KEYS if layout <= _LAST_WITH_TWO_KEYS else b""
    values = b"".join(struct.pack("<" + fmt, value) for _, fmt, value in settings)
    return pabr_file(_START + keys + _LIMITS + values + _WIN + _LOSE)


@pytest.mark.parametrize("is_client_known", [True, False], ids=["client", "no client"])
@pytest.mark.parametrize(("layout", "client", "settings"), _LAYOUTS, ids=[f"layout {row[0]}" for row in _LAYOUTS])
def test_each_older_layout_reads_its_own_settings(
    layout: int, client: int, settings: list[tuple[str, str, int]], is_client_known: bool
) -> None:
    """Without a client too: Layout 2, 3 and 5 files also fill a newer layout, but for the u64 limit."""
    if is_client_known:
        set_handler_client(client)

    (record,) = file_records(_NAME, _file(layout, settings))

    after_36 = list(record)[list(record).index("unknown_36") + 1 :]
    assert {name: record[name] for name in after_36} == {
        **{f"unknown_{name}": value for name, _, value in settings},
        **_REWARDS,
    }
    assert (record["unknown_12"], record["unknown_36"]) == (426, 60)
    assert ("unknown_after_unknown_10" in record) == (layout <= _LAST_WITH_TWO_KEYS)
    # The banner text key, its text and the two textures came with Layout 9.
    assert file_html(_NAME, [record]).count(">-</td>") == 4


def test_every_older_layout_has_a_file() -> None:
    assert len(_LAYOUTS) == len(RED_BATTLEFIELD.older_layouts)
