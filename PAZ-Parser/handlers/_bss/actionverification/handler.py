"""actionverification.bss preview handler."""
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
from _common.html import Column, e, error, sort_keys, table
from _common.lang import handler_text, load_handler_strings
from .action_names import action_name
from .parser import FILE_NAME, parse_actionverification_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"


def _hash_text(action_hash: int | None) -> str:
    """The hash in hex, or '-' for a file without action hashes (Layout 1)."""
    return _EMPTY if action_hash is None else f"0x{action_hash:08X}"


class ActionVerificationBssHandler(PreviewHandler):
    def _columns(self) -> list[Column]:
        cols = load_handler_strings(self.lang, _LANG_DIR)["columns"]
        return [
            Column(cols["characterKey"], "num", sort_key="character_key"),
            Column(cols["name"], sort_key="character_name"),
            Column(cols["actionHash"], "num", sort_key="action_hash"),
            Column(cols["actionName"], sort_key="action_name"),
            Column(cols["ableCallTime"], "num", sort_key="able_call_time"),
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
        try:
            records = parse_actionverification_records(data)
            row_ids = character_row_ids(companions)
        except ValueError as ex:
            return [{"_error": f"{FILE_NAME} could not be parsed: {ex}"}]

        return [
            {
                **record,
                "character_name": character_name(record["character_key"]),
                "has_character_row": has_character_row(row_ids, record["character_key"]),
                "action_name": "" if record["action_hash"] is None else action_name(record["action_hash"]),
            }
            for record in records
        ]

    def render_records_page(
        self,
        records: list[dict],
        page: int,
        page_size: int,
    ) -> str:
        if records and "_error" in records[0]:
            return error(records[0]["_error"])

        start = page * page_size
        rows = [
            [
                character_key_cell(r["character_key"], r["has_character_row"]),
                e(r["character_name"] or _EMPTY),
                e(_hash_text(r["action_hash"])),
                e(r["action_name"] or _EMPTY),
                e(r["able_call_time"]),
            ]
            for r in records[start : start + page_size]
        ]
        characters = len({r["character_key"] for r in records})
        meta = handler_text(
            self.lang, _LANG_DIR, "meta.count", count=len(records), characters=characters
        )
        return table(meta, self._columns(), rows)
