"""Synthetic charts of clients 1784 and later, and their builder: one animation, one package with one action and its element, every other list empty."""

from __future__ import annotations

import struct

import pytest

from _common.string_hash import ascii_key_hash
from _paac.actionchart.transitions import condition_text, transition_text
from _paac.conditions import QUEST_IN_PROGRESS_KIND, QUEST_STATE_KIND, decode_extra_condition, operator_text
from _paac.element_fields import element_parameter_fields
from _paac.element_parameters import (
    PARAMETERS_1784, PARAMETERS_2919, PARAMETERS_3258, PARAMETERS_LIVE, ParameterTable,
)
from _paac.layouts import LAYOUT_18, LAYOUT_23, LAYOUT_33, LAYOUT_36, LAYOUT_38, LAYOUT_39, ChartLayout
from _paac.parser import parse_chart
from _paac.records import chart_records

_STRINGS = ["", "WAIT", "Ani_Wait", "test/chart", "Test_Func"]
_EMPTY, _WAIT, _ANI_WAIT, _PATH, _FUNC = range(len(_STRINGS))
# The layouts between these have tests of their own in test_later_layouts.py.
_LAYOUTS = pytest.mark.parametrize(
    "layout", [LAYOUT_39, LAYOUT_33, LAYOUT_23, LAYOUT_18], ids=lambda layout: f"layout{layout.number}"
)
# Every list item of the synthetic elements: a value on clip frames 14 to 30.
_ITEM = (4, 14, 30)


def _animation(layout: ChartLayout) -> bytes:
    """`Ani_Wait` with one zero Animation Event, whose size tells Layouts 18 and 23 apart."""
    names = struct.pack("<I", 0) + (struct.pack("<I", _EMPTY) if layout.group_strings else b"")
    names += struct.pack("<II", _ANI_WAIT, _EMPTY)
    return names + struct.pack("<HBBI", 0, 0, 0, 1) + bytes(layout.animation_event_size)


def _head(layout: ChartLayout, events: list[bytes], conditions: tuple[bytes, ...] = ()) -> bytes:
    body = struct.pack("<BQ", 1, 1) + _animation(layout)  # uses_shared_tables, one animation
    body += struct.pack("<III", 0, 0, 0)                 # List Block
    body += struct.pack("<QQQQQ", 0, 0, 0, 0, 0)         # skeletons, pairs, mesh groups, effects, keyed entries
    body += struct.pack("<QIIBI", 0, _EMPTY, 0, 0, 0)    # unknown rows and the names after them
    body += bytes(layout.slot_count)                     # no slot
    body += struct.pack("<BQ", 0, len(conditions)) + b"".join(conditions)  # no hit parts, then the conditions
    return body + struct.pack("<I", len(events)) + b"".join(events)


def _record(layout: ChartLayout, values: bytes) -> bytes:
    """An Element Record: two names, an empty Condition Set, (Layout 18) a u32, then the values."""
    record = struct.pack("<IIII", _FUNC, _EMPTY, 0, 0)
    record += struct.pack("<I", 0) if layout.record_set_u32 else b""
    return record + struct.pack("<B", len(values)) + values


def _element(layout: ChartLayout, parameters: bytes | None = None, records: tuple[bytes, ...] = ()) -> bytes:
    """`WAIT`, its first item list empty and one item in each other list. The parameters are zeros when none are given."""
    if parameters is None:
        parameters = bytes(layout.parameters[0].size)
    names = struct.pack("<13I", _WAIT, _ANI_WAIT, *(_EMPTY,) * 11)
    middle = struct.pack("<I", 0) if layout.element_u32_34 else b""
    middle += struct.pack("<I", _EMPTY) * layout.element_string_count
    middle += struct.pack("<Q", len(records)) + b"".join(records)
    for index, items in enumerate(layout.element_items):
        count = 0 if index == 0 else 1
        middle += struct.pack("<I" if layout.has_wide_item_counts else "<H", count) + items.item.pack(*_ITEM) * count
    return names + middle + struct.pack("<Q", len(parameters)) + parameters


