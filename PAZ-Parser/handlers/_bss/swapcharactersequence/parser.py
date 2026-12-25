"""`swapcharactersequence.bss`: the scenes of a character swap, per class (client 3537 on).

    str8 prepare_sequence | u32 class_count
    | class_count x (u8 class_type | str8 from_sequence | str8 to_sequence)

A bare file, with no magic and no string table. Full layout in
docs/file-formats/bss/swapcharactersequence_bss.md.
"""

from __future__ import annotations

import struct

from _common.record_reader import RecordReader


FILE_NAME = "swapcharactersequence.bss"
_U8 = struct.Struct("<B")
_U32 = struct.Struct("<I")


def parse_swapcharactersequence(data: bytes) -> list[dict]:
    """One record per class, each with the file's `prepare_sequence`. Raises ValueError unless they fill the file."""
    reader = RecordReader(data, 0, len(data), FILE_NAME)
    prepare_sequence = reader.text(wide=False)
    records = []
    for _ in range(reader.unpack(_U32)[0]):
        records.append(
            {
                "class_type": reader.unpack(_U8)[0],
                "from_sequence": reader.text(wide=False),
                "to_sequence": reader.text(wide=False),
                "prepare_sequence": prepare_sequence,
            }
        )
    if not reader.at_end():
        raise ValueError(f"{reader.remaining()} bytes left after the last class at 0x{reader.pos:X}")
    return records
