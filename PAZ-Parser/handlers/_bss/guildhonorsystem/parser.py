"""`guildhonorsystem.bss`: the Guild Fame change reasons, benefits and daily pay steps.

    u64 unknown_00 | i64 min_guild_fame | i64 max_guild_fame | u64 war_duration | u64 response_war_duration
    | u64 war_cooldown | u64 war_guild_age | u64 war_online_members
    u32 count | count x (u32 key | str16 description_kr | i64 point | u64 reason_param
                         | u32 key_dup | u32 reason_type)
    u32 count | count x (u32 key | str16 description_kr | i64 point | u64 param_1
                         | u64 param_2 | u32 key_dup | u8 benefit_type)
    u32 count | count x (i64 point | u32 bonus_percent)

No PABR magic and no string table. The lists end at the last byte. That is Layout 4
(client 3402 on). Layouts 1 to 3 store the change reasons as a list of gains and
a list of costs, without text. Layouts 2 and 3 add a list of guild skill costs. In
Layouts 1 and 2 every row starts with an 8-byte address and is padded to 8 bytes,
which are skipped here, and the head ends at `war_cooldown`. Layout 1 ends in a list
of unknown rows and has no benefits and no daily pay steps. A field its layout
does not have is None. Layouts in docs/file-formats/bss/guildhonorsystem_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_structs
from _common.record_reader import RecordReader


FILE_NAME = "guildhonorsystem.bss"
Head = dict[str, int | None]

HEAD_FIELDS = (
    "unknown_00",
    "min_guild_fame",
    "max_guild_fame",
    "war_duration",
    "response_war_duration",
    "war_cooldown",
    "war_guild_age",
    "war_online_members",
)
_HEAD = struct.Struct("<Qqq5Q")
# Layouts 1 and 2: the first six of `HEAD_FIELDS`.
_SHORT_HEAD = struct.Struct("<Qqq3Q")
_U32 = struct.Struct("<I")
_REASON_TAIL = struct.Struct("<qQII")
_BENEFIT_TAIL = struct.Struct("<qQQIB")
_DAILY_INCENTIVE = struct.Struct("<qI")
_DAILY_INCENTIVE_FIELDS = ("point", "bonus_percent")

# Layout 3 rows.
_OLD_REASON = struct.Struct("<IqI")
_OLD_REASON_FIELDS = ("key", "point", "reason_type")
_CONSUME_SKILL = struct.Struct("<I4xq")
_CONSUME_SKILL_FIELDS = ("skill_key", "point")
# Rows of Layouts 1 and 2, without their address and padding.
_ADDRESSED_REASON = struct.Struct("<8xqI4x")
_ADDRESSED_CONSUME_SKILL = struct.Struct("<8xI4xq")
_ADDRESSED_BENEFIT = struct.Struct("<8xqQQB7x")
_ADDRESSED_BENEFIT_FIELDS = ("point", "param_1", "param_2", "benefit_type")
_ADDRESSED_DAILY_INCENTIVE = struct.Struct("<8xqI4x")
_UNKNOWN_ROW = struct.Struct("<8xqIIB7x")
_UNKNOWN_ROW_FIELDS = ("unknown_08", "unknown_10", "unknown_14", "unknown_18")

# The `reason_type` Layout 4 gives the cost of a guild skill, with the skill key as `reason_param`.
CONSUME_SKILL_REASON = 1007
_NO_REASON: dict = dict.fromkeys(("key", "description_kr", "point", "reason_param", "key_dup", "reason_type"))
_NO_BENEFIT: dict = dict.fromkeys(("key", "description_kr", "point", "param_1", "param_2", "key_dup", "benefit_type"))


@dataclass(frozen=True)
class GuildHonorSystem:
    """The head values and the lists, each list in file order."""

    head: Head
    # Gains, costs and guild skill costs as one list, also where the file stores them apart.
    change_reasons: list[dict]
    benefits: list[dict]
    daily_incentives: list[dict]
    # The last list of Layout 1, which no other layout has.
    unknown_list: list[dict] = field(default_factory=list)


def _read_change_reason(reader: RecordReader) -> dict:
    (key,) = reader.unpack(_U32)
    description_kr = reader.text(wide=True)
    point, reason_param, key_dup, reason_type = reader.unpack(_REASON_TAIL)
    return {
        "key": key,
        "description_kr": description_kr,
        "point": point,
        "reason_param": reason_param,
        "key_dup": key_dup,
        "reason_type": reason_type,
    }


def _read_benefit(reader: RecordReader) -> dict:
    (key,) = reader.unpack(_U32)
    description_kr = reader.text(wide=True)
    point, param_1, param_2, key_dup, benefit_type = reader.unpack(_BENEFIT_TAIL)
    return {
        "key": key,
        "description_kr": description_kr,
        "point": point,
        "param_1": param_1,
        "param_2": param_2,
        "key_dup": key_dup,
        "benefit_type": benefit_type,
    }


def _read_list(reader: RecordReader, read_row: Callable[[RecordReader], dict]) -> list[dict]:
    (count,) = reader.unpack(_U32)
    return [read_row(reader) for _ in range(count)]


def _read_old_reasons(reader: RecordReader, row: struct.Struct, fields: Sequence[str]) -> list[dict]:
    """The gains, then the costs, in the shape of a Layout 4 change reason."""
    return [
        {**_NO_REASON, **reason}
        for what in ("gain", "consume")
        for reason in read_counted_structs(reader, row, fields, what)
    ]


def _read_consume_skills(reader: RecordReader, row: struct.Struct) -> list[dict]:
    """The guild skill costs as change reasons, the way Layout 4 stores them."""
    return [
        {**_NO_REASON, "point": skill["point"], "reason_param": skill["skill_key"], "reason_type": CONSUME_SKILL_REASON}
        for skill in read_counted_structs(reader, row, _CONSUME_SKILL_FIELDS, "consume skill")
    ]


def _read_layout_4(reader: RecordReader, head: Head) -> GuildHonorSystem:
    return GuildHonorSystem(
        head,
        change_reasons=_read_list(reader, _read_change_reason),
        benefits=_read_list(reader, _read_benefit),
        daily_incentives=read_counted_structs(reader, _DAILY_INCENTIVE, _DAILY_INCENTIVE_FIELDS, "daily incentive"),
    )


def _read_layout_3(reader: RecordReader, head: Head) -> GuildHonorSystem:
    reasons = _read_old_reasons(reader, _OLD_REASON, _OLD_REASON_FIELDS)
    return GuildHonorSystem(
        head,
        change_reasons=[*reasons, *_read_consume_skills(reader, _CONSUME_SKILL)],
        benefits=_read_list(reader, _read_benefit),
        daily_incentives=read_counted_structs(reader, _DAILY_INCENTIVE, _DAILY_INCENTIVE_FIELDS, "daily incentive"),
    )


def _read_layout_2(reader: RecordReader, head: Head) -> GuildHonorSystem:
    reasons = _read_old_reasons(reader, _ADDRESSED_REASON, _OLD_REASON_FIELDS[1:])
    skills = _read_consume_skills(reader, _ADDRESSED_CONSUME_SKILL)
    benefits = read_counted_structs(reader, _ADDRESSED_BENEFIT, _ADDRESSED_BENEFIT_FIELDS, "benefit")
    return GuildHonorSystem(
        head,
        change_reasons=[*reasons, *skills],
        benefits=[{**_NO_BENEFIT, **benefit} for benefit in benefits],
        daily_incentives=read_counted_structs(
            reader, _ADDRESSED_DAILY_INCENTIVE, _DAILY_INCENTIVE_FIELDS, "daily incentive"
        ),
    )


def _read_layout_1(reader: RecordReader, head: Head) -> GuildHonorSystem:
    return GuildHonorSystem(
        head,
        change_reasons=_read_old_reasons(reader, _ADDRESSED_REASON, _OLD_REASON_FIELDS[1:]),
        benefits=[],
        daily_incentives=[],
        unknown_list=read_counted_structs(reader, _UNKNOWN_ROW, _UNKNOWN_ROW_FIELDS, "unknown row"),
    )


@dataclass(frozen=True)
class HonorLayout:
    """One documented layout. `number` is its Layout N in the doc."""

    number: int
    # The first of `HEAD_FIELDS`, as many as the layout has.
    head: struct.Struct
    read_lists: Callable[[RecordReader, Head], GuildHonorSystem]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    HonorLayout(4, _HEAD, _read_layout_4, (ClientRange(3402),)),
    HonorLayout(3, _HEAD, _read_layout_3, (ClientRange(3387, 3387),)),
    HonorLayout(2, _SHORT_HEAD, _read_layout_2, (ClientRange(3373, 3381),)),
    HonorLayout(1, _SHORT_HEAD, _read_layout_1, (ClientRange(3356, 3364),)),
)


def parse_guildhonorsystem(data: bytes) -> GuildHonorSystem:
    """The whole file. Raises ValueError when under no layout the last list ends at the end of the file."""
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_with(data, layout))


def _parse_with(data: bytes, layout: HonorLayout) -> GuildHonorSystem:
    reader = RecordReader(data, 0, len(data), FILE_NAME)
    # Older layouts have fewer head fields.
    values = dict(zip(HEAD_FIELDS, reader.unpack(layout.head), strict=False))
    system = layout.read_lists(reader, {**dict.fromkeys(HEAD_FIELDS), **values})
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME} lists end at 0x{reader.pos:X}, the file at 0x{len(data):X}")
    return system
