"""The guard types of an action as text, such as `Invincible (14-30)`.

Clients 2513 and later list them with the clip frames each one holds for.
Older clients have one byte for the whole action (Layouts 1 to 28 of
docs/file-formats/other/actionchart_paac.md).
"""

from __future__ import annotations

from collections.abc import Mapping

_NO_GUARD = 0
# An item that holds to the end of the action ends at the largest i64, or 2^63 as an f32.
_OPEN_END = 2**62


def _frames(item: Mapping[str, float]) -> str:
    start, end = item["start_frame"], item["end_frame"]
    if end >= _OPEN_END:
        return f" ({start:g}+)" if start > 0 else ""
    return f" ({start:g}-{end:g})"


def guard_texts(record: Mapping, names: Mapping[str, str]) -> list[str]:
    """One text per guard of the action. A guard for the whole action has no frames."""

    def name(guard_type: int) -> str:
        return names.get(str(guard_type), str(guard_type))

    if "guard_items" in record:
        items = [item for item in record["guard_items"] if item["guard_type"] != _NO_GUARD]
        return [f"{name(item['guard_type'])}{_frames(item)}" for item in items]
    guard_type = record.get("guard_type", _NO_GUARD)
    return [name(guard_type)] if guard_type != _NO_GUARD else []
