"""The parts a `quest.dbss` record is made of, each read or skipped in place.

A layout (`layouts.py`) is a tuple of these in file order. Reading returns the
part's named values. Skipping moves past the part without decoding it, which is
all the walk over the file needs.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from functools import cached_property
from typing import Any

from _common.quest.dialog_key import dialog_key
from _common.quest.reward_entry import RewardEntryLayout, read_reward_group
from _common.record_reader import RecordReader


_U8 = struct.Struct("<B")
_U32 = struct.Struct("<I")
_NPC_DIALOG = struct.Struct("<IH")
_I64_SIZE = 8
# base_rewards, select_rewards and season_rewards.
_REWARD_LISTS = 3


def _count(reader: RecordReader) -> int:
    (count,) = reader.unpack(_U32)
    return count


@dataclass(frozen=True)
class Fixed:
    """A run of fixed-size fields: a struct format and one name per value."""

    format: str
    fields: str

    @cached_property
    def names(self) -> tuple[str, ...]:
        return tuple(self.fields.split())

    @cached_property
    def _struct(self) -> struct.Struct:
        return struct.Struct(f"<{self.format}")

    def read(self, reader: RecordReader) -> dict[str, Any]:
        return dict(zip(self.names, reader.unpack(self._struct), strict=True))

    def skip(self, reader: RecordReader) -> None:
        reader.skip(self._struct.size)


@dataclass(frozen=True)
class DialogKeys:
    """The accept and complete dialog from client 3561 on, each a u32 NPC ID and a u16 dialog index.

    Older clients store the `detail_dialog.dbss` key itself, one u32 with a u16 NPC ID.
    """

    names: tuple[str, ...] = ("accept_dialog_key", "complete_dialog_key")

    def read(self, reader: RecordReader) -> dict[str, Any]:
        return {name: dialog_key(*reader.unpack(_NPC_DIALOG)) for name in self.names}

    def skip(self, reader: RecordReader) -> None:
        reader.skip(_NPC_DIALOG.size * len(self.names))


@dataclass(frozen=True)
class Texts:
    """Consecutive strings, UTF-16LE when `wide`, else ASCII."""

    fields: str
    wide: bool = True

    @cached_property
    def names(self) -> tuple[str, ...]:
        return tuple(self.fields.split())

    def read(self, reader: RecordReader) -> dict[str, Any]:
        return {name: reader.text(wide=self.wide) for name in self.names}

    def skip(self, reader: RecordReader) -> None:
        for _ in self.names:
            reader.skip_text(wide=self.wide)


@dataclass(frozen=True)
class TextLists:
    """Consecutive lists of UTF-16LE strings, each a u32 count and its strings."""

    fields: str

    @cached_property
    def names(self) -> tuple[str, ...]:
        return tuple(self.fields.split())

    def read(self, reader: RecordReader) -> dict[str, Any]:
        return {name: [reader.text(wide=True) for _ in range(_count(reader))] for name in self.names}

    def skip(self, reader: RecordReader) -> None:
        for _ in self.names:
            for _ in range(_count(reader)):
                reader.skip_text(wide=True)


@dataclass(frozen=True)
class ValueList:
    """A u32 count and that many single values."""

    name: str
    format: str

    @property
    def names(self) -> tuple[str, ...]:
        return (self.name,)

    @cached_property
    def _struct(self) -> struct.Struct:
        return struct.Struct(f"<{self.format}")

    def read(self, reader: RecordReader) -> dict[str, Any]:
        return {self.name: [reader.unpack(self._struct)[0] for _ in range(_count(reader))]}

    def skip(self, reader: RecordReader) -> None:
        reader.skip(_count(reader) * self._struct.size)


@dataclass(frozen=True)
class EntryList:
    """A u32 count and that many entries of the same fixed fields."""

    name: str
    entry: Fixed

    @property
    def names(self) -> tuple[str, ...]:
        return (self.name,)

    def read(self, reader: RecordReader) -> dict[str, Any]:
        return {self.name: [self.entry.read(reader) for _ in range(_count(reader))]}

    def skip(self, reader: RecordReader) -> None:
        for _ in range(_count(reader)):
            self.entry.skip(reader)


@dataclass(frozen=True)
class LinkGroups:
    """A u32 count of groups: a u8 service resource type and its counted links."""

    name: str

    @property
    def names(self) -> tuple[str, ...]:
        return (self.name,)

    def read(self, reader: RecordReader) -> dict[str, Any]:
        return {self.name: [self._group(reader) for _ in range(_count(reader))]}

    def skip(self, reader: RecordReader) -> None:
        self.read(reader)

    @staticmethod
    def _group(reader: RecordReader) -> dict[str, Any]:
        (service_resource_type,) = reader.unpack(_U8)
        links = [
            {"url": reader.text(wide=False), "author": reader.text(wide=True)} for _ in range(_count(reader))
        ]
        return {"service_resource_type": service_resource_type, "links": links}


@dataclass(frozen=True)
class Rewards:
    """The three reward lists and their vendor value."""

    entry: RewardEntryLayout

    @property
    def names(self) -> tuple[str, ...]:
        return ("base_rewards", "select_rewards", "season_rewards", "reward_sell_price")

    def read(self, reader: RecordReader) -> dict[str, Any]:
        group = read_reward_group(reader, self.entry)
        return {name: group[name] for name in self.names}

    def skip(self, reader: RecordReader) -> None:
        for _ in range(_REWARD_LISTS):
            reader.skip(_count(reader) * self.entry.size)
        reader.skip(_I64_SIZE)


QuestPart = Fixed | DialogKeys | Texts | TextLists | ValueList | EntryList | LinkGroups | Rewards
