from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from bdo_models import PazEntry
from bdo_preview import PreviewHandler

from _common.html import Column, e, html_list_cell, icon_cell, sort_keys, table
from _common.lang import handler_text, load_handler_strings
from _common.loc import is_loc_loaded, loc_lookup, strip_pa_tags
from .display import EffectSortValues, effect_sort_values, format_effect, format_effect_type
from .parser import parse_plantworkerpassiveskill_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
_LINE_BREAK = "<br>"


def _loc_skill_text(skill_id: int, field_id: int) -> str:
    if not is_loc_loaded():
        return ""

    return strip_pa_tags(loc_lookup(22, skill_id, 0, 0, field_id)).strip()


def _effect_lines(cells: Sequence[str]) -> str:
    """One line per effect of the skill; a dash without effects."""
    return html_list_cell([e(cell) for cell in cells], separator=_LINE_BREAK) or _EMPTY


def _row(record: dict) -> list[str]:
    effects = [
        format_effect(
            effect["effect_type"],
            effect["effect_target"],
            effect["effect_value_a"],
            effect["effect_value_b"],
        )
        for effect in record["effects"]
    ]
    return [
        e(record["skill_id"]),
        icon_cell(record["icon_path"]),
        e(record.get("display_name") or _EMPTY),
        e(record.get("display_description") or _EMPTY),
        e(record["acquisition_weight"]),
        _effect_lines([format_effect_type(effect["effect_type"]) for effect in record["effects"]]),
        _effect_lines([effect.target for effect in effects]),
        _effect_lines([effect.effect_a for effect in effects]),
        _effect_lines([effect.effect_b for effect in effects]),
    ]


def _first_effect_sort_values(effects: list[dict]) -> EffectSortValues:
    if not effects:
        return EffectSortValues(None, None, None)
    first = effects[0]
    return effect_sort_values(
        first["effect_type"], first["effect_target"], first["effect_value_a"], first["effect_value_b"]
    )


class PlantWorkerPassiveSkillBssHandler(PreviewHandler):
    def _columns(self) -> list[Column]:
        cols = load_handler_strings(self.lang, _LANG_DIR)["columns"]
        return [
            Column(cols["skillId"], "num", sort_key="skill_id"),
            Column(cols["icon"], sort_key="icon_path"),
            Column(cols["name"], sort_key="display_name"),
            Column(cols["description"], sort_key="display_description"),
            Column(cols["weight"], "num", sort_key="acquisition_weight"),
            Column(cols["effectType"], sort_key="effect_type"),
            Column(cols["target"], sort_key="target_sort_value"),
            Column(cols["effectA"], "num", sort_key="effect_a_sort_value"),
            Column(cols["effectB"], "num", sort_key="effect_b_sort_value"),
        ]

    def sortable_fields(self) -> tuple[str, ...]:
        return sort_keys(self._columns())

    def get_records(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
    ) -> list[dict]:
        records: list[dict] = []
        for record in parse_plantworkerpassiveskill_records(data):
            row = dict(record)
            row["display_name"] = (
                _loc_skill_text(row["skill_id"], 0) or row["inline_name"]
            )
            row["display_description"] = (
                _loc_skill_text(row["skill_id"], 1) or row["inline_description"]
            )
            sort_values = _first_effect_sort_values(row["effects"])
            row["target_sort_value"] = sort_values.target
            row["effect_a_sort_value"] = sort_values.effect_a
            row["effect_b_sort_value"] = sort_values.effect_b
            records.append(row)
        return records

    def render_records_page(
        self,
        records: list[dict],
        page: int,
        page_size: int,
    ) -> str:
        start = page * page_size
        slice_ = records[start : start + page_size]
        localized = sum(
            1
            for record in records
            if record.get("display_name") != record.get("inline_name")
            or record.get("display_description") != record.get("inline_description")
        )

        meta = handler_text(self.lang, _LANG_DIR, "meta.count", count=len(records))
        if localized:
            meta += handler_text(self.lang, _LANG_DIR, "meta.localized", localized=localized)

        rows = [_row(record) for record in slice_]
        return table(meta, self._columns(), rows)
