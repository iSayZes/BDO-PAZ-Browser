"""Every layout reads back from a small built file, through the parser and the handler."""

from __future__ import annotations

import struct
from typing import Any

import pytest

from bdo_models import PazEntry
from _common.quest.dialog_key import split_dialog_key
from _common.quest.reward_entry import REWARD_FAMILY_STAT, REWARD_ITEM, RewardEntryLayout

from .fields import DialogKeys, EntryList, Fixed, LinkGroups, QuestPart, Rewards, TextLists, Texts, ValueList
from .handler import QuestDbssHandler, quest_offset_handler
from .layouts import LAYOUTS, QuestLayout
from .parser import build_quest_icon_index, build_quest_index, parse_quest_record


_FOLDER = "gamecommondata/binary"
_NO_LIFE_SKILL = 15
_NO_STAT = 16
# Past the 2016 members at the front of a Reward Entry.
_CHARACTER_STAT_AFTER_HEAD = 0x0B
_FAMILY_STAT_AFTER_HEAD = 0x3C
_HP_TYPE = 2
_HP_OFFSET = 0x0C
_HP = 40.0
# Packed IDs: (quest_id << 16) | quest_chain_id.
_FIRST_ID = (4 << 16) | 343
_SECOND_ID = (1 << 16) | 1003
_ICON = "Icon/Quest/343_2.dds"
_GROWTH_PASS_ICON = "Icon/Quest/GrowthPass_Gather_20.dds"
_REPETITION = 6

# The values the tests look at; every other field gets its place in the file.
_VALUES: dict[str, Any] = {
    "accept_dialog_key": 102689,
    "complete_dialog_key": 102690,
    "condition_script": "clearquest(343,4);",
    "action_script": "collectKnowledge(5706);",
    "objective_text_kr": "미스틱의 자질 습득하기;",
    "title_kr": "세상에 일어날 파란",
    "quest_category": _REPETITION,
    "repeat_day": 7,
    "icon_path": _ICON,
    "growth_pass_icon_path": "",
    "period": [1749718800, 1752138000],
    "period_texts": ["NAEU;2025/06/12-09:00;2025/07/10-09:00"],
    "region_keys": [1692, 1724],
    "accept_dialog_conditions": ["checkclass(7);"],
    "accept_dialog_texts_kr": ["반하"],
    "contents_group_hashes": [0xFEED568F],
    "adventurer_notes": [
        {"service_resource_type": 7, "links": [{"url": "https://example.com/notes", "author": "notes"}]}
    ],
    "complete_remove_items": [{"item_key": 9260, "item_count": 1}],
    "positions": [{"x": 1.0, "y": 2.0, "z": 3.0, "radius": 1000.0}],
}


def _text(text: str, *, wide: bool = True) -> bytes:
    return struct.pack("<Q", len(text)) + text.encode("utf-16-le" if wide else "ascii")


def _counted(entries: list[bytes]) -> bytes:
    return struct.pack("<I", len(entries)) + b"".join(entries)


def _entry(layout: RewardEntryLayout, reward_type: int, *, item_key: int = 0, item_count: int = 0, hp: float = 0.0) -> bytes:
    """One Reward Entry; `hp` sets an HP Family stat."""
    head = layout.head.pack(reward_type, 0, 0, 0, _NO_LIFE_SKILL, 0, item_key, item_count, 0, 0)
    entry = bytearray(head + bytes(layout.tail.size))
    family_stat = len(head) + _FAMILY_STAT_AFTER_HEAD
    struct.pack_into("<I", entry, len(head) + _CHARACTER_STAT_AFTER_HEAD, _NO_STAT)
    struct.pack_into("<I", entry, family_stat, _HP_TYPE if hp else _NO_STAT)
    struct.pack_into("<f", entry, family_stat + _HP_OFFSET, hp)
    return bytes(entry)


def _rewards(layout: RewardEntryLayout) -> bytes:
    """An item and a Family stat, one item to pick, one season item, then the vendor value."""
    return b"".join((
        _counted([_entry(layout, REWARD_ITEM, item_key=55, item_count=1), _entry(layout, REWARD_FAMILY_STAT, hp=_HP)]),
        _counted([_entry(layout, REWARD_ITEM, item_key=184, item_count=2)]),
        _counted([_entry(layout, REWARD_ITEM, item_key=56467, item_count=1)]),
        struct.pack("<q", 1500),
    ))


