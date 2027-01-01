"""instancedungeonskillinfo.bss preview handler: one row per skill of each class type and quick slot."""
from __future__ import annotations

import logging
from pathlib import Path

from bdo_models import PazEntry
from bdo_preview import PreviewHandler
from table_sort import TableSort

from _common.class_type import class_name
from _common.html import Column, e, error, icon_html_label_cell, sort_keys, table
from _common.icon_index import IconKind, icon_path
from _common.lang import handler_text, load_handler_strings
from _common.pa_text import pa_cell, pa_fields
from _common.skill import skill_name_tagged, split_skill_key
from _common.skill_cells import skill_link
from _bss.skillquickslotinfo.parser import FILE_NAME as QUICK_SLOT_FILE, class_row_count
from .parser import FILE_NAME, InstanceDungeonSkills, SkillEntry, parse_instancedungeonskillinfo


_LANG_DIR = Path(__file__).parent / "lang"
_ERROR_FIELD = "_error"
_EMPTY = "-"
_LIST_SEPARATOR = ", "


def _skill_fields(skill_no: int, entry: SkillEntry | None, description_kr: str | None) -> dict:
    """The skill's name and, when the file has one, its skill entry's fields and Korean description."""
    return {
        "skill_no": skill_no,
        **pa_fields("skill", skill_name_tagged(skill_no)),
        "skill_level": entry.skill_level if entry else None,
        "quick_view_icons": list(entry.quick_view_icons) if entry else None,
        "description_kr": description_kr,
    }


def _records(parsed: InstanceDungeonSkills) -> list[dict]:
    """A record per listed skill, then one per skill entry no list names."""
    entries = {entry.skill_no: entry for entry in parsed.entries}
    records: list[dict] = []
    for skill_list in parsed.lists:
        for skill_key in skill_list.skill_keys:
            skill_no = split_skill_key(skill_key)[0]
            records.append(
                {
                    "class_type": skill_list.class_type,
                    "class": class_name(skill_list.class_type),
                    "slot_table": skill_list.slot_table,
                    "slot": skill_list.slot,
                    "skill_key": skill_key,
                    **_skill_fields(skill_no, entries.get(skill_no), parsed.descriptions_kr.get(skill_no)),
                }
            )
    listed = {record["skill_no"] for record in records}
    records.extend(
        {
            "class_type": None,
            "class": None,
            "slot_table": None,
            "slot": None,
            "skill_key": None,
            **_skill_fields(entry.skill_no, entry, parsed.descriptions_kr.get(entry.skill_no)),
        }
        for entry in parsed.entries
        if entry.skill_no not in listed
    )
    return records


def _quick_slot_rows(data: bytes | None) -> int | None:
    """The class row count of `skillquickslotinfo.bss`, which this file does not store; None without a readable one."""
    if data is None:
        return None
    try:
        return class_row_count(data)
    except ValueError:
        logging.warning("Could not read the class row count of %s", QUICK_SLOT_FILE, exc_info=True)
        return None


class InstanceDungeonSkillInfoBssHandler(PreviewHandler):
    def companions(self, entry: PazEntry) -> list[str]:
        return [f"{entry.internal_path.rsplit('/', 1)[0]}/{QUICK_SLOT_FILE}"]

    def _columns(self) -> list[Column]:
        cols = load_handler_strings(self.lang, _LANG_DIR)["columns"]
        return [
            Column(cols["class"], sort_key="class"),
            Column(cols["slot"], "num", sort_key="slot"),
            Column(cols["skillNo"], "num", sort_key="skill_no"),
            Column(cols["skill"], sort_key="skill"),
            Column(cols["effect"], sort_key="quick_view_icons"),
        ]

    def _effects_text(self, icons: list[int] | None) -> str:
        """The names of a skill's quick view icons, a number where one has no name."""
        names = load_handler_strings(self.lang, _LANG_DIR)["quickViewIcons"]
        return _LIST_SEPARATOR.join(names.get(str(icon), str(icon)) for icon in icons or ())

    def sortable_fields(self) -> tuple[str, ...]:
        return sort_keys(self._columns())

    def default_sort(self) -> TableSort | None:
        # File order: table, then class type, then slot, then position in the slot.
        return None

    def get_records(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
    ) -> list[dict]:
        try:
            return _records(parse_instancedungeonskillinfo(data, _quick_slot_rows(companions.get(QUICK_SLOT_FILE))))
        except ValueError as ex:
            return [{_ERROR_FIELD: f"{FILE_NAME} could not be parsed: {ex}"}]

    def render_records_page(
        self,
        records: list[dict],
        page: int,
        page_size: int,
    ) -> str:
        if records and _ERROR_FIELD in records[0]:
            return error(records[0][_ERROR_FIELD])

        start = page * page_size
        rows = [
            [
                e(r["class"]) if r["class"] is not None else _EMPTY,
                e(r["slot"]) if r["slot"] is not None else _EMPTY,
                skill_link(r["skill_no"], str(r["skill_no"])),
                icon_html_label_cell(icon_path(IconKind.SKILL, r["skill_no"]), pa_cell(r, "skill")),
                e(self._effects_text(r["quick_view_icons"])) or _EMPTY,
            ]
            for r in records[start : start + page_size]
        ]
        meta = handler_text(self.lang, _LANG_DIR, "meta.count", count=len(records))
        return table(meta, self._columns(), rows)
