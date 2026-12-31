"""`detail_dialog.dbss`: NPC dialog trees, located through `detail_dialogoffset.dbss`.

The offset file is `PABR`, a u32 count and rows of `key`, `offset` and `size`.
The key is one u32 up to client 3537 and a u32 character ID with the dialog
index from client 3561 on (`_common/quest/dialog_key.py`). In the data file
every record is preceded by a copy of its key, and walks as:

    key | u16 text_id | ascii main_scene | ascii func_scene
    | utf16 greeting | u32 n + n x (u8 contents_type, utf16 text)
    | u32 n + n x (utf16 condition, utf16 title, u32 dialog_button_type, utf16 text, utf16 action, u16 text_id)
    | u32 n + n x (utf16 condition, utf16 text, u16 text_id)
    | u64 n + n x u16 default_voice | u32 text_no

That is Layout 4 (clients 1784 to 3537). What the others change:

    Layout 6 (client 3561 on): the wide key, a u32 quest key at the end of
        every option and an ascii string after text_no
    Layout 5 (clients 2959 to 2978): every text_id is a u32
    Layout 3 (clients 1346 to 1774): the greeting lines are bare utf16
        strings, one per contents type, most of them empty
    Layout 2 (clients 1217 to 1341): Layout 3 with no key before the record
    Layout 1 (clients 1210 and 1211): Layout 2 with no text_no

Strings are a u64 unit count plus UTF-16LE or ASCII. The Korean text is
localized in LOC type 39, keyed `(key, text_id, 0, field)`. Full layout in
docs/file-formats/dbss/detail_dialog_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Sequence
from dataclasses import dataclass

from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange, client_order, parse_with_layouts
from _common.lease import Lease
from _common.pabr_offset import PabrOffsetRow
from _common.quest.dialog_key import DIALOG_KEY_U16, DIALOG_KEY_U32, DialogKeyLayout, pabr_dialog_offset_rows, split_dialog_key
from _common.record_reader import RecordReader
from _common.shared_parse import shared_parse
from .lease import parse_lease

_U8 = struct.Struct("<B")
_U16 = struct.Struct("<H")
_U32 = struct.Struct("<I")
_U64 = struct.Struct("<Q")
_COUNT_SIZE = 4

FILE_NAME = "detail_dialog.dbss"
# Records tried to find the layout for the lease index, which skips a malformed record.
_LAYOUT_PROBE_ROWS = 10


@dataclass(frozen=True)
class DialogLayout:
    """One documented record shape. `number` is its Layout N in the doc."""

    number: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]
    key: DialogKeyLayout = DIALOG_KEY_U16
    text_id: struct.Struct = _U16
    # A copy of the key before each record.
    has_key_prefix: bool = True
    # Greeting lines store their contents type; without it a line's position is the type.
    has_line_type: bool = True
    has_text_no: bool = True
    # The quest key of an option and the name that ends the record.
    has_quest_key_and_portrait: bool = False


# Newest first.
LAYOUTS = (
    DialogLayout(6, (ClientRange(WIDE_KEY_CLIENT),), key=DIALOG_KEY_U32, has_quest_key_and_portrait=True),
    DialogLayout(5, (ClientRange(2959, 2978),), text_id=_U32),
    DialogLayout(4, (ClientRange(1784, 2951), ClientRange(2987, LAST_NARROW_KEY_CLIENT))),
    DialogLayout(3, (ClientRange(1346, 1774),), has_line_type=False),
    DialogLayout(2, (ClientRange(1217, 1341),), has_line_type=False, has_key_prefix=False),
    DialogLayout(1, (ClientRange(1210, 1211),), has_line_type=False, has_key_prefix=False, has_text_no=False),
)

# CppEnums.ContentsType from global_define_cpp_enum.luac, without the
# "Contents_" prefix: the NPC function a greeting line belongs to.
CONTENTS_TYPE_NAMES: tuple[str, ...] = (
    "Quest", "NewQuest", "Shop", "Skill", "Repair", "Auction", "Inn", "Warehouse",
    "IntimacyGame", "Stable", "Transfer", "Guild", "Explore", "DeliveryPerson",
    "Enchant", "Socket", "Awaken", "ReAwaken", "LordMenu", "Extract", "Temp",
    "TerritorySupply", "GuildShop", "ItemMarket", "Knowledge", "HelpDesk",
    "SupplyShop", "MinorLordMenu", "FishSupplyShop", "Join", "GuildSupplyShop",
    "Improve", "NpcGift", "WeakenEnchant", "DiceGame", "NewItemMarket", "Barter",
    "Employee", "Talk", "Exchange", "Temp1", "MainQuest", "NewMainQuest",
    "SeasonReward", "Wanted", "Crew", "YachtDice", "OldMoonSmelting", "PetUpgrade",
)

# CppEnums.DialogButtonType, without the "eDialogButton_" prefix and the
# closing _Count. Options with an empty action store 99, outside the enum.
DIALOG_BUTTON_TYPE_NAMES: tuple[str, ...] = (
    "Normal", "Knowledge", "Function", "CutScene", "Exchange", "ExceptExchange",
    "TimeAttack", "Sequence",
)


@dataclass(frozen=True)
class GreetingLine:
    contents_type: int
    text: str


@dataclass(frozen=True)
class DialogOption:
    condition: str
    title: str
    dialog_button_type: int
    text: str
    action: str
    text_id: int
    # The packed quest ID (`quest_id << 16 | quest_chain_id`) of a quest option,
    # 0 without one. None before Layout 6.
    quest_key: int | None

    @property
    def lease(self) -> Lease | None:
        return parse_lease(self.action)


@dataclass(frozen=True)
class ConditionalGreeting:
    condition: str
    text: str
    text_id: int


@dataclass(frozen=True)
class DialogRecord:
    key: int
    text_id: int
    # Camera scenes of the dialog window and of an NPC function.
    main_scene: str
    func_scene: str
    greeting: str
    lines: tuple[GreetingLine, ...]
    options: tuple[DialogOption, ...]
    conditionals: tuple[ConditionalGreeting, ...]
    default_voice: tuple[int, ...]
    # One leftover value on every record of a file; None in Layout 1.
    text_no: int | None
    # Sprite ID of the NPC in the remote dialog window. Layout 6 only.
    portrait: str | None

    @property
    def character_id(self) -> int:
        return split_dialog_key(self.key)[0]

    @property
    def dialog_index(self) -> int:
        return split_dialog_key(self.key)[1]


def parse_detail_dialog_offset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row in file order; `entry_id` is the dialog key."""
    return pabr_dialog_offset_rows(data)[1]


