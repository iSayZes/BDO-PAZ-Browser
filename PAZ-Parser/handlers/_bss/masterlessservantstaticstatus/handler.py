from __future__ import annotations

from pathlib import Path

from bdo_models import PazEntry
from bdo_preview import PreviewHandler

from _common.character import character_name
from _common.character_link import (
    character_key_cell,
    character_row_ids,
    characterstatic_offset_companion,
    has_character_row,
)
from _common.html import Column, e, sort_keys, table
from _common.lang import handler_text, load_handler_strings
from .parser import parse_masterlessservantstaticstatus_records


_LANG_DIR = Path(__file__).parent / "lang"
# A probability of 1,000,000 is 100%.
_PROBABILITY_PER_PERCENT = 10_000


class MasterlessServantStaticStatusBssHandler(PreviewHandler):
    def _columns(self) -> list[Column]:
        cols = load_handler_strings(self.lang, _LANG_DIR)["columns"]
        return [
            Column(cols["characterId"], "num", sort_key="character_id"),
            Column(cols["name"], sort_key="name"),
            Column(cols["actionIndex"], "num", sort_key="action_index"),
            Column(cols["probability"], "num", sort_key="probability"),
        ]

    def sortable_fields(self) -> tuple[str, ...]:
        return sort_keys(self._columns())

    def companions(self, entry: PazEntry) -> list[str]:
        return [characterstatic_offset_companion(entry.internal_path)]

    def get_records(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
    ) -> list[dict]:
        row_ids = character_row_ids(companions)
        return [
            {
                **record,
                # The shown name: LOC in the user's language, else the character ID.
                "name": character_name(record["character_id"]) or str(record["character_id"]),
                "has_character_row": has_character_row(row_ids, record["character_id"]),
            }
            for record in parse_masterlessservantstaticstatus_records(data)
        ]

    def render_records_page(
        self,
        records: list[dict],
        page: int,
        page_size: int,
    ) -> str:
        start = page * page_size
        meta = handler_text(self.lang, _LANG_DIR, "meta.count", count=len(records))
        rows = [
            [
                character_key_cell(r["character_id"], r["has_character_row"]),
                e(r["name"]),
                e(r["action_index"]),
                e(f"{r['probability'] / _PROBABILITY_PER_PERCENT:g}%"),
            ]
            for r in records[start : start + page_size]
        ]
        return table(meta, self._columns(), rows)
