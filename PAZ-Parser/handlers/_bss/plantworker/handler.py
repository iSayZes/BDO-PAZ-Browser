from __future__ import annotations

from pathlib import Path

from bdo_models import PazEntry
from bdo_preview import PreviewHandler

from _common.character import character_name
from _common.html import Column, e, icon_cell, sort_keys, table
from _common.item_exchange import exchange_cell
from _common.lang import handler_text, load_handler_strings
from _common.loc import loc_lookup, strip_pa_tags
from _common.worker import (
    LUCK_SCALE,
    MOVE_SPEED_SCALE,
    WORK_SPEED_SCALE,
    format_stat,
    worker_grade,
    worker_name_cell,
    worker_species_label,
    worker_species_text,
)
from .parser import parse_plantworker_records


_LANG_DIR = Path(__file__).parent / "lang"
# Worker skill names (`plantworkerpassiveskill.bss`).
_SKILL_LOC_TYPE = 22


def _default_skill_text(skill_key: int) -> str | None:
    """The skill's name, its key without a loaded LOC, None for a worker without a default skill."""
    if not skill_key:
        return None
    return strip_pa_tags(loc_lookup(_SKILL_LOC_TYPE, skill_key)).strip() or str(skill_key)


class PlantWorkerBssHandler(PreviewHandler):
    def _columns(self) -> list[Column]:
        cols = load_handler_strings(self.lang, _LANG_DIR)["columns"]
        return [
            Column(cols["workerId"], "num", sort_key="worker_id"),
            Column(cols["icon"], sort_key="icon_path"),
            Column(cols["name"], sort_key="name"),
            Column(worker_species_label(self.lang), sort_key="worker_species_text"),
            Column(cols["nextWorkerId"], "num", sort_key="next_worker_id"),
            Column(cols["moveSpeed"], "num", sort_key="move_speed"),
            Column(cols["stamina"], "num", sort_key="stamina"),
            Column(cols["luck"], "num", sort_key="luck"),
            Column(cols["baseWorkSpeed"], "num", sort_key="base_work_speed"),
            Column(cols["defaultSkill"], sort_key="default_skill"),
            Column(cols["lopExchange"], "num", sort_key="lop_exchange_key"),
            Column(cols["pestControlExchange"], "num", sort_key="pest_control_exchange_key"),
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
        for record in parse_plantworker_records(data):
            row = dict(record)
            species = record["worker_species"]
            row["name"] = character_name(record["worker_id"])
            row["worker_grade"] = worker_grade(
                record["lop_exchange_key"], record["worker_id"], row["name"]
            )
            # None on Layouts 1 to 4, which store no species.
            row["worker_species_text"] = worker_species_text(self.lang, () if species is None else (species,))
            # 0 means the last tier. None renders a dash and sorts last.
            row["next_worker_id"] = record["next_worker_id"] or None
            row["default_skill"] = _default_skill_text(record["default_skill_key"])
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
        named = sum(1 for record in records if record.get("name"))
        meta = handler_text(self.lang, _LANG_DIR, "meta.count", count=len(records))
        if named:
            meta += handler_text(self.lang, _LANG_DIR, "meta.named", named=named)

        rows = [
            [
                e(record["worker_id"]),
                icon_cell(record.get("icon_path") or f"#{record['icon_index']}"),
                worker_name_cell(record.get("name"), record.get("worker_grade")),
                e(record["worker_species_text"] or "-"),
                e(record["next_worker_id"] or "-"),
                e(format_stat(record["move_speed"], MOVE_SPEED_SCALE)),
                e(record["stamina"]),
                e(format_stat(record["luck"], LUCK_SCALE)),
                e(format_stat(record["base_work_speed"], WORK_SPEED_SCALE)),
                e(record["default_skill"] or "-"),
                exchange_cell(record["lop_exchange_key"]),
                exchange_cell(record["pest_control_exchange_key"]),
            ]
            for record in slice_
        ]

        return table(meta, self._columns(), rows)