def _action(first_data: bytes, second_data: bytes, transitions: tuple[int, ...], rows_a: tuple[bytes, ...]) -> bytes:
    """`WAIT` with the transition indexes, the Action Rows A and the two data blocks given, every other list empty."""
    head = struct.pack(f"<IQ{len(transitions)}i", ascii_key_hash("WAIT"), len(transitions), *transitions)
    head += struct.pack("<QQQ", 0, 0, len(rows_a)) + b"".join(rows_a) + struct.pack("<QQII", 0, 0, 0, 0)
    return head + struct.pack("<Q", len(first_data)) + first_data + struct.pack("<HQ", 0, len(second_data)) + second_data


def _chart(
    layout: ChartLayout,
    *,
    with_element: bool = True,
    parameters: bytes | None = None,
    records: tuple[bytes, ...] = (),
    first_data: bytes = b"",
    second_data: bytes = b"",
    events: list[bytes] | None = None,
    conditions: tuple[bytes, ...] = (),
    transitions: tuple[int, ...] = (),
    rows_a: tuple[bytes, ...] = (),
) -> bytes:
    flag = 0 if with_element else 1
    package = struct.pack("<IBBI", ascii_key_hash("test/chart"), flag, flag, _PATH) + struct.pack("<10I", *(_WAIT,) * 10)
    package += struct.pack("<H", 0) + bytes(layout.package_header_u8_count) + struct.pack("<I", 0)
    package += struct.pack("<QQQQ", 0, 0, 0, 1)
    package += _action(first_data, second_data, transitions, rows_a)
    package += (_element(layout, parameters, records) if with_element else b"") + bytes(60)
    head = _head(layout, events or [], conditions)
    body = b"PABR" + struct.pack("<I", 1) + head + struct.pack("<Q", 1) + package + struct.pack("<I", 1)
    table = struct.pack("<I", len(_STRINGS)) + b"".join(
        struct.pack("<BI", 0, len(text)) + text.encode("ascii") for text in _STRINGS
    )
    return body + table + struct.pack("<II", len(body), 0)


def _event(event_type: int, fields: bytes, base_size: int = 7) -> bytes:
    """A Frame Event with no Condition Set."""
    return struct.pack("<BIQ", event_type, _EMPTY, base_size) + struct.pack("<f", 1.0) + bytes(base_size - 4) + fields


# Layout 23 has the items and Element Parameters of Layout 24. Its Set Battle FX tells them apart.
_TELLING_EVENTS = {23: [_event(0xA1, bytes(16))]}


@_LAYOUTS
def test_each_layout_reads_its_own_chart(layout: ChartLayout) -> None:
    chart = parse_chart(_chart(layout, events=_TELLING_EVENTS.get(layout.number)), "test.paac")
    assert chart.layout == layout.number
    [record] = chart_records(chart, [])
    assert (record["action_name"], record["animation"], record["package_path"]) == ("WAIT", "Ani_Wait", "test/chart")


def test_a_chart_that_ends_early_fits_no_layout() -> None:
    data = _chart(LAYOUT_38)
    table_start = struct.unpack_from("<I", data, len(data) - 8)[0]
    # Drop 4 bytes of the package tail and move the trailer with them.
    broken = data[: table_start - 8] + data[table_start - 4 : -8] + struct.pack("<II", table_start - 4, 0)
    with pytest.raises(ValueError, match="Layout 38"):
        parse_chart(broken, "test.paac")


@_LAYOUTS
def test_each_layout_reads_its_element_records(layout: ChartLayout) -> None:
    records = (_record(layout, b""), _record(layout, bytes([1, 2])))
    chart = parse_chart(_chart(layout, records=records, events=_TELLING_EVENTS.get(layout.number)), "test.paac")
    assert chart.layout == layout.number
    [record] = chart_records(chart, [])
    assert [(item["unknown_str_ref_00"], item["values"]) for item in record["records"]] == [("Test_Func", []), ("Test_Func", [1, 2])]


def test_an_element_names_the_guard_type_and_its_frames() -> None:
    [record] = chart_records(parse_chart(_chart(LAYOUT_38), "test.paac"), [])
    assert record["camera_rotation_items"] == []
    assert record["guard_items"] == [{"guard_type": 4, "start_frame": 14, "end_frame": 30}]
    assert record["unknown_third_items"] == [{"unknown_00": 4, "start_frame": 14, "end_frame": 30}]


