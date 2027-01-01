from __future__ import annotations

from collections.abc import Iterable
from pathlib import Path

from bdo_models import PazEntry
from bdo_preview import PreviewHandler
from record_fields import data_fields
from table_sort import TableSort, sort_order_by_values

from _common.loc import is_loc_loaded, resolve_text_binds
from _common.offset_table import OffsetTableHandler, keyed_offset_handler
from _common.pabr_offset import parse_pabr_u32_offset_rows
from _common.pa_text import pa_cell, pa_fields, strip_pa_tags

from _common.html import Column, e, icon_cell, sort_keys, table, text_list_cell, truncate
from _common.lang import handler_text, load_handler_strings
from _common.quest.dialog import dialog_cell, dialog_speaker
from _common.quest.kill_monster_group import (
    kill_monster_group_texts,
    kill_monster_groups,
    kill_monster_groups_cell,
)
from _common.quest.quest import quest_text_tagged
from _common.quest.reward_text import reward_texts, rewards_cell
from _common.table_view import page_records
from _common.utc_time import utc_text
from _bss.stringtable.parser import GAME_SHEET
from _bss.stringtable.text import STRINGTABLE_FILE, KeyHashes, ui_key_hashes
from _bss.totalquestcount.names import value_name
from _bss.totalquestcount.tables import CPP_ENUMS_QUEST_TYPE_TABLE, QUEST_TYPE_TABLE
from .model import FamilyStat, QuestRecord
from .parser import QuestIndex, build_quest_index, parse_quest_record


_LANG_DIR = Path(__file__).parent / "lang"


_TEXT_PREVIEW_CHARS = 140
# Member names a killMonsterGroup line shows before its hoverable "+N".
_LIST_PREVIEW_MEMBERS = 3
# Service regions a period cell shows before its hoverable "+N".
_PREVIEW_PERIODS = 1


def _truncate(text: str) -> str:
    return truncate(text, _TEXT_PREVIEW_CHARS)


def _quest_loc_texts(quest_chain_id: int, quest_id: int) -> list[str]:
    """LOC type 18 texts of a quest with their PA tags and TextBinds filled, each visible text once."""
    if not is_loc_loaded():
        return []

    seen: set[str] = set()
    texts: list[str] = []
    for str_id4 in range(10):
        text = quest_text_tagged(quest_chain_id, quest_id, str_id4)
        clean = strip_pa_tags(text).strip()
        if clean and clean not in seen:
            seen.add(clean)
            texts.append(text)
    return texts


def _title(loc_texts: list[str]) -> str:
    return loc_texts[0] if loc_texts else ""


def _objective(loc_texts: list[str]) -> str:
    return loc_texts[3] if len(loc_texts) > 3 else ""


def _family_stat_text(stats: list[FamilyStat]) -> str:
    """`AP +1, Weight +50 LT`; a stat with an unknown field shows its label alone."""
    parts: list[str] = []
    for stat in stats:
        value = stat["value"]
        if value is None:
            parts.append(stat["label"])
            continue
        unit = " LT" if stat["label"] == "Weight" else ""
        parts.append(f"{stat['label']} {value:+g}{unit}")
    return ", ".join(parts)


def _region_period_text(period: str) -> str:
    """`NAEU;2025/05/29-09:00;2025/06/11-23:59` as `NAEU: 2025-05-29 09:00 - 2025-06-11 23:59`."""
    region, *times = period.split(";")
    return f"{region}: {' - '.join(time.replace('-', ' ').replace('/', '-') for time in times)}"


def _period_texts(record: QuestRecord) -> list[str]:
    """When the quest can be taken: one UTC text, or one per service region on clients 2872 to 2932."""
    if record["period"]:
        return [f"{' - '.join(utc_text(seconds) for seconds in record['period'])} UTC"]
    return [_region_period_text(period) for period in record["period_texts"] or []]


def _quest_type_name(index: QuestIndex, hashes: KeyHashes, quest_category: int) -> str:
    """The quest window name of `quest_category`, the quest type; see quest_dbss.md.

    Clients from 2498 on number it as `__eQuestType`, older ones as
    `CppEnums.QuestType` of their Lua.
    """
    table = CPP_ENUMS_QUEST_TYPE_TABLE if index.layout.cpp_quest_types else QUEST_TYPE_TABLE
    return value_name(table, hashes, quest_category)


