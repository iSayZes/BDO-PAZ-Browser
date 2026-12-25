"""The width of a character key: a u16 up to client 3537, a u32 from client 3561 on.

A table that changed in nothing else has two layouts, which `character_key_layouts`
gives. Its reader builds the row from `KeyLayout.code`:

    LAYOUTS = character_key_layouts(2, first_client=1239)
    rows = parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _rows(data, struct.Struct(f"<H{layout.code}")))
"""

from __future__ import annotations

from dataclasses import dataclass

from _common.client_versions import ClientRange

# The first test client with the u32 key, and the last one before it.
WIDE_KEY_CLIENT = 3561
LAST_NARROW_KEY_CLIENT = 3537
# A u32 key at or over this is two narrow fields read as one. The keys of client 3561 are all under 65,536.
CHARACTER_KEY_LIMIT = 0x100000


@dataclass(frozen=True)
class KeyLayout:
    """One documented row. `number` is its Layout N in the doc, `code` the `struct` code of its character keys."""

    number: int
    code: str
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


def character_key_layouts(newest: int, first_client: int) -> tuple[KeyLayout, KeyLayout]:
    """Layout `newest` with u32 keys, and the one before it with u16 keys, which `first_client` is the first to have."""
    return (
        KeyLayout(newest, "I", (ClientRange(WIDE_KEY_CLIENT),)),
        KeyLayout(newest - 1, "H", (ClientRange(first_client, LAST_NARROW_KEY_CLIENT),)),
    )