def test_a_layout_23_element_has_no_item_lists() -> None:
    [record] = chart_records(parse_chart(_chart(LAYOUT_23), "test.paac"), [])
    assert "guard_items" not in record


_ATTACK_CATCH = struct.pack("<IIIIQIIB", _EMPTY, _EMPTY, _EMPTY, 0, 0, _EMPTY, _EMPTY, 1)
_MODEL_ANIMATION = struct.pack("<II5I", _EMPTY, _EMPTY, 0, 0, 0, 0, 0)
# Type -> (Layout 18 fields, Layout 38 fields) of readers that differ between the two layouts.
_CHANGED_EVENTS = {
    0x04: (_ATTACK_CATCH, _ATTACK_CATCH + struct.pack("<H", 0x16F5)),
    0x14: (struct.pack("<I", _FUNC), struct.pack("<IH2H", _FUNC, 2, 0x16F5, 0x16F6)),
    0x6C: (struct.pack("<I", 1), struct.pack("<fIB", 30.0, 0, 1)),
    0x8C: (_MODEL_ANIMATION, _MODEL_ANIMATION + b"\x01"),
    0xA1: (bytes(12) + struct.pack("<I", 3), bytes(12) + struct.pack("<If", 3, 0.5)),
}


@pytest.mark.parametrize("layout", [LAYOUT_38, LAYOUT_18], ids=lambda layout: f"layout{layout.number}")
def test_layouts_18_and_38_read_their_own_frame_event_fields(layout: ChartLayout) -> None:
    side = 0 if layout is LAYOUT_18 else 1
    events = [_event(kind, fields[side]) for kind, fields in _CHANGED_EVENTS.items()]
    chart = parse_chart(_chart(layout, events=events), "test.paac")
    assert (chart.layout, chart.events.count) == (layout.number, len(events))


@pytest.mark.parametrize(("layout", "key_format"), [(LAYOUT_39, "I"), (LAYOUT_38, "H")], ids=["layout39", "layout38"])
def test_the_order_events_have_the_character_key_width_of_their_layout(layout: ChartLayout, key_format: str) -> None:
    order = struct.pack(f"<IH2{key_format}", _FUNC, 2, 60177, 60208)
    events = [_event(kind, order) for kind in (0x14, 0x15, 0x16)]
    chart = parse_chart(_chart(layout, events=events), "test.paac")
    assert (chart.layout, chart.events.count) == (layout.number, len(events))


def test_layout_39_reads_the_frame_event_types_after_0xab() -> None:
    events = [_event(0xAE, b""), _event(0xB2, struct.pack("<I", 1)), _event(0xB3, struct.pack("<I", _FUNC))]
    chart = parse_chart(_chart(LAYOUT_39, events=events), "test.paac")
    assert (chart.layout, chart.events.count) == (39, len(events))


def test_layout_36_reads_the_1784_attack_catch_and_sound_fields() -> None:
    # A Sound event (0x32) is a data block, as on client 1784. Sound Kill (0x30) is Layout 38's u8.
    events = [_event(0x04, _ATTACK_CATCH), _event(0x32, struct.pack("<Q", 2) + b"\x01\x02"), _event(0x30, b"\x01")]
    chart = parse_chart(_chart(LAYOUT_36, events=events), "test.paac")
    assert (chart.layout, chart.events.count) == (36, len(events))


def test_layout_33_reads_the_1784_effect_and_casting_fields() -> None:
    effect = struct.pack("<IIQ", _EMPTY, _EMPTY, 0)  # Effect Data with no parameters
    events = [_event(0x06, effect + b"\x00\x00"), _event(0x6C, struct.pack("<I", 1)), _event(0x14, struct.pack("<IH", _FUNC, 0))]
    chart = parse_chart(_chart(LAYOUT_33, events=events), "test.paac")
    assert (chart.layout, chart.events.count) == (33, len(events))