def quest_offset_handler() -> OffsetTableHandler:
    """`questoffset.dbss` of clients up to 2059: where each quest's record sits."""
    return keyed_offset_handler(_LANG_DIR, parse_pabr_u32_offset_rows, "packed_quest_id", "displayId")


class QuestDbssHandler(PreviewHandler):

    def _columns(self) -> list[Column]:
        cols = load_handler_strings(self.lang, _LANG_DIR)["columns"]
        return [
            Column(cols["displayId"], "num", sort_key="packed_quest_id"),
            Column(cols["chainId"], "num", sort_key="quest_chain_id"),
            Column(cols["questId"], "num", sort_key="quest_id"),
            Column(cols["category"], "num", sort_key="quest_category"),
            Column(cols["questType"], sort_key="quest_type_name"),
            Column(cols["period"], sort_key="period_text"),
            Column(cols["icon"], sort_key="icon"),
            Column(cols["titleName"], sort_key="title"),
            Column(cols["acceptNpc"], sort_key="accept_npc"),
            Column(cols["completeNpc"], sort_key="complete_npc"),
            Column(cols["condition"], sort_key="condition_script"),
            Column(cols["action"], sort_key="action_script"),
            # A list column: it would only sort by its string form.
            Column(cols["killGroups"]),
            Column(cols["objective"], sort_key="objective"),
            # List columns: they would only sort by their string form.
            Column(cols["rewards"]),
            Column(cols["selectRewards"]),
            Column(cols["familyStat"], sort_key="family_stat_text"),
        ]

    def sortable_fields(self) -> tuple[str, ...]:
        return sort_keys(self._columns())

    def companions(self, entry: PazEntry) -> list[str]:
        folder = entry.internal_path.rsplit("/", 1)[0]
        return [f"{folder}/{STRINGTABLE_FILE}"]

    def _get_index(self, data: bytes) -> QuestIndex:
        return self._data_cache(data, "index", lambda: build_quest_index(data))

    def _key_hashes(self, data: bytes, companions: dict[str, bytes]) -> KeyHashes:
        """GAME sheet key hashes for the quest type names; none without `stringtable.bss`."""
        return self._data_cache(
            data, "key_hashes", lambda: ui_key_hashes(companions.get(STRINGTABLE_FILE), [GAME_SHEET])
        )

    def _record_at(self, data: bytes, index: QuestIndex, hashes: KeyHashes, row: int) -> dict:
        parsed = parse_quest_record(data, index, row)
        loc_texts = _quest_loc_texts(parsed["quest_chain_id"], parsed["quest_id"])
        periods = _period_texts(parsed)
        kill_groups = kill_monster_groups(parsed["condition_script"], parsed["action_script"])
        return {
            **parsed,
            "loc_texts_en": [strip_pa_tags(text).strip() for text in loc_texts],
            **pa_fields("title", _title(loc_texts) or resolve_text_binds(parsed["title_kr"])),
            # Growth Pass quests store only the second path.
            "icon": parsed["icon_path"] or parsed["growth_pass_icon_path"],
            **pa_fields("objective", _objective(loc_texts) or resolve_text_binds(parsed["objective_text_kr"])),
            # Empty sorts last and exports as an empty cell.
            "family_stat_text": _family_stat_text(parsed["family_stats"]) or None,
            # Text forms, so tab search and CSV export see them.
            "base_rewards_text": reward_texts(parsed["base_rewards"]),
            "select_rewards_text": reward_texts(parsed["select_rewards"]),
            # The killMonsterGroup calls for the cell, their member names for search and export.
            "_kill_groups": kill_groups,
            "kill_groups": kill_monster_group_texts(kill_groups),
            "accept_npc": dialog_speaker(parsed["accept_dialog_key"]),
            "complete_npc": dialog_speaker(parsed["complete_dialog_key"]),
            "quest_type_name": _quest_type_name(index, hashes, parsed["quest_category"]),
            "_periods": periods,
            # Empty sorts last, as for the Family stats.
            "period_text": ", ".join(periods) or None,
        }

    def _records_at(self, data: bytes, companions: dict[str, bytes], rows: Iterable[int]) -> list[dict]:
        index = self._get_index(data)
        hashes = self._key_hashes(data, companions)
        return [self._record_at(data, index, hashes, row) for row in rows]

    def get_record_count(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
    ) -> int:
        return len(self._get_index(data))

    def get_records(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
    ) -> list[dict]:
        return self._records_at(data, companions, range(len(self._get_index(data))))

    def render_data_page(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
        page: int,
        page_size: int,
    ) -> str:
        total = len(self._get_index(data))
        start_row = page * page_size
        rows = range(start_row, min(total, start_row + page_size))
        records = self._records_at(data, companions, rows)
        with page_records(records, is_sortable=False):
            return self._render_table(records, total)

    def _sort_columns(self, data: bytes, companions: dict[str, bytes]) -> dict[str, tuple]:
        """Every sortable field's value per row, built in one pass on the first sort.

        Keeps the sort values (about 4 million characters on client 3474) instead of
        every parsed record through get_records(). One pass costs as much as
        sorting by a single field, so later fields and directions are free.
        """
        def build() -> dict[str, tuple]:
            index = self._get_index(data)
            hashes = self._key_hashes(data, companions)
            fields = self.sortable_fields()
            rows = [
                tuple(record.get(field) for field in fields)
                for record in (self._record_at(data, index, hashes, row) for row in range(len(index)))
            ]
            columns = list(zip(*rows)) if rows else [() for _ in fields]
            return dict(zip(fields, columns))

        return self._data_cache(data, "sort_columns", build)

    def _build_sort_order(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
        sort: TableSort,
    ) -> list[int]:
        if sort.field == "packed_quest_id":
            # The default sort: the index already holds the IDs, so the table
            # opens without parsing every quest.
            index = self._get_index(data)
            return sort_order_by_values(index.packed_quest_ids, sort.descending)
        values = self._sort_columns(data, companions)[sort.field]
        return sort_order_by_values(values, sort.descending)

    def render_sorted_page(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
        page: int,
        page_size: int,
        sort: TableSort,
    ) -> str:
        order = self.sorted_order(data, entry, companions, sort)
        start = page * page_size
        rows = order[start : start + page_size]
        records = self._records_at(data, companions, rows)
        with page_records(records, is_sortable=False):
            return self._render_table(records, len(order))

    def search_records(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
        query: str,
    ) -> list[int]:
        q = query.lower()
        if not q:
            return []

        return [row for row, text in enumerate(self._search_texts(data, companions)) if q in text]

    def _search_texts(self, data: bytes, companions: dict[str, bytes]) -> list[str]:
        """The lowercase text of every quest, built on the first search.

        Reads one quest at a time, so only the texts stay in memory and not
        every parsed record.
        """
        def build() -> list[str]:
            index = self._get_index(data)
            hashes = self._key_hashes(data, companions)
            records = (self._record_at(data, index, hashes, row) for row in range(len(index)))
            # `record_fields.record_text` spelled out: an older exe that runs
            # this handler pack does not have it.
            return ["\0".join([str(record[key]) for key in data_fields(record)]).lower() for record in records]

        return self._data_cache(data, "search_texts", build)

    def render_records_page(
        self,
        records: list[dict],
        page: int,
        page_size: int,
    ) -> str:
        return self._render_table(records[page * page_size : page * page_size + page_size], len(records))

    def _render_table(self, records: list[dict], total: int) -> str:
        rows: list[list] = []
        with_loc = 0

        for record in records:
            if record.get("loc_texts_en"):
                with_loc += 1

            rows.append([
                e(record["packed_quest_id"]),
                e(record["quest_chain_id"]),
                e(record["quest_id"]),
                e(record["quest_category"]),
                e(record["quest_type_name"] or "-"),
                text_list_cell(record["_periods"], _PREVIEW_PERIODS) or "-",
                icon_cell(record["icon"]),
                pa_cell(record, "title", _TEXT_PREVIEW_CHARS),
                dialog_cell(record["accept_dialog_key"], record["accept_npc"] or "-"),
                dialog_cell(record["complete_dialog_key"], record["complete_npc"] or "-"),
                e(_truncate(record["condition_script"])),
                e(_truncate(record["action_script"])),
                kill_monster_groups_cell(record["_kill_groups"], _LIST_PREVIEW_MEMBERS) or "-",
                pa_cell(record, "objective", _TEXT_PREVIEW_CHARS),
                rewards_cell(record["base_rewards"]) or "-",
                rewards_cell(record["select_rewards"]) or "-",
                e(record["family_stat_text"] or "-"),
            ])

        meta = handler_text(self.lang, _LANG_DIR, "meta.count", count=total)
        if with_loc:
            meta += handler_text(self.lang, _LANG_DIR, "meta.withLoc", with_loc=with_loc)

        return table(meta, self._columns(), rows)
