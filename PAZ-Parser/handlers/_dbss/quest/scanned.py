"""`quest.dbss` Layouts 2 to 13: records walked by scanning for their IDs.

There is no offset table. Records sit back to back from `+0x04`, and record
`i` belongs to packed quest ID `allquestlist[i]`:

    u32 accept_dialog_key | u32 complete_dialog_key | u32 unknown_08 | condition_script | action_script
    | objective_gap | objective_text_kr | Quest Head (quest_category, Q: packed_quest_id, ...)
    | u32 base_reward_count | reward entries | u32 select_reward_count | reward entries
    | ... | icon_path | Record End (... u32 packed_quest_id_echo | trailer)

Strings are a u64 count plus text with no terminator: UTF-16LE for the scripts
and objective, ASCII for the icon. The walk finds `Q` as the record's own
packed ID after the scripts, and the echo as its next occurrence. The objective
is the string that ends at the Quest Head right before `Q`. The layouts differ
in the Quest Head, the Record End and the Reward Entry size (`shapes.py`); a
walk only keeps a layout whose reward lists fit every record. Full layouts in
docs/file-formats/dbss/quest_dbss.md "Layout 13" to "Layout 2".
"""

from __future__ import annotations

import re
import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.inline_text import decode_inline_text
from _common.prefixed_string import prefixes_ending_at
from _common.quest.reward_entry import RewardEntry, read_reward_list
from _common.record_reader import RecordReader
from .family_stat import family_stats
from .model import QuestRecord
from .shapes import ScanShape


_HEADER_SIZE = 4
_LEAD_SIZE = 12
_COMPLETE_DIALOG_KEY = 4
_STRING_PREFIX_SIZE = 8
_QUEST_ID_SIZE = 4
_LIST_COUNT_SIZE = 4
_LIST_VALUE_SIZE = 2
# block_kind's offset from the end of unknown_list, when the Quest Head holds it.
_BLOCK_KIND_IN_HEAD = 8
_MAX_ICON_LENGTH = 260
# base_rewards, select_rewards and the unknown_select_rewards_00 list.
_REWARD_LISTS = 3
# unknown_select_rewards_04 after the third list.
_AFTER_REWARD_LISTS = 8
# Every Reward Entry of every scanned layout opens unknown_36 with u32 16.
_UNKNOWN_36 = 0x36
_UNKNOWN_36_VALUE = 16

_U32 = struct.Struct("<I")
_STRING_PREFIX = struct.Struct("<II")
_NON_ZERO_BYTE = re.compile(rb"[^\x00]")


@dataclass(frozen=True)
class ScannedQuestIndex:
    """Where each record's parts sit; built once per file by one walk."""

    shape: ScanShape
    packed_quest_ids: list[int]
    record_starts: list[int]
    quest_offsets: list[int]
    echo_offsets: list[int]

    def __len__(self) -> int:
        return len(self.record_starts)


def _utf16_end(data: bytes, pos: int) -> int | None:
    """End of the u64-prefixed UTF-16LE string at `pos`, or None when implausible."""
    if pos + _STRING_PREFIX_SIZE > len(data) or u32(data, pos + 4) != 0:
        return None
    end = pos + _STRING_PREFIX_SIZE + 2 * u32(data, pos)
    return end if end <= len(data) else None


def _scripts_end(data: bytes, start: int) -> int | None:
    """End of the action script of a record starting at `start`."""
    condition_end = _utf16_end(data, start + _LEAD_SIZE)
    return None if condition_end is None else _utf16_end(data, condition_end)


def _objective_start(data: bytes, gap_start: int, quest_offset: int, shape: ScanShape) -> int | None:
    """Prefix of the objective string that ends right before the Quest Head.

    Returns the lowest prefix position whose UTF-16 text ends exactly there.
    Two shortcuts keep the scan to a few tries: the text is whole UTF-16
    units, so the prefix sits an even distance before the end; and only an
    empty objective has a zero length, so the zero run that opens most gaps
    is skipped up to its first non-zero byte.
    """
    end = quest_offset - shape.before_quest_id
    last = end - _STRING_PREFIX_SIZE
    if last < gap_start:
        return None

    # A length at `pos` covers `pos..pos+3`; below the first non-zero byte it
    # can only be zero, which fits the empty objective at `last` alone.
    first_set = _NON_ZERO_BYTE.search(data, gap_start, last + 4)
    pos = last if first_set is None else max(gap_start, first_set.start() - 3)
    pos += (end - pos) & 1
    for pos in range(pos, last + 1, 2):
        length, high_word = _STRING_PREFIX.unpack_from(data, pos)
        if high_word == 0 and pos + _STRING_PREFIX_SIZE + 2 * length == end:
            return pos
    return None


