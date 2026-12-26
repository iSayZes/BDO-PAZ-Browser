"""`publicskill.bss`: the level 1 key of every item and event skill, after a list of production skills.

    PABR | u32 product_count | product_count x u32 skill_key
    | u32 skill_count | skill_count x u32 skill_key
    | string table | u32 table_start | u32 0

The first list holds skills of `kind` 3 and is empty on every checked client,
the second those of `kind` 0. Layout 1 in
docs/file-formats/bss/publicskill_bss.md.
"""

from __future__ import annotations

from _common.counted_rows import read_counted_u32s
from _common.pabr_offset import PABR_MAGIC
from _common.pabr_strings import checked_string_table_start
from _common.record_reader import RecordReader


FILE_NAME = "publicskill.bss"
KEY_FIELD = "skill_key"
# The skillsimply.dbss `kind` of every key in each list, in file order.
PRODUCT_KIND = 3
ITEM_KIND = 0
LIST_KINDS = {"product": PRODUCT_KIND, "skill": ITEM_KIND}


def parse_publicskill_records(data: bytes) -> list[dict]:
    """Every skill key in file order, the product list then the item list, each with the list's `kind`.

    Raises ValueError on a bad PABR magic or trailer, or keys that do not end
    where the string table starts.
    """
    end = checked_string_table_start(data, FILE_NAME)
    reader = RecordReader(data, len(PABR_MAGIC), end, FILE_NAME)
    records = [
        {KEY_FIELD: skill_key, "kind": kind}
        for list_name, kind in LIST_KINDS.items()
        for skill_key in read_counted_u32s(reader, f"{FILE_NAME} {list_name}_count")
    ]
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME} keys end at 0x{reader.pos:X}, the string table starts at 0x{end:X}")
    return records


def parse_publicskill_keys(data: bytes) -> list[int]:
    """The keys of `parse_publicskill_records()` alone. Raises ValueError like it."""
    return [record[KEY_FIELD] for record in parse_publicskill_records(data)]
