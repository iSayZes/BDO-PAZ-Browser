"""`gameoption.bss`: the game option values in one PABR record.

    PABR | head fields | option runs | rest of the record up to table_start
    | u32 string_count | string_count x pstr | u32 table_start | u32 0

The head is the first columns of the `BattleOption` sheet. The runs after it
hold the columns of the other option sheets and are read as far as the layout
describes them: to the string table on clients 1685 to 1980 and from 3464 on.
The rest of the record stays one byte run, except for the contents group lists
of clients up to 3062 (`contents_groups.py`). The fields differ between clients
(`layouts.py`) and nothing in the file names its layout, so it is read with the
first layout, in client order, whose values pass `checks.py` and whose runs,
when the layout covers the whole record, end at the string table.
Layouts in docs/file-formats/bss/gameoption_bss.md.
"""

from __future__ import annotations

from dataclasses import dataclass

from _common.client_versions import parse_with_layouts
from _common.pabr_strings import checked_string_table_start, read_string_table
from _common.record_reader import RecordReader
from .checks import check_values
from .contents_groups import ContentsGroups, find_contents_groups
from .layouts import LAYOUTS, GameOptionLayout
from .localizing_fields import CONTENTS_GROUPS
from .runs import RunValue, read_run


FILE_NAME = "gameoption.bss"

# Where the head starts: right after the PABR magic.
HEAD_START = 4


@dataclass(frozen=True)
class GameOption:
    """The parsed record.

    `runs` holds every run field the layout describes. It is empty when a
    layout reads the head but none reads the bytes after it, and `body_error`
    then says where each walk stopped. `contents_groups` is None on clients
    whose record holds no contents group lists. `undecoded_size` counts the
    bytes of the record that no named field covers.
    """

    head: tuple[RunValue, ...]
    runs: tuple[RunValue, ...]
    body_error: str
    contents_groups: ContentsGroups | None
    undecoded_size: int
    strings: tuple[str, ...]


def parse_gameoption(data: bytes) -> GameOption:
    """The head fields, the option runs, the undecoded byte count and the string table.

    Raises ValueError on a bad magic or trailer, or when no layout reads the
    head. A body no layout reads leaves `runs` empty instead.
    """
    table_start = checked_string_table_start(data, FILE_NAME)
    body_error = ""
    try:
        head, runs = parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_record(data, table_start, layout))
    except ValueError as ex:
        body_error = str(ex)
        head = parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_head(_reader(data, table_start), layout))
        runs = ()
    strings = tuple(read_string_table(data))
    contents_groups = find_contents_groups(data, HEAD_START, table_start, strings)
    # The lists `find_contents_groups` finds count once, whether a run covers them or not.
    named_bytes = sum(
        value.size
        for value in (*head, *runs)
        if not value.field.is_unknown and value.field not in CONTENTS_GROUPS.fields
    )
    named_bytes += contents_groups.size if contents_groups else 0
    return GameOption(
        head=head,
        runs=runs,
        body_error=body_error,
        contents_groups=contents_groups,
        undecoded_size=table_start - HEAD_START - named_bytes,
        strings=strings,
    )


def _reader(data: bytes, table_start: int) -> RecordReader:
    return RecordReader(data, HEAD_START, table_start, FILE_NAME)


def _read_record(
    data: bytes, table_start: int, layout: GameOptionLayout,
) -> tuple[tuple[RunValue, ...], tuple[RunValue, ...]]:
    """The head and runs under `layout`. Raises ValueError when the values show it is the wrong one."""
    reader = _reader(data, table_start)
    head = _read_head(reader, layout)
    runs: list[RunValue] = []
    for run in layout.runs:
        values = read_run(reader, run)
        check_values(values)
        runs.extend(values)
    if layout.is_whole and not reader.at_end():
        raise ValueError(f"the runs end at 0x{reader.pos:X}, {reader.remaining()} bytes before the string table")
    return head, tuple(runs)


def _read_head(reader: RecordReader, layout: GameOptionLayout) -> tuple[RunValue, ...]:
    head = read_run(reader, layout.head)
    check_values(head)
    return tuple(head)