def _fixed(part: Fixed, values: dict[str, Any], position: int) -> bytes:
    """The part's values; a field without one holds `position` plus its place, so a swap shows."""
    defaults = {name: (position + place) % 251 for place, name in enumerate(part.names)}
    return struct.pack(f"<{part.format}", *({**defaults, **values}[name] for name in part.names))


def _part(part: QuestPart, values: dict[str, Any], position: int) -> bytes:
    match part:
        case Fixed():
            return _fixed(part, values, position)
        case DialogKeys():
            return b"".join(struct.pack("<IH", *split_dialog_key(values[name])) for name in part.names)
        case Texts():
            return b"".join(_text(values.get(name, name), wide=part.wide) for name in part.names)
        case TextLists():
            return b"".join(_counted([_text(text) for text in values.get(name, [])]) for name in part.names)
        case ValueList():
            return _counted([struct.pack(f"<{part.format}", value) for value in values[part.name]])
        case EntryList():
            return _counted([_fixed(part.entry, entry, 0) for entry in values[part.name]])
        case LinkGroups():
            return _counted([
                struct.pack("<B", group["service_resource_type"])
                + _counted([_text(link["url"], wide=False) + _text(link["author"]) for link in group["links"]])
                for group in values[part.name]
            ])
        case Rewards():
            return _rewards(part.entry)
    raise TypeError(part)


def _record(layout: QuestLayout, packed_quest_id: int, **changes: Any) -> bytes:
    values = {**_VALUES, "packed_quest_id": packed_quest_id, "packed_quest_id_echo": packed_quest_id, **changes}
    return b"".join(_part(part, values, 10 * number) for number, part in enumerate(layout.parts))


def _quest_file(*records: bytes) -> bytes:
    return _counted(list(records))


def _layout(number: int) -> QuestLayout:
    return next(layout for layout in LAYOUTS if layout.number == number)


_EVERY_LAYOUT = pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout{layout.number}")


@_EVERY_LAYOUT
def test_a_layout_reads_its_own_file(layout: QuestLayout) -> None:
    data = _quest_file(_record(layout, _FIRST_ID), _record(layout, _SECOND_ID))

    index = build_quest_index(data)
    first, second = (parse_quest_record(data, index, row) for row in range(len(index)))

    assert index.layout == layout
    assert index.packed_quest_ids == [_FIRST_ID, _SECOND_ID]
    assert (first["quest_chain_id"], first["quest_id"]) == (343, 4)
    stored = {name: value for name, value in _VALUES.items() if name in layout.names}
    assert {name: first[name] for name in stored} == stored
    assert [r["item_key"] for r in first["base_rewards"]] == [55, 0]
    assert [r["item_key"] for r in first["select_rewards"]] == [184]
    assert [r["item_key"] for r in first["season_rewards"]] == [56467]
    assert first["reward_sell_price"] == 1500
    assert first["family_stats"] == [{"entry": 1, "type": _HP_TYPE, "label": "HP", "value": _HP}]
    assert first["offset"] + first["size"] == second["offset"]
    assert second["offset"] + second["size"] == len(data)


@_EVERY_LAYOUT
def test_a_field_a_layout_does_not_store_is_none(layout: QuestLayout) -> None:
    data = _quest_file(_record(layout, _FIRST_ID))
    record = parse_quest_record(data, build_quest_index(data), 0)
    every_name = frozenset().union(*(other.names for other in LAYOUTS))

    assert {name for name in every_name if record[name] is None} == every_name - layout.names


@_EVERY_LAYOUT
def test_the_icon_index_falls_back_to_the_growth_pass_icon(layout: QuestLayout) -> None:
    data = _quest_file(
        _record(layout, _FIRST_ID),
        _record(layout, _SECOND_ID, icon_path="", growth_pass_icon_path=_GROWTH_PASS_ICON),
        _record(layout, _SECOND_ID + 1, icon_path=""),
    )

    icons = build_quest_icon_index(data)

    assert list(icons) == [_FIRST_ID, _SECOND_ID]
    assert icons[_FIRST_ID].endswith("343_2.dds")
    assert icons[_SECOND_ID].endswith("growthpass_gather_20.dds")


