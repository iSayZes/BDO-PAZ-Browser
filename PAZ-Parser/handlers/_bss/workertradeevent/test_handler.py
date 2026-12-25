"""The road events of a worker trade company in both layouts, on small built files."""

from __future__ import annotations

import struct

import pytest

from _common.row_table import ERROR_FIELD
from tests.table_builders import counted_file, file_html, file_records, pabr_file, str16
from .effect import effect_text
from .parser import FILE_NAME, event_descriptions, parse_workertradeevent_records


_HEAD = struct.Struct("<III4q")
_TEXTS = ("\ub3c4\uc801", "\uace0\uc7a5")
_VALUES = ((1, 1, 350_000, 500_000, 300_000, 0, 0), (37, 6, 100_000, 27_000, 0, 0, 0))
_DATA = pabr_file(
    counted_file([_HEAD.pack(*row) + struct.pack("<II", ref, row[0]) for ref, row in enumerate(_VALUES)]), _TEXTS
)
# Layout 1: the same rows with inline texts and no PABR framing.
_BARE_DATA = counted_file(
    [_HEAD.pack(*row) + str16(text) + struct.pack("<I", row[0]) for row, text in zip(_VALUES, _TEXTS, strict=True)]
)


def test_rows_hold_type_chance_values_and_text() -> None:
    first, second = parse_workertradeevent_records(_DATA)
    assert first == {
        "event_key": 1,
        "event_type": 1,
        "event_rate": 350_000,
        "event_value_1": 500_000,
        "event_value_2": 300_000,
        "event_value_3": 0,
        "event_value_4": 0,
        "description_kr": _TEXTS[0],
        "event_key_dup": 1,
    }
    assert (second["event_key"], second["event_type"], second["description_kr"]) == (37, 6, _TEXTS[1])


def test_layout_1_reads_the_same_rows_from_inline_texts() -> None:
    assert parse_workertradeevent_records(_BARE_DATA) == parse_workertradeevent_records(_DATA)


def test_descriptions_are_empty_without_the_file() -> None:
    assert event_descriptions(_BARE_DATA) == {1: _TEXTS[0], 37: _TEXTS[1]}
    assert event_descriptions(None) == {}


@pytest.mark.parametrize(
    ("event_type", "values", "text"),
    [(1, (500_000, 300_000), "50% (\u2264 30%)"), (2, (30_000, 0), "3%"), (4, (10_000, 0), "10,000"), (99, (5, 0), "5")],
)
def test_the_effect_reads_the_values_by_event_type(event_type: int, values: tuple[int, int], text: str) -> None:
    assert effect_text({"event_type": event_type, "event_value_1": values[0], "event_value_2": values[1]}) == text


def test_the_page_names_the_event_type() -> None:
    html = file_html(FILE_NAME, file_records(FILE_NAME, _DATA))
    assert "2 trade events" in html and "Goods break" in html and "Speed down" in html and "35%" in html


@pytest.mark.parametrize("data", [_DATA[:-1], _BARE_DATA[:-1], _BARE_DATA + b"\x00", b""])
def test_a_file_of_another_length_gives_the_error_record(data: bytes) -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_workertradeevent_records(data)
    (record,) = file_records(FILE_NAME, data)
    assert f"{FILE_NAME} could not be parsed" in record[ERROR_FIELD]