def _find_quest_offset(data: bytes, start: int, packed_quest_id: int, shape: ScanShape) -> int | None:
    """Position of `packed_quest_id` after the scripts, with a valid objective before it."""
    scripts_end = _scripts_end(data, start)
    if scripts_end is None:
        return None

    key = _U32.pack(packed_quest_id)
    pos = data.find(key, scripts_end)
    while pos >= 0:
        if _objective_start(data, scripts_end, pos, shape) is not None:
            return pos
        pos = data.find(key, pos + 1)
    return None


def _find_echo(data: bytes, quest_offset: int, next_quest_id: int | None, shape: ScanShape) -> int | None:
    """Echo of the packed ID; the next record must parse right after its trailer."""
    key = data[quest_offset:quest_offset + _QUEST_ID_SIZE]
    pos = data.find(key, quest_offset + _QUEST_ID_SIZE)
    while pos >= 0:
        next_start = pos + shape.echo_to_next
        if next_quest_id is None:
            if next_start == len(data):
                return pos
        elif _find_quest_offset(data, next_start, next_quest_id, shape) is not None:
            return pos
        pos = data.find(key, pos + 1)
    return None


def _list_end(data: bytes, quest_offset: int, shape: ScanShape) -> int:
    """End of unknown_list: a counted u16 list on Layouts 13 and 12, one u16 before."""
    pos = quest_offset + _QUEST_ID_SIZE + shape.q_bytes
    if shape.counted_list:
        return pos + _LIST_COUNT_SIZE + _LIST_VALUE_SIZE * u32(data, pos)
    return pos + _LIST_VALUE_SIZE


def _reward_lists_fit(data: bytes, quest_offset: int, echo: int, shape: ScanShape) -> bool:
    """True when the three reward lists and unknown_select_rewards_04 end before the echo.

    Each entry must open its unknown_36 with u32 16, which tells the entry
    sizes apart.
    """
    pos = _list_end(data, quest_offset, shape) + shape.after_list
    size = shape.entry.size
    for _ in range(_REWARD_LISTS):
        if pos + _U32.size > echo:
            return False
        count = u32(data, pos)
        pos += _U32.size
        if pos + count * size > echo:
            return False
        if any(u32(data, pos + k * size + _UNKNOWN_36) != _UNKNOWN_36_VALUE for k in range(count)):
            return False
        pos += count * size
    return pos + _AFTER_REWARD_LISTS <= echo


def build_scanned_index(data: bytes, allquestlist_ids: list[int], shape: ScanShape) -> ScannedQuestIndex:
    """Walk every record in `allquestlist.bss` order.

    Raises ValueError when the counts disagree, a record cannot be walked
    (every later record would then start at the wrong byte) or a record's
    reward lists do not fit `shape`.
    """
    if len(data) < _HEADER_SIZE:
        raise ValueError("quest.dbss is too small for its header")

    count = u32(data, 0)
    if count != len(allquestlist_ids):
        raise ValueError(
            f"quest.dbss holds {count:,} records but allquestlist.bss lists {len(allquestlist_ids):,}"
        )

    starts: list[int] = []
    quest_offsets: list[int] = []
    echo_offsets: list[int] = []
    start = _HEADER_SIZE
    for row, packed_quest_id in enumerate(allquestlist_ids):
        quest_offset = _find_quest_offset(data, start, packed_quest_id, shape)
        if quest_offset is None:
            raise ValueError(f"quest.dbss record {row} at 0x{start:X} has no ID {packed_quest_id}")

        next_quest_id = allquestlist_ids[row + 1] if row + 1 < count else None
        echo = _find_echo(data, quest_offset, next_quest_id, shape)
        if echo is None:
            raise ValueError(f"quest.dbss record {row} (ID {packed_quest_id}) has no ID echo")

        starts.append(start)
        quest_offsets.append(quest_offset)
        echo_offsets.append(echo)
        start = echo + shape.echo_to_next

    for row, (quest_offset, echo) in enumerate(zip(quest_offsets, echo_offsets)):
        if not _reward_lists_fit(data, quest_offset, echo, shape):
            raise ValueError(f"quest.dbss record {row} (ID {allquestlist_ids[row]}) has reward lists of another size")

    return ScannedQuestIndex(shape, list(allquestlist_ids), starts, quest_offsets, echo_offsets)


