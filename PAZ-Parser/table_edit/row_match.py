"""Which row of the client's file is which row of the original one."""
from __future__ import annotations

from dataclasses import dataclass

from _common.layout.row_key import RowKey, read_keys
from _common.layout.table_file import TableFile


@dataclass(frozen=True)
class RowMatch:
    """Rows are the same when their key is; without a key, by their bytes from both ends and by position in between."""

    original: TableFile
    section: str
    # Row of the client -> row of the original file; None when both files are the same.
    rows: dict[int, int] | None
    # Rows of the original the client lacks, each with the client's row it followed (-1 for the front).
    gone: tuple[tuple[int, int], ...] = ()

    @classmethod
    def of(cls, table: TableFile, original: TableFile, section: str, key: RowKey | None) -> RowMatch:
        if original is table:
            return cls(original, section, None)
        count = len(table.section(section).spans)
        original_count = len(original.section(section).spans)
        if key is not None:
            places = {values: row for row, values in enumerate(read_keys(original, section, key))}
            keys = read_keys(table, section, key)
            if len(places) == original_count and len(set(keys)) == count:
                rows = {row: places[values] for row, values in enumerate(keys) if values in places}
                return cls(original, section, rows, _gone(rows, original_count))
        rows = _by_content(table, original, section)
        return cls(original, section, rows, _gone(rows, original_count))

    def original_row(self, row: int) -> bytes | None:
        place = row if self.rows is None else self.rows.get(row)
        return self.original.row_bytes(self.section, place) if place is not None else None


def _by_content(table: TableFile, original: TableFile, section: str) -> dict[int, int]:
    count = len(table.section(section).spans)
    original_count = len(original.section(section).spans)
    shorter = min(count, original_count)
    if count == original_count:
        return {row: row for row in range(count)}
    head = 0
    while head < shorter and table.row_bytes(section, head) == original.row_bytes(section, head):
        head += 1
    tail = 0
    while tail < shorter - head and table.row_bytes(section, count - 1 - tail) == original.row_bytes(section, original_count - 1 - tail):
        tail += 1
    rows = {row: row for row in range(head)}
    rows.update((row, row) for row in range(head, shorter - tail))
    rows.update((count - 1 - at, original_count - 1 - at) for at in range(tail))
    return rows


def _gone(rows: dict[int, int], original_count: int) -> tuple[tuple[int, int], ...]:
    by_original = {original: row for row, original in rows.items()}
    gone: list[tuple[int, int]] = []
    after = -1
    for original in range(original_count):
        if original in by_original:
            after = by_original[original]
        else:
            gone.append((original, after))
    return tuple(gone)