def test_layout_23_reads_the_order_and_sound_kill_fields() -> None:
    events = [_event(0x14, struct.pack("<IH", _FUNC, 0)), _event(0x30, b"\x01"), _event(0x8C, _MODEL_ANIMATION)]
    events += _TELLING_EVENTS[23]
    chart = parse_chart(_chart(LAYOUT_23, events=events), "test.paac")
    assert (chart.layout, chart.events.count) == (23, len(events))


_PARAMETER_VALUES = {
    "rotation": -1.5, "skill_no": 1234, "apply_sp": 100, "sp_use_type": 1,
    "start_frame": 14, "end_frame": 290, "animation_speed": 1.5, "stamina_speed": 0.5,
    "damage_rate": 0.75, "attack_absorb_amount": 20, "attack_absorb_second_amount": 1, "need_combine_wave_point": 10000,
    "social_action_key": 48, "battle_aimed_action_type": 2, "add_pv": 30,
}


def _parameters(table: ParameterTable, size: int | None = None) -> bytes:
    """Zero Element Parameters of the table's size with the `_PARAMETER_VALUES` fields written in."""
    block = bytearray(size or table.size)
    if table.constant is not None:
        offset, value = table.constant
        block[offset] = value
    offsets = {name: (kind, offset) for name, kind, offset in table.fields}
    for name, value in _PARAMETER_VALUES.items():
        kind, offset = offsets[name]
        stored = round(value * 100) if name in table.percent_fields else value
        struct.pack_into(f"<{kind}", block, offset, stored)
    return bytes(block)


@_LAYOUTS
def test_each_layout_names_its_element_parameters(layout: ChartLayout) -> None:
    [record] = chart_records(parse_chart(_chart(layout, parameters=_parameters(layout.parameters[0])), "test.paac"), [])
    assert {field: record[field] for field in _PARAMETER_VALUES} == _PARAMETER_VALUES


@pytest.mark.parametrize("table", [PARAMETERS_LIVE, PARAMETERS_3258, PARAMETERS_2919], ids=lambda table: str(table.size))
def test_the_newest_layout_names_the_fields_of_each_later_parameter_size(table: ParameterTable) -> None:
    fields = element_parameter_fields(_parameters(table), LAYOUT_39.parameters)
    assert {field: fields[field] for field in _PARAMETER_VALUES} == _PARAMETER_VALUES


def test_parameters_that_mean_none_are_none() -> None:
    block = bytearray(_parameters(PARAMETERS_LIVE))
    for name, kind, offset in PARAMETERS_LIVE.fields:
        if name in ("skill_no", "apply_sp", "end_frame"):
            struct.pack_into(f"<{kind}", block, offset, -1 if name == "end_frame" else 0)
    fields = element_parameter_fields(bytes(block), LAYOUT_39.parameters)
    assert (fields["skill_no"], fields["apply_sp"], fields["end_frame"]) == (None, None, None)


def test_parameters_of_another_size_stay_hex() -> None:
    parameters = _parameters(LAYOUT_38.parameters[0], size=PARAMETERS_1784.size)
    [record] = chart_records(parse_chart(_chart(LAYOUT_38, parameters=parameters), "test.paac"), [])
    assert "apply_sp" not in record
    assert record["unknown_parameters"] == parameters.hex()


_GROUP_KEY = 0x4F383718
_ACTION_DATA = struct.pack("<fffI", 150.0, 150.0, 30.0, 0)


def _linked_records(layout: ChartLayout, elements: list[dict]) -> list[dict]:
    """A class chart action that links to element 1 of `_GROUP_KEY`.

    Without an element or event, Layouts 18 and 22 are the same bytes.
    """
    link = struct.pack("<IIII", 1, 0, 2, _GROUP_KEY) + bytes(layout.element_link_size - 16)
    chart = parse_chart(_chart(layout, with_element=False, first_data=_ACTION_DATA, second_data=link), "test.paac")
    return chart_records(chart, [], {_GROUP_KEY: elements})


@_LAYOUTS
def test_a_class_chart_action_reads_its_element_link(layout: ChartLayout) -> None:
    [record] = _linked_records(layout, [])
    fields = ("element_index", "weapon_type", "element_group_key")
    assert tuple(record[field] for field in fields) == (1, 2, _GROUP_KEY)