def _count(reader: RecordReader, fmt: struct.Struct = _U32) -> int:
    (count,) = reader.unpack(fmt)
    return count


def _read_option(reader: RecordReader, layout: DialogLayout) -> DialogOption:
    condition = reader.text(wide=True)
    title = reader.text(wide=True)
    (dialog_button_type,) = reader.unpack(_U32)
    text = reader.text(wide=True)
    action = reader.text(wide=True)
    (text_id,) = reader.unpack(layout.text_id)
    quest_key = reader.unpack(_U32)[0] if layout.has_quest_key_and_portrait else None
    return DialogOption(condition, title, dialog_button_type, text, action, text_id, quest_key)


def _read_conditional(reader: RecordReader, layout: DialogLayout) -> ConditionalGreeting:
    condition = reader.text(wide=True)
    text = reader.text(wide=True)
    (text_id,) = reader.unpack(layout.text_id)
    return ConditionalGreeting(condition, text, text_id)


def _read_lines(reader: RecordReader, layout: DialogLayout) -> tuple[GreetingLine, ...]:
    """The extra greeting lines; the empty strings of Layouts 1 to 3 are left out."""
    count = _count(reader)
    if layout.has_line_type:
        return tuple(GreetingLine(reader.unpack(_U8)[0], reader.text(wide=True)) for _ in range(count))
    lines = (GreetingLine(contents_type, reader.text(wide=True)) for contents_type in range(count))
    return tuple(line for line in lines if line.text)


