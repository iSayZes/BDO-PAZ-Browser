"""The parts of a format doc the checks look at.

A doc is read once into these frozen records; the checks only read them.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Problem:
    """One thing a doc gets wrong, at a 1-based line."""

    line: int
    message: str

    def __str__(self) -> str:
        return f"line {self.line}: {self.message}"


@dataclass(frozen=True)
class Table:
    """A markdown table: its header cells and its rows with their line numbers."""

    line: int
    header: tuple[str, ...]
    rows: tuple[tuple[int, tuple[str, ...]], ...]


@dataclass(frozen=True)
class Section:
    """A heading and the lines up to the next heading of the same or a higher level."""

    level: int
    title: str
    line: int
    body: tuple[tuple[int, str], ...]