@_LAYOUTS
def test_each_layout_names_the_action_data(layout: ChartLayout) -> None:
    [record] = _linked_records(layout, [])
    assert (record["move_speed"], record["frame_count"]) == (150.0, 30.0)


@_LAYOUTS
def test_a_class_chart_action_takes_the_element_its_link_points_at(layout: ChartLayout) -> None:
    elements = [
        {"action_name": "RUN", "animation": "Ani_Run", "apply_sp": 5},
        {"action_name": "WAIT", "animation": "Ani_Wait", "apply_sp": 7},
    ]
    [record] = _linked_records(layout, elements)
    assert (record["action_name"], record["animation"], record["apply_sp"]) == ("WAIT", "Ani_Wait", 7)


def test_a_link_to_an_element_of_another_action_is_dropped() -> None:
    [record] = _linked_records(LAYOUT_39, [{"action_name": "RUN", "animation": "Ani_Run"}] * 2)
    assert record["animation"] == ""
    assert "apply_sp" not in record


# Quest chain 21117, quest 1: the packed quest key `86653`.
_QUEST_KEY = (1 << 16) | 21117
_QUEST_STRINGS = {"questState": "Quest {quest} state {operator} {value}", "questInProgress": "Quest {quest} in progress"}


def _condition_record(entries: tuple[bytes, ...]) -> bytes:
    """A Condition Record leading to `WAIT`: no Byte Sets, one Condition Set with the Extra Conditions given."""
    condition_set = struct.pack("<IIQ", 0, 1, len(entries)) + b"".join(entries)
    return struct.pack("<BB", 0, 1) + condition_set + struct.pack("<IIBQ", _WAIT, _EMPTY, 0, 0)


def _extra_condition(kind: int, operand: int, operator: int, value: int) -> bytes:
    return struct.pack("<B3xIB3xI", kind, operand, operator, value)


@_LAYOUTS
def test_each_layout_reads_an_action_s_transitions(layout: ChartLayout) -> None:
    entry = _extra_condition(QUEST_STATE_KIND, _QUEST_KEY, 0, 4)
    data = _chart(layout, conditions=(_condition_record(()), _condition_record((entry,))), transitions=(1, 0))
    [record] = chart_records(parse_chart(data, "test.paac"), [])
    assert record["transition_indexes"] == [1, 0]
    first, second = record["transitions"]
    assert (first["index"], first["target_action"], second["index"]) == (1, "WAIT", 0)
    [condition] = first["sets"][0]["extra_condition_list"]
    assert (condition["kind"], condition["operand"], condition["operator"], condition["value"]) == (0x61, _QUEST_KEY, 0, 4)


def test_an_index_past_the_chart_s_records_has_no_transition() -> None:
    [record] = chart_records(parse_chart(_chart(LAYOUT_18, transitions=(5,)), "test.paac"), [])
    assert (record["transition_indexes"], record["transitions"]) == ([5], [])


def test_a_quest_state_condition_reads_quest_chain_quest_operator_and_state() -> None:
    text = condition_text(decode_extra_condition(_extra_condition(QUEST_STATE_KIND, _QUEST_KEY, 5, 2)), _QUEST_STRINGS)
    assert text.startswith("Quest ") and text.endswith("(21117, 1) state <= 2")


def test_a_quest_in_progress_condition_ignores_operator_and_value() -> None:
    text = condition_text(decode_extra_condition(_extra_condition(QUEST_IN_PROGRESS_KIND, _QUEST_KEY, 1, 9)), _QUEST_STRINGS)
    assert text.endswith("(21117, 1) in progress")


def test_an_unnamed_kind_shows_its_raw_fields() -> None:
    assert condition_text(decode_extra_condition(_extra_condition(0x25, 7, 0, 3)), _QUEST_STRINGS) == "0x25(7, 0, 3)"
    assert operator_text(9) == "op9"


def test_a_transition_without_extra_conditions_shows_its_target_alone() -> None:
    transition = {"target_action": "WAIT", "sets": [{"condition_list": [1], "extra_condition_list": []}]}
    assert transition_text(transition, _QUEST_STRINGS) == "WAIT"
