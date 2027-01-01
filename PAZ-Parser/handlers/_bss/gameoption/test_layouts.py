"""Every layout read back from a small built file, and the checks that tell them apart."""

from __future__ import annotations

import struct
from collections.abc import Sequence

import pytest

from bdo_preview import set_handler_client

from .checks import check_values
from .layouts import LAYOUTS, GameOptionLayout
from .parser import parse_gameoption
from .runs import Run, RunField, RunValue


_U32 = struct.Struct("<I")
_PSTR_HEAD = struct.Struct("<BI")
# Values the built files hold; every other field is 0.
_VALUES: dict[str, int | float] = {
    "inn_rental_time": 216000,
    # One rate of 0, as every client that has the list.
    "decrease_drop_rates_count": 1,
    "decrease_drop_rates": 0,
    "password_length_max": 12,
    "reset_awakening_need_exp": 31000000,
    "attack_to_servant_rate": 100000,
    "re_awakening_item_key": 44195,
    "mating_time": 8640,
    "pc_move_tr_send_term": 0.5,
    "client_version": 51,
    "collect_consume_wp": 1,
    "world_chat_condition": 99,
    "day_random_shop_consume_wp": 10,
    "item_market_register_count_per_user": 30,
    # One character key with an item list after it: Layouts 24 and 25 differ only in the width of the key.
    "desert_storm_shielder_character_key_count": 1,
    "desert_storm_shielder_character_keys": 910,
    "resist_desert_count": 1,
    "resist_desert": 16012,
}
_LAYOUT_IDS = [
    f"layout_{layout.number}_{f'client_{layout.clients[0].first}' if layout.clients else 'short'}" for layout in LAYOUTS
]
# A short read is refused on a file that goes on as its long layout does, so it is built on its own below.
_LONG_LAYOUTS = [layout for layout in LAYOUTS if layout.clients]
_LONG_IDS = [name for name, layout in zip(_LAYOUT_IDS, LAYOUTS) if layout.clients]


def _field_bytes(field: RunField, values: dict[str, int | float]) -> bytes:
    """One field: its value from `values` (one entry of a counted array), zeros or an empty array without one."""
    list_count_size = struct.calcsize("<" + field.list_count_fmt) if field.list_fmt else 0
    element = struct.calcsize("<" + field.fmt) + list_count_size
    if field.count.isdigit():
        return b"\0" * element * int(field.count)
    if field.count and field.name not in values:
        return b""
    if field.name in values:
        return struct.pack("<" + field.fmt, values[field.name])
    return b"\0" * element


def _run_bytes(runs: Sequence[Run], values: dict[str, int | float]) -> bytes:
    return b"".join(_field_bytes(field, values) for run in runs for field in run.fields)


def _file(record: bytes, strings: tuple[str, ...] = ("0", "x")) -> bytes:
    """PABR, the record, a string table of wide strings and the trailer."""
    out = b"PABR" + record
    table_start = len(out)
    out += _U32.pack(len(strings))
    for text in strings:
        raw = text.encode("utf-16-le")
        out += _PSTR_HEAD.pack(1, len(raw)) + raw
    return out + struct.pack("<II", table_start, 0)


def _layout_file(layout: GameOptionLayout) -> bytes:
    unread = b"" if layout.is_whole else b"\1\2\3"
    return _file(_run_bytes((layout.head, *layout.runs), _VALUES) + unread)


@pytest.mark.parametrize("layout", _LONG_LAYOUTS, ids=_LONG_IDS)
@pytest.mark.parametrize("client", [None, 1784, 3537, 3561, 3569])
def test_a_built_file_reads_with_its_own_layout(layout: GameOptionLayout, client: int | None) -> None:
    """The values decide, whatever client the folder says it is."""
    set_handler_client(client)
    option = parse_gameoption(_layout_file(layout))

    assert option.body_error == ""
    assert [value.field for value in option.head] == list(layout.head.fields)
    assert [value.field for value in option.runs] == [field for run in layout.runs for field in run.fields]
    read = {
        value.field.name: value.value[0] if isinstance(value.value, tuple) and value.value else value.value
        for value in (*option.head, *option.runs)
    }
    assert {name: read[name] for name in _VALUES if name in read} == {
        name: value for name, value in _VALUES.items() if name in read
    }
    assert option.strings == ("0", "x")


