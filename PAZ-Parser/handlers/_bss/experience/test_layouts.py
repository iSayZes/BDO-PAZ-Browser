"""Layout 1 read back from small built files."""

from __future__ import annotations

import struct

import pytest

from .parser import parse_experience_records


_HEAD_SIZE = 0x1C
_BODY_SIZE = 270
_COUNT = struct.Struct("<I")


def _record(class_type: int, level: int, ap_bonus: float = 0.0) -> bytes:
    """A 298-byte Layout 1 record. Byte 1 holds 0x7C, as on client 1784."""
    head = struct.pack("<BBHI", class_type, 0x7C, 0, level) + bytes(_HEAD_SIZE - 8)
    body = bytearray(_BODY_SIZE)
    struct.pack_into("<fI", body, 0x04, 1.0, 1)  # max_hp, max_mp
    struct.pack_into("<I", body, 0x3E, 5)  # max_drop_item_luck
    struct.pack_into("<3I", body, 0x72, 5, 5, 5)  # max_varied_speed
    struct.pack_into("<f", body, 0x82, ap_bonus)
    struct.pack_into("<I", body, 0xD2, 1_000_000)  # unknown_d2
    return head + bytes(body)


def _group(class_type: int, levels: int) -> bytes:
    return _COUNT.pack(levels) + b"".join(_record(class_type, level, float(level >= 1)) for level in range(levels))


def _file(*groups: bytes, zero_run: int = 0) -> bytes:
    """PABR, the class groups, `zero_run` zero bytes and an empty string table."""
    body = b"PABR" + b"".join(groups) + bytes(zero_run)
    return body + _COUNT.pack(0) + _COUNT.pack(len(body)) + bytes(4)


@pytest.mark.parametrize("zero_run", [0, 200])
def test_layout_1_groups_skip_class_types_and_end_at_the_zero_run(zero_run: int) -> None:
    records = parse_experience_records(_file(_group(0, 2), _group(51, 2), zero_run=zero_run))
    assert [(r["class_type"], r["level"]) for r in records] == [(0, 0), (0, 1), (51, 0), (51, 1)]


def test_layout_1_fields_sit_at_their_shifted_offsets() -> None:
    _, level_1 = parse_experience_records(_file(_group(3, 2)))
    assert (level_1["max_hp"], level_1["max_mp"], level_1["max_drop_item_luck"]) == (1, 1, 5)
    assert (level_1["max_varied_speed"], level_1["ap_bonus"]) == ([5, 5, 5], 1)


def test_classes_that_do_not_rise_are_rejected() -> None:
    with pytest.raises(ValueError, match="class 2 follows class 5"):
        parse_experience_records(_file(_group(5, 1), _group(2, 1)))
