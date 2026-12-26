"""The three documented layouts of petaction.dbss read back from a small built file."""

from __future__ import annotations

import struct

import pytest

from .parser import LAYOUTS, ActionLayout, parse_petaction_records


_ICON = "New_Icon/08_Servant_Skill/02_Pet/Action_4_Jump.dds"
# The names the PetAction_Table sheet has for action 4, which the shipped files leave out.
_ACTION = "Run"
_DESC = "점프"


def _str16(text: str) -> bytes:
    return struct.pack("<Q", len(text)) + text.encode("utf-16-le")


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout {layout.number}")
@pytest.mark.parametrize(("action", "desc"), [("", ""), (_ACTION, _DESC)], ids=["empty texts", "filled texts"])
def test_every_layout_is_read_back(layout: ActionLayout, action: str, desc: str) -> None:
    record = (
        struct.pack("<IQ", 4, len(action))
        + action.encode("ascii")
        + struct.pack("<I", 0xDEBA1DCD)
        + _str16("점프")
        + _str16(_ICON)
        + _str16(desc)
        + (bytes(4) if layout.has_tail else b"")
    )
    header = struct.pack("<I", 1) if layout.has_count else b""
    offsets = struct.pack("<IIII", 1, 4, len(header), len(record))

    (parsed,) = parse_petaction_records(header + record, offsets)

    assert (parsed["action_id"], parsed["name_kr"], parsed["icon_path"]) == (4, "점프", _ICON)
    assert (parsed["action"], parsed["desc_kr"]) == (action, desc)
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_petaction_records(header + record + b"\x00", offsets)