@pytest.mark.parametrize(("client", "has_need_item"), [(3561, True), (3569, False)])
def test_the_fantasy_need_item_is_gone_from_client_3569(client: int, has_need_item: bool) -> None:
    layout = next(layout for layout in LAYOUTS if layout.clients[0].covers(client))
    names = [value.field.name for value in parse_gameoption(_layout_file(layout)).runs]

    assert "fantasy_upgrade_item_success_rate" in names
    for name in ("fantasy_upgrade_need_item_key", "fantasy_upgrade_item_max_count", "fantasy_upgrade_max_success_rate"):
        assert (name in names) is has_need_item, name


def test_layout_8_offsets_are_those_of_the_doc() -> None:
    layout = next(layout for layout in LAYOUTS if layout.clients[0].covers(1784))
    option = parse_gameoption(_layout_file(layout))
    offsets = {value.field.name: value.offset for value in (*option.head, *option.runs)}

    assert offsets["inn_rental_time"] == 0x20
    assert offsets["inn_room_service_time"] == 0x28
    assert offsets["re_awakening_item_key"] == 0xC3
    assert offsets["mating_time"] == 0xDB87


@pytest.mark.parametrize("layout", [layout for layout in LAYOUTS if layout.is_whole][:1])
def test_a_whole_layout_ends_at_the_string_table(layout: GameOptionLayout) -> None:
    """A byte more leaves only the short read of the runs up to `ItemMarket`."""
    record = _run_bytes((layout.head, *layout.runs), _VALUES)
    assert len(parse_gameoption(_file(record)).runs) == sum(len(run.fields) for run in layout.runs)

    option = parse_gameoption(_file(record + b"\1"))
    assert option.runs[-1].field.name == "is_load_master_from_repository"


@pytest.mark.parametrize("layout", [layout for layout in LAYOUTS if not layout.clients and layout.number > 18])
def test_a_live_file_that_moved_past_the_item_market_keeps_its_first_runs(layout: GameOptionLayout) -> None:
    option = parse_gameoption(_file(_run_bytes((layout.head, *layout.runs), _VALUES) + b"\xff" * 64))

    assert option.body_error == ""
    assert [value.field for value in option.runs] == [field for run in layout.runs for field in run.fields]


def test_a_head_without_a_body_keeps_the_head() -> None:
    layout = LAYOUTS[0]
    option = parse_gameoption(_file(_run_bytes((layout.head,), _VALUES) + b"\1\2\3"))

    assert option.runs == ()
    assert "fits no known layout" in option.body_error
    assert [value.field for value in option.head] == list(layout.head.fields)


@pytest.mark.parametrize(
    "data",
    [
        b"XXXX" + _layout_file(LAYOUTS[0])[4:],
        _file(_run_bytes((LAYOUTS[0].head,), _VALUES)[:-1]),
        _file(_run_bytes((LAYOUTS[0].head, *LAYOUTS[0].runs), {})),
    ],
    ids=["bad_magic", "head_past_the_string_table", "all_zero_values"],
)
def test_a_changed_file_raises(data: bytes) -> None:
    with pytest.raises(ValueError):
        parse_gameoption(data)


@pytest.mark.parametrize(
    ("field", "value", "message"),
    [
        (RunField("unknown_04", "4s"), b"\0\0\1\0", "is not all 0"),
        (RunField("mating_time", "Q"), 0, "is 0"),
        (RunField("is_rough_check_to_attack", "B", "", "flag"), 7, "is 7, not a flag"),
        (RunField("once_rate", "f"), 2e-43, "not an option value"),
    ],
)
def test_a_shifted_value_is_refused(field: RunField, value: int | float | bytes, message: str) -> None:
    with pytest.raises(ValueError, match=f"`{field.name}` at 0x10 .*{message}"):
        check_values([RunValue(0x10, struct.calcsize("<" + field.fmt), "", field, value)])
