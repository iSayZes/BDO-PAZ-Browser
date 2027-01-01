from __future__ import annotations

import struct
from dataclasses import replace
from itertools import product
from typing import Any

import pytest

from bdo_models import PazEntry
from bdo_preview import set_handler_client
from tests.framework import HandlerCase, HandlerResult, RangeTest, SchemaTest, case_id, run_case

from _common.skill import skill_key
from _bss.skillquickslotinfo.parser import CLASS_ROW_SIZE, FILE_NAME as QUICK_SLOT_FILE, class_row_count
from .handler import InstanceDungeonSkillInfoBssHandler
from .parser import FILE_NAME, LAYOUTS, SLOT_COUNT, ClassRowLayout, SkillEntry, SkillList, parse_instancedungeonskillinfo


_ERROR_FIELD = "_error"
_TAMER = 16
_LEVEL = 1

CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={QUICK_SLOT_FILE: QUICK_SLOT_FILE},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["class", "skill"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=["class_type", "class", "slot_table", "slot", "skill_key", "skill_no", "skill", "skill_level", "quick_view_icons", "description_kr"]),
        RangeTest(col="slot", min_val=0, max_val=SLOT_COUNT - 1),
    ],
)


@pytest.fixture(scope="module")
def skill_info_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_instancedungeonskillinfo_bss(spec: Any, skill_info_result: HandlerResult) -> None:
    skill_info_result.check(spec)


def test_live_file_parses(skill_info_result: HandlerResult) -> None:
    errors = [r[_ERROR_FIELD] for r in skill_info_result.records if _ERROR_FIELD in r]
    assert not errors, errors


_NEWEST = LAYOUTS[0]


def _pabr_file(
    lists: dict[tuple[int, int, int], list[int]],
    entries: list[tuple[int, int, bytes]],
    layout: ClassRowLayout = _NEWEST,
    descriptions: dict[int, str] | None = None,
) -> bytes:
    """A file of `layout` with the given lists, by table, class type and slot, and skill entries."""
    body = bytearray(b"PABR")
    for address in product(range(layout.slot_table_count), layout.class_types, range(SLOT_COUNT)):
        keys = lists.get(address, [])
        body += struct.pack(f"<Q{len(keys)}I", len(keys), *keys)
    body += struct.pack("<I", len(entries))
    for skill_no, skill_level, values in entries:
        body += struct.pack("<HHI", skill_no, skill_level, len(values)) + values
    if descriptions is not None:
        body += struct.pack("<I", len(descriptions))
        body += b"".join(struct.pack("<HHI", skill_no, _LEVEL, ref) for ref, skill_no in enumerate(descriptions))
    texts = [text.encode("utf-16-le") for text in (descriptions or {}).values()]
    strings = b"".join(struct.pack("<BI", 1, len(raw)) + raw for raw in texts)
    return bytes(body + struct.pack("<I", len(texts)) + strings + struct.pack("<II", len(body), 0))


def test_lists_and_entries_read_in_file_order() -> None:
    keys = [skill_key(17055, _LEVEL), skill_key(17501, _LEVEL)]
    data = _pabr_file({(1, _TAMER, 0): keys}, [(17055, _LEVEL, bytes([2])), (17054, _LEVEL, bytes([1, 2]))])
    parsed = parse_instancedungeonskillinfo(data)
    assert parsed.lists == (SkillList(1, _TAMER, 0, tuple(keys)),)
    assert parsed.entries == (SkillEntry(17055, _LEVEL, (2,)), SkillEntry(17054, _LEVEL, (1, 2)))


def test_a_short_class_row_count_fails() -> None:
    data = _pabr_file({}, [])
    truncated = data[: 4 + 8] + data[-12:-8] + struct.pack("<I", 4 + 8) + data[-4:]
    with pytest.raises(ValueError):
        parse_instancedungeonskillinfo(truncated)


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout_{layout.number}")
def test_each_layout_reads_its_class_rows(layout: ClassRowLayout) -> None:
    keys = [skill_key(17055, _LEVEL)]
    last_table, last_class = layout.slot_table_count - 1, layout.class_types[-1]
    descriptions = {17055: "바운드", 17054: "경직"} if layout.has_descriptions else None
    data = _pabr_file({(last_table, last_class, 0): keys}, [(17055, _LEVEL, bytes([2]))], layout, descriptions)

    parsed = parse_instancedungeonskillinfo(data)

    assert parsed.lists == (SkillList(last_table, last_class, 0, tuple(keys)),)
    assert parsed.entries == (SkillEntry(17055, _LEVEL, (2,)),)
    assert parsed.descriptions_kr == (descriptions or {})


def test_client_1784_tries_layout_3_first() -> None:
    set_handler_client(1784)
    data = _pabr_file({}, [], replace(_NEWEST, class_types=(0,)))

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 3: .*; Layout 5: .*; Layout 4: .*; Layout 2: .*; Layout 1: "):
        parse_instancedungeonskillinfo(data)


def test_a_new_class_row_reads_with_the_row_count_of_the_quick_slot_table() -> None:
    rows = len(_NEWEST.class_types) + 1
    data = _pabr_file({}, [(17054, _LEVEL, bytes([2]))], replace(_NEWEST, class_types=tuple(range(rows))))
    slots_end = 4 + rows * CLASS_ROW_SIZE
    quick_slots = b"PABR" + bytes(rows * CLASS_ROW_SIZE) + struct.pack("<III", 0, slots_end, 0)
    entry = PazEntry("PAD00001.PAZ", CASE.internal_path, 0, 0, 0, 0, 0)
    handler = InstanceDungeonSkillInfoBssHandler()

    assert class_row_count(quick_slots) == rows
    assert _ERROR_FIELD in handler.get_records(data, entry, {})[0]
    assert [r["skill_no"] for r in handler.get_records(data, entry, {QUICK_SLOT_FILE: quick_slots})] == [17054]


def test_82_rows_skip_the_class_types_32_to_50() -> None:
    layout = next(layout for layout in LAYOUTS if layout.number == 3)

    assert (len(layout.class_types), layout.class_types[31:33], layout.class_types[-1]) == (82, (31, 51), 100)


def test_the_quick_view_icons_show_their_names() -> None:
    handler = InstanceDungeonSkillInfoBssHandler()
    handler.lang = "en"
    entry = PazEntry("PAD00001.PAZ", CASE.internal_path, 0, 0, 0, 0, 0)

    records = handler.get_records(_pabr_file({}, [(17054, _LEVEL, bytes([1, 2]))]), entry, {})

    assert "Defense, Crowd Control" in handler.render_records_page(records, 0, 1)