def parse_detail_dialog_record(data: bytes, row: PabrOffsetRow, layout: DialogLayout) -> DialogRecord:
    """Walk one record. Raises ValueError when it does not end at its index size."""
    label = f"dialog 0x{row.entry_id:08X}"
    reader = RecordReader(data, row.offset, row.offset + row.size, label)
    key = layout.key.read_record_key(reader)
    (text_id,) = reader.unpack(layout.text_id)
    if key != row.entry_id:
        raise ValueError(f"record at 0x{row.offset:X} holds key 0x{key:08X}, index says 0x{row.entry_id:08X}")

    main_scene = reader.text(wide=False)
    func_scene = reader.text(wide=False)
    greeting = reader.text(wide=True)
    lines = _read_lines(reader, layout)
    options = tuple(_read_option(reader, layout) for _ in range(_count(reader)))
    conditionals = tuple(_read_conditional(reader, layout) for _ in range(_count(reader)))
    voice_count = _count(reader, _U64)
    if voice_count > reader.remaining():
        raise ValueError(f"{label} declares {voice_count:,} default_voice values past its record")
    default_voice = tuple(reader.unpack(_U16)[0] for _ in range(voice_count))
    text_no = reader.unpack(_U32)[0] if layout.has_text_no else None
    portrait = reader.text(wide=False) if layout.has_quest_key_and_portrait else None
    if not reader.at_end():
        raise ValueError(f"{label} ends {reader.remaining()} bytes before its index size")

    return DialogRecord(
        key=key,
        text_id=text_id,
        main_scene=main_scene,
        func_scene=func_scene,
        greeting=greeting,
        lines=lines,
        options=options,
        conditionals=conditionals,
        default_voice=default_voice,
        text_no=text_no,
        portrait=portrait,
    )


def _check_frame(layout: DialogLayout, key_layout: DialogKeyLayout, rows: Sequence[PabrOffsetRow]) -> None:
    """Raise ValueError when the offset file rules `layout` out: its key width or where the first record starts."""
    if layout.key is not key_layout:
        raise ValueError("the offset file has the other key width")
    expected = _COUNT_SIZE + (key_layout.key.size if layout.has_key_prefix else 0)
    first = min((row.offset for row in rows), default=expected)
    if first != expected:
        raise ValueError(f"the first record starts at 0x{first:X}, not 0x{expected:X}")


@shared_parse
def parse_detail_dialog_records(data: bytes, offset_data: bytes) -> list[DialogRecord]:
    """One record per index row, in index order, read with the first layout, in client order, that fits.

    Raises ValueError when no layout reads every record to exactly its index
    size, naming where each layout broke.
    """
    key_layout, rows = pabr_dialog_offset_rows(offset_data)

    def read(layout: DialogLayout) -> list[DialogRecord]:
        _check_frame(layout, key_layout, rows)
        return [parse_detail_dialog_record(data, row, layout) for row in rows]

    return parse_with_layouts(LAYOUTS, FILE_NAME, read)


def _first_record_layout(data: bytes, key_layout: DialogKeyLayout, rows: Sequence[PabrOffsetRow]) -> DialogLayout | None:
    """The first layout, in client order, that reads one of the first records, or None."""
    for row in rows[:_LAYOUT_PROBE_ROWS]:
        for layout in client_order(LAYOUTS, lambda layout: layout.clients):
            try:
                _check_frame(layout, key_layout, rows)
                parse_detail_dialog_record(data, row, layout)
            except ValueError:
                continue
            return layout
    return None


def build_dialog_key_index(offset_data: bytes) -> dict[int, int]:
    """Map every dialog key in the table to its character ID.

    The offset file alone lists the keys, so this skips the 27 MB data file.
    """
    return {row.entry_id: split_dialog_key(row.entry_id)[0] for row in parse_detail_dialog_offset_rows(offset_data)}


def _readable_records(data: bytes, offset_data: bytes) -> list[DialogRecord]:
    """Every record that parses, in index order."""
    try:
        return parse_detail_dialog_records(data, offset_data)
    except ValueError:
        # A malformed record; the others are read one by one below.
        pass
    key_layout, rows = pabr_dialog_offset_rows(offset_data)
    layout = _first_record_layout(data, key_layout, rows)
    if layout is None:
        return []
    records: list[DialogRecord] = []
    for row in rows:
        try:
            records.append(parse_detail_dialog_record(data, row, layout))
        except ValueError:
            continue
    return records


def build_character_lease_index(data: bytes, offset_data: bytes) -> dict[int, tuple[int, ...]]:
    """Map character ID to its lease options as flat `(item_id, cost, ...)` pairs.

    Pairs keep dialog order (dialog index, then option order) and each
    `(item, cost)` appears once. A malformed record is skipped rather than
    failing the whole index: the preview of this table reports it instead.
    """
    leases: dict[int, dict[tuple[int, int], None]] = {}
    for record in sorted(_readable_records(data, offset_data), key=lambda record: split_dialog_key(record.key)):
        for option in record.options:
            lease = option.lease
            if lease is not None:
                leases.setdefault(record.character_id, {})[(lease.item_id, lease.cost)] = None

    return {
        character_id: tuple(value for pair in pairs for value in pair)
        for character_id, pairs in leases.items()
    }