def test_two_copies_of_the_quest_id_must_agree() -> None:
    data = _quest_file(_record(_layout(18), _FIRST_ID, packed_quest_id_echo=_SECOND_ID))

    with pytest.raises(ValueError, match=f"Layout 18: .*holds the IDs {_FIRST_ID} and {_SECOND_ID}"):
        build_quest_index(data)


def test_bytes_after_the_last_record_fit_no_layout() -> None:
    data = _quest_file(_record(_layout(1), _FIRST_ID)) + b"\x00"

    with pytest.raises(ValueError, match="Layout 1: quest.dbss records end at"):
        build_quest_index(data)


@pytest.mark.parametrize(("number", "name"), [(9, "OceanLife"), (8, "Repetition"), (1, "Repetition")])
def test_handler_names_quest_types_by_the_enum_of_the_client(number: int, name: str) -> None:
    """With no string table the name is the enum name, and 6 changed its meaning on client 2498."""
    data = _quest_file(_record(_layout(number), _FIRST_ID))
    entry = PazEntry("", f"{_FOLDER}/quest.dbss", 0, 0, 0, 0, 0)

    (record,) = QuestDbssHandler().get_records(data, entry, {})

    assert record["quest_category"] == _REPETITION
    assert record["quest_type_name"] == name


def test_handler_shows_the_korean_title_without_a_loc_text() -> None:
    data = _quest_file(_record(_layout(18), _FIRST_ID))
    entry = PazEntry("", f"{_FOLDER}/quest.dbss", 0, 0, 0, 0, 0)

    (record,) = QuestDbssHandler().get_records(data, entry, {})

    assert record["title"] == _VALUES["title_kr"]


def test_the_offset_file_lists_where_each_record_sits() -> None:
    records = [_record(_layout(1), _FIRST_ID), _record(_layout(1), _SECOND_ID)]
    data = _quest_file(*records)
    index = build_quest_index(data)
    rows = [
        struct.pack("<III", quest_id, start, len(record))
        for quest_id, start, record in zip(index.packed_quest_ids, index.record_starts, records, strict=True)
    ]
    offsets = b"PABR" + _counted(rows) + bytes(12)
    entry = PazEntry("", f"{_FOLDER}/questoffset.dbss", 0, 0, 0, 0, 0)

    listed = quest_offset_handler().get_records(offsets, entry, {})

    parsed = [parse_quest_record(data, index, row) for row in range(len(index))]
    assert [(row["packed_quest_id"], row["data_offset"], row["data_size"]) for row in listed] == [
        (record["packed_quest_id"], record["offset"], record["size"]) for record in parsed
    ]


@pytest.mark.parametrize(
    ("number", "changes", "text"),
    [
        (18, {}, "2025-06-12 09:00 - 2025-07-10 09:00 UTC"),
        (15, {}, "NAEU: 2025-06-12 09:00 - 2025-07-10 09:00"),
        (18, {"period": []}, None),
        (13, {}, None),
    ],
    ids=["unix-times", "region-texts", "no-period", "not-stored"],
)
def test_handler_shows_when_a_quest_can_be_taken(number: int, changes: dict[str, Any], text: str | None) -> None:
    data = _quest_file(_record(_layout(number), _FIRST_ID, **changes))
    entry = PazEntry("", f"{_FOLDER}/quest.dbss", 0, 0, 0, 0, 0)
    handler = QuestDbssHandler()

    (record,) = handler.get_records(data, entry, {})
    html = handler.render_data_page(data, entry, {}, page=0, page_size=1)

    assert record["period_text"] == text
    assert text is None or text in html


def test_handler_folds_the_other_regions_of_a_period() -> None:
    periods = ["JP;2025/06/12-09:00;2025/07/10-09:00", *_VALUES["period_texts"]]
    data = _quest_file(_record(_layout(15), _FIRST_ID, period_texts=periods))
    entry = PazEntry("", f"{_FOLDER}/quest.dbss", 0, 0, 0, 0, 0)

    html = QuestDbssHandler().render_data_page(data, entry, {}, page=0, page_size=1)

    assert "JP: 2025-06-12 09:00 - 2025-07-10 09:00" in html
    assert "+1" in html
