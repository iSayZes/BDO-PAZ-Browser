"""`*.paac` preview handler: one row per action of a chart, package by package.

Action names come from the element of an action or, for a class chart, from
`pc/pc_actionchartpackagepcraw.paac`: each class chart action takes the shared
element its Element Link points at, with the element's animation, skill and
stamina fields. When the shared tables file does not read, its string table
still names the actions: the action keys are lookup3 hashes of the names. The
layout is whichever of the doc's 39 reads the file to its end, the one of the
effective client first (docs/file-formats/other/actionchart_paac.md).

The `attack_*` and `effect_*` fields of a record are not in the table by
default. The Columns menu adds them.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from pathlib import Path

from bdo_models import PazEntry

from _common.html import Column, e, html_list_cell
from _common.lang import load_handler_strings
from _common.pabr_strings import read_string_table
from _common.row_table import RowTableHandler
from ..events import FrameEvents
from ..parser import SHARED_TABLES_NAME, parse_chart, parse_shared_tables
from ..records import chart_records, hash_cell, text_cell
from .guard import guard_texts
from .transitions import transition_text

_LANG_DIR = Path(__file__).parent / "lang"
_CHART_ROOT = "character/binaryactionchart/"
# The class charts keep their action names in the shared tables file only.
_SHARED_TABLES_PATH = f"{_CHART_ROOT}pc/{SHARED_TABLES_NAME}"
_EMPTY = "-"


def _shared_parts(shared: bytes) -> tuple[list[str], dict[int, Sequence[dict]], FrameEvents]:
    """The shared tables file's strings and, when it reads whole, its element groups and events.

    A file no layout reads still names the actions by its string table.
    """
    try:
        tables = parse_shared_tables(shared)
    except ValueError:
        return read_string_table(shared), {}, FrameEvents()
    return tables.strings, {group.key: group.elements for group in tables.groups}, tables.events


def _count_cell(record: dict, field: str) -> str:
    """A whole number that is 0 when the action has none (skill, stamina cost)."""
    value = record.get(field)
    return e(str(value)) if value else _EMPTY


def _frame_cell(record: dict, field: str) -> str:
    """A clip frame, a float in the older layouts. An action without an end frame plays its clip to the end."""
    value = record.get(field)
    return _EMPTY if value is None else e(f"{value:g}")


class ActionChartHandler(RowTableHandler):
    file_name = "action chart"
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["actionHash"], "num", sort_key="action_hash"),
            Column(labels["action"], sort_key="action_name"),
            Column(labels["package"], sort_key="package_path"),
            Column(labels["animation"], sort_key="animation"),
            Column(labels["startFrame"], "num", sort_key="start_frame"),
            Column(labels["endFrame"], "num", sort_key="end_frame"),
            Column(labels["skill"], "num", sort_key="skill_no"),
            Column(labels["staminaCost"], "num", sort_key="apply_sp"),
            Column(labels["staminaUse"], sort_key="sp_use_type"),
            Column(labels["guard"]),
            Column(labels["transitions"]),
        ]

    def companions(self, entry: PazEntry) -> list[str]:
        path = entry.internal_path.replace("\\", "/").lower()
        return [_SHARED_TABLES_PATH] if path.startswith(f"{_CHART_ROOT}pc/") else []

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        chart = parse_chart(data, self.file_name)
        shared = companions.get(SHARED_TABLES_NAME)
        if not shared:
            return chart_records(chart, [])
        return chart_records(chart, *_shared_parts(shared))

    def _stamina_use_cell(self, record: dict) -> str:
        value = record.get("sp_use_type")
        if value is None:
            return _EMPTY
        uses: Mapping[str, str] = load_handler_strings(self.lang, self.lang_dir).get("staminaUse", {})
        return e(uses.get(str(value), str(value)))

    def _guard_cell(self, record: dict) -> str:
        names: Mapping[str, str] = load_handler_strings(self.lang, self.lang_dir)["guard"]
        return html_list_cell(guard_texts(record, names), separator="<br>") or _EMPTY

    def _transitions_cell(self, record: dict) -> str:
        strings: Mapping[str, str] = load_handler_strings(self.lang, self.lang_dir)["conditions"]
        lines = [transition_text(transition, strings) for transition in record["transitions"]]
        return html_list_cell(lines, separator="<br>") or _EMPTY

    def cells(self, record: dict) -> list[str]:
        return [
            e(hash_cell(record["action_hash"])),
            text_cell(record["action_name"]),
            text_cell(record["package_path"]),
            text_cell(record["animation"]),
            _frame_cell(record, "start_frame"),
            _frame_cell(record, "end_frame"),
            _count_cell(record, "skill_no"),
            _count_cell(record, "apply_sp"),
            self._stamina_use_cell(record),
            self._guard_cell(record),
            self._transitions_cell(record),
        ]
