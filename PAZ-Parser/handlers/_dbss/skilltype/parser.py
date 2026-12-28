"""`skilltype.dbss`: the presentation record of every skill.

`skilltypeoffset.dbss` maps each skill key to its record. A record, in order
(Layout 5 shown):

    u32 skill_key | utf16 name | utf16 group_name | u32 kind | u16
    | u32 n + n x u32 next_rank_keys | u64 class_mask | u64 servant_kinds
    | u8[9] equip type
    | u16 max_level | u32 skill_owner_type | u32 first_rank_key
    | ascii icon_path | utf16 control | utf16 description | u8 | u16 skill_flags
    | u8 is_toggle | u8 can_quick_slot | u64 n + n x u32 usable_weapon_types
    | u8 awakening_type | u8[3]
    | u32 n + n x u32 contents_group_hashes | u32 n + n x u16 exclusive_skill_nos
    | u8 condition | utf16 pattern_control | u8 branch | u32 text_no
    | u16[2] skill tree place | u8 skill_cool_time_ui_check | utf16 console_command

Layout 4 (clients 1529 to 2250) has two ASCII movie paths after
`description`. Layout 3 (1519 to 1524) also ends after
`skill_cool_time_ui_check`, Layout 2 (1381 to 1509) before it, and Layout 1 (1346
to 1379) also has two bytes, not three, after `awakening_type`. Nothing in
the file names its layout, so it is read with the first layout, in client
order, that reads every record.

`pattern_control` (`ARCHER_20`) is the string key whose `key_hash()` is the
skill's `commandtooltip.dbss` row.

Strings are a u64 unit count plus UTF-16LE (text) or ASCII (paths). Full
layout in docs/file-formats/dbss/skilltype_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import PabrOffsetRow, parse_pabr_u32_offset_rows
from _common.record_reader import RecordReader
from _common.skill import split_skill_key
from _common.ui_texture import UI_TEXTURE_ICON_ROOT, ui_texture_path

_U8 = struct.Struct("<B")
_U32 = struct.Struct("<I")
_U64 = struct.Struct("<Q")
_U16_SIZE = 2
_U32_SIZE = 4
# Code unit sizes of the strings the parser skips without decoding.
_UTF16_UNIT = 2
_ASCII_UNIT = 1
_ICON_SUFFIX = ".dds"
# previous_rank_no.
_AFTER_KIND_SIZE = 2
# class_mask, servant_kinds, the nine equip type bytes, max_level,
# skill_owner_type and first_rank_key.
_AFTER_NEXT_RANKS_SIZE = 35
# A zero byte (piece_count_of_partial_skill), skill_flags, is_toggle and
# can_quick_slot, which skillsimply.dbss holds too.
_FLAGS = struct.Struct("<xHBx")
# condition.
_AFTER_EXCLUSIVES_SIZE = 1
# branch, text_no, skill_ui_tree_group_level and skill_ui_tree_group.
_AFTER_PATTERN_CONTROL_SIZE = 9
# skill_cool_time_ui_check.
_COOL_TIME_UI_CHECK_SIZE = 1


@dataclass(frozen=True)
class SkillTypeLayout:
    """One documented Payload shape. `number` is its Layout N in the doc."""

    number: int
    # movie_path and combo_movie_path after description.
    has_movie_paths: bool
    # skill_command_check, skill_alert and is_developing_contents after
    # awakening_type; Layout 1 has no skill_alert.
    flags_after_awakening_type: int
    # The u8 skill_cool_time_ui_check, from Layout 3 on.
    has_cool_time_ui_check: bool
    # The utf16 console_command, from Layout 4 on.
    has_console_command: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    SkillTypeLayout(5, has_movie_paths=False, flags_after_awakening_type=3, has_cool_time_ui_check=True,
                    has_console_command=True, clients=(ClientRange(2259),)),
    SkillTypeLayout(4, has_movie_paths=True, flags_after_awakening_type=3, has_cool_time_ui_check=True,
                    has_console_command=True, clients=(ClientRange(1529, 2250),)),
    SkillTypeLayout(3, has_movie_paths=True, flags_after_awakening_type=3, has_cool_time_ui_check=True,
                    has_console_command=False, clients=(ClientRange(1519, 1524),)),
    SkillTypeLayout(2, has_movie_paths=True, flags_after_awakening_type=3, has_cool_time_ui_check=False,
                    has_console_command=False, clients=(ClientRange(1381, 1509),)),
    SkillTypeLayout(1, has_movie_paths=True, flags_after_awakening_type=2, has_cool_time_ui_check=False,
                    has_console_command=False, clients=(ClientRange(1346, 1379),)),
)


@dataclass(frozen=True)
class SkillTypeRecord:
    skill_key: int
    name_kr: str
    group_name_kr: str
    kind: int
    icon_path: str
    # Eight bits, named in the doc.
    skill_flags: int
    is_toggle: bool
    # The equipped weapons the skill slot works with: 0 basic, 1 main weapon,
    # 2 Awakening weapon; empty for any.
    usable_weapon_types: tuple[int, ...]
    # CppEnums.SkillAwakeningType: 0 normal, 1 Awakening weapon.
    awakening_type: int
    # The commandtooltip.dbss key, such as `ARCHER_20`; empty on most non-class skills.
    pattern_control: str

    @property
    def skill_no(self) -> int:
        return split_skill_key(self.skill_key)[0]


def _read_head(data: bytes, row: PabrOffsetRow) -> tuple[RecordReader, str, str, int]:
    """Reader positioned after `kind`, plus the name, group name and kind."""
    label = f"skill type 0x{row.entry_id:08X}"
    reader = RecordReader(data, row.offset, row.offset + row.size, label)
    (key,) = reader.unpack(_U32)
    if key != row.entry_id:
        raise ValueError(f"record at 0x{row.offset:X} holds key 0x{key:08X}, index says 0x{row.entry_id:08X}")
    name_kr = reader.text(wide=True)
    group_name_kr = reader.text(wide=True)
    (kind,) = reader.unpack(_U32)
    return reader, name_kr, group_name_kr, kind


def _skip_list(reader: RecordReader, count_fmt: struct.Struct, item_size: int) -> None:
    """Skip a counted list, or a u64-counted string with `item_size` its code unit size."""
    (count,) = reader.unpack(count_fmt)
    reader.skip(count * item_size)


def _icon_path(stored: str) -> str:
    """The stored `.dds` icon under ui_texture/icon/; item skills store `.png` paths, which are left out."""
    if not stored.lower().endswith(_ICON_SUFFIX):
        return ""
    # Stored paths start at "New_Icon/", which lives under ui_texture/icon/.
    return ui_texture_path(stored, UI_TEXTURE_ICON_ROOT)


def _read_icon(reader: RecordReader) -> str:
    """The stored icon path of a reader positioned after `kind`; every layout has it at the same place."""
    reader.skip(_AFTER_KIND_SIZE)
    _skip_list(reader, _U32, _U32_SIZE)  # next_rank_keys
    reader.skip(_AFTER_NEXT_RANKS_SIZE)
    return reader.text(wide=False)


def _read_weapon_types(reader: RecordReader) -> tuple[int, ...]:
    """The u64-counted u32 list usable_weapon_types.

    Raises ValueError on a count the record cannot hold, as a wrong layout reads one.
    """
    (count,) = reader.unpack(_U64)
    if count * _U32_SIZE > reader.remaining():
        raise ValueError(f"{count:,} usable weapon types run past the end of the record")
    return reader.unpack(struct.Struct(f"<{count}I"))


def _parse_record(data: bytes, row: PabrOffsetRow, layout: SkillTypeLayout) -> SkillTypeRecord:
    """Walk one record. Raises ValueError when it does not end at its index size."""
    reader, name_kr, group_name_kr, kind = _read_head(data, row)
    stored_icon = _read_icon(reader)
    _skip_list(reader, _U64, _UTF16_UNIT)  # control
    _skip_list(reader, _U64, _UTF16_UNIT)  # description
    if layout.has_movie_paths:
        _skip_list(reader, _U64, _ASCII_UNIT)  # movie_path
        _skip_list(reader, _U64, _ASCII_UNIT)  # combo_movie_path
    skill_flags, is_toggle = reader.unpack(_FLAGS)
    usable_weapon_types = _read_weapon_types(reader)
    (awakening_type,) = reader.unpack(_U8)
    reader.skip(layout.flags_after_awakening_type)
    _skip_list(reader, _U32, _U32_SIZE)  # contents_group_hashes
    _skip_list(reader, _U32, _U16_SIZE)  # exclusive_skill_nos
    reader.skip(_AFTER_EXCLUSIVES_SIZE)
    pattern_control = reader.text(wide=True)
    reader.skip(_AFTER_PATTERN_CONTROL_SIZE)
    if layout.has_cool_time_ui_check:
        reader.skip(_COOL_TIME_UI_CHECK_SIZE)
    if layout.has_console_command:
        _skip_list(reader, _U64, _UTF16_UNIT)
    if not reader.at_end():
        raise ValueError(f"skill type 0x{row.entry_id:08X} ends {reader.remaining()} bytes before its index size")

    return SkillTypeRecord(
        skill_key=row.entry_id,
        name_kr=name_kr,
        group_name_kr=group_name_kr,
        kind=kind,
        icon_path=_icon_path(stored_icon),
        skill_flags=skill_flags,
        is_toggle=bool(is_toggle),
        usable_weapon_types=usable_weapon_types,
        awakening_type=awakening_type,
        pattern_control=pattern_control,
    )


def parse_skilltype_records(data: bytes, offset_data: bytes) -> list[SkillTypeRecord]:
    """One record per index row, in index order, read with the first layout
    (in client order) under which every record ends exactly at its index size.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    rows = parse_pabr_u32_offset_rows(offset_data)
    return parse_with_layouts(
        LAYOUTS,
        "skilltype.dbss",
        lambda layout: [_parse_record(data, row, layout) for row in rows],
    )


def build_skill_icon_index(data: bytes, offset_data: bytes) -> dict[int, str]:
    """Icon path by skill number, for `IndexKind.SKILL_ICON`.

    Reads each record only up to `icon_path`, so it needs no layout. Skills
    without an icon are left out. Every key is level 1, so each skill number
    has one record.
    """
    icons: dict[int, str] = {}
    for row in parse_pabr_u32_offset_rows(offset_data):
        reader, _, _, _ = _read_head(data, row)
        icon_path = _icon_path(_read_icon(reader))
        if icon_path:
            icons[split_skill_key(row.entry_id)[0]] = icon_path
    return icons


def build_skill_name_index(data: bytes, offset_data: bytes) -> dict[int, str]:
    """Korean skill name by skill number, for `IndexKind.SKILL_NAME_KR`.

    Reads only the head of each record. `skill_name()` falls back to it when
    LOC type 10 has no name.
    """
    names: dict[int, str] = {}
    for row in parse_pabr_u32_offset_rows(offset_data):
        _, name_kr, _, _ = _read_head(data, row)
        if name_kr:
            names.setdefault(split_skill_key(row.entry_id)[0], name_kr)
    return names