def _read_utf16(data: bytes, pos: int) -> tuple[str, int]:
    end = _utf16_end(data, pos)
    if end is None:
        raise ValueError(f"quest.dbss string at 0x{pos:X} runs past the file")
    return data[pos + _STRING_PREFIX_SIZE:end].decode("utf-16-le", errors="replace"), end


def _icon_path(data: bytes, quest_offset: int, echo: int, shape: ScanShape) -> str:
    """ASCII icon path whose u64 prefix ends one of `shape.post_icon_sizes` bytes before the echo.

    Returns the highest prefix whose length ends exactly there; path text holds
    no zero bytes, which makes a real icon's prefix the first one tried.
    """
    for post_icon in shape.post_icon_sizes:
        end = echo - post_icon
        lowest = max(quest_offset, end - _STRING_PREFIX_SIZE - _MAX_ICON_LENGTH)
        for pos in prefixes_ending_at(data, lowest, end, wide=False):
            raw = data[pos + _STRING_PREFIX_SIZE:end]
            if raw.isascii() and raw.lower().endswith(b".dds"):
                return raw.decode("ascii")
    return ""


@dataclass(frozen=True)
class _RewardBlock:
    base_rewards: list[RewardEntry]
    select_rewards: list[RewardEntry]


def _reward_block(data: bytes, quest_offset: int, echo: int, shape: ScanShape) -> _RewardBlock:
    """The two reward lists after the Quest Head.

    Raises ValueError when a list runs past the echo.
    """
    start = _list_end(data, quest_offset, shape) + shape.after_list
    reader = RecordReader(data, start, echo, f"quest.dbss ID at 0x{quest_offset:X}")
    base_rewards = read_reward_list(reader, shape.entry)
    select_rewards = read_reward_list(reader, shape.entry)
    return _RewardBlock(base_rewards, select_rewards)


def _block_kind(data: bytes, quest_offset: int, echo: int, shape: ScanShape) -> int:
    if shape.block_kind_in_end is None:
        return data[_list_end(data, quest_offset, shape) + _BLOCK_KIND_IN_HEAD]
    return data[echo + _QUEST_ID_SIZE + shape.block_kind_in_end]


def parse_quest_record_scanned(data: bytes, index: ScannedQuestIndex, row: int) -> QuestRecord:
    start = index.record_starts[row]
    quest_offset = index.quest_offsets[row]
    echo = index.echo_offsets[row]
    packed_quest_id = index.packed_quest_ids[row]
    shape = index.shape

    condition_script, pos = _read_utf16(data, start + _LEAD_SIZE)
    action_script, pos = _read_utf16(data, pos)
    objective_start = _objective_start(data, pos, quest_offset, shape)
    objective_text_kr = "" if objective_start is None else _read_utf16(data, objective_start)[0]
    rewards = _reward_block(data, quest_offset, echo, shape)

    return QuestRecord(
        row=row,
        offset=start,
        size=echo + shape.echo_to_next - start,
        packed_quest_id=packed_quest_id,
        accept_dialog_key=u32(data, start),
        complete_dialog_key=u32(data, start + _COMPLETE_DIALOG_KEY),
        quest_chain_id=packed_quest_id & 0xFFFF,
        quest_id=packed_quest_id >> 16,
        quest_category=u32(data, quest_offset - shape.before_quest_id),
        block_kind=_block_kind(data, quest_offset, echo, shape),
        condition_script=condition_script,
        action_script=action_script,
        objective_text_kr=decode_inline_text(objective_text_kr),
        icon_path=_icon_path(data, quest_offset, echo, shape),
        base_rewards=rewards.base_rewards,
        select_rewards=rewards.select_rewards,
        family_stats=family_stats(rewards.base_rewards),
        loc_texts_en=[],
    )


def quest_icon_path_scanned(data: bytes, index: ScannedQuestIndex, row: int) -> str:
    """Icon path of record `row`, found without parsing the rest of the record."""
    return _icon_path(data, index.quest_offsets[row], index.echo_offsets[row], index.shape)
