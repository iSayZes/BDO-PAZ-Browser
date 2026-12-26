from __future__ import annotations

from pathlib import Path

from bdo_models import PazEntry
from bdo_preview import PreviewHandler

from _common.character import character_name
from _common.html import Column, e, sort_keys, table
from _common.lang import handler_text, load_handler_strings
from _common.town import town_name
from _common.worker import worker_grade, worker_name_cell
from _bss.plantworker.parser import parse_plantworker_records
from .parser import parse_plantworkerselect_records


_LANG_DIR = Path(__file__).parent / "lang"


def _plantworker_index(companions: dict[str, bytes]) -> dict[int, dict]:
    raw = companions.get("plantworker.bss")
    if raw is None:
        return {}

    return {
        record["worker_id"]: record
        for record in parse_plantworker_records(raw)
    }


class PlantWorkerSelectBssHandler(PreviewHandler):
    def _columns(self) -> list[Column]:
        cols = load_handler_strings(self.lang, _LANG_DIR)["columns"]
        return [
            Column(cols["workerId"], "num", sort_key="worker_id"),
            Column(cols["workerName"], sort_key="worker_name"),
            Column(cols["cityId"], "num", sort_key="selection_id"),
            Column(cols["cityName"], sort_key="selection_name"),
            Column(cols["hireCost"], "num", sort_key="hire_cost"),
        ]

    def sortable_fields(self) -> tuple[str, ...]:
        return sort_keys(self._columns())

    def companions(self, entry: PazEntry) -> list[str]:
        folder = entry.internal_path.rsplit("/", 1)[0]
        return [f"{folder}/plantworker.bss"]

    def get_records(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
    ) -> list[dict]:
        workers = _plantworker_index(companions)
        records: list[dict] = []

        for record in parse_plantworkerselect_records(data):
            row = dict(record)
            worker = workers.get(row["worker_id"], {})
            row["selection_name"] = (
                town_name(row["selection_id"]) or str(row["selection_id"])
            )
            row["worker_name"] = character_name(row["worker_id"])
            row["worker_grade"] = worker_grade(
                worker.get("lop_exchange_key"), row["worker_id"], row["worker_name"] or ""
            )
            row["worker_icon_path"] = worker.get("icon_path", "")
            row["worker_move_speed"] = worker.get("move_speed")
            row["worker_stamina"] = worker.get("stamina")
            row["worker_luck"] = worker.get("luck")
            row["worker_base_work_speed"] = worker.get("base_work_speed")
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
        named = sum(
            1
            for record in records
            if record.get("selection_name") or record.get("worker_name")
        )

        meta = handler_text(self.lang, _LANG_DIR, "meta.count", count=len(records))
        if named:
            meta += handler_text(self.lang, _LANG_DIR, "meta.named", named=named)

        rows = [
            [
                e(record["worker_id"]),
                worker_name_cell(record.get("worker_name"), record.get("worker_grade")),
                e(record["selection_id"]),
                e(record.get("selection_name") or record["selection_id"]),
                e(record["hire_cost"]),
            ]
            for record in slice_
        ]

        return table(meta, self._columns(), rows)
