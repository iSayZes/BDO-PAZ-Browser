"""yachtnpcdiceinfo.bss preview handler: the NPCs a player can challenge to Yar!."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from bdo_models import PazEntry

from _bss.yachthandrank.parser import FILE_NAME as HAND_RANK_FILE
from _bss.yachthandrank.text import HAND_RANKS_SHOWN, hand_rank_names, korean_hand_rank_names
from _common.character import character_name
from _common.html import Column, e, text_list_cell
from _common.knowledge import knowledge_name
from _common.row_table import RowTableHandler
from _dbss.yacht_common.text import keys_text
from _dbss.yachtdicepreset.parser import FILE_NAME as DICE_PRESET_FILE, dice_keys_by_preset
from .parser import FILE_NAME, KEY_FIELD, parse_yachtnpcdiceinfo_records


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"


def _number_cell(value: int | None) -> str:
    """The number, or a dash for a field Layout 1 of the `.dbss` form does not store."""
    return _EMPTY if value is None else e(value)


def _knowledge_name(knowledge_key: int | None) -> str:
    return "" if knowledge_key is None else knowledge_name(knowledge_key)


class YachtNpcDiceInfoBssHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR
    # yachtnpcdiceinfo.dbss (`_dbss/yachtnpcdiceinfo/`) shows the same rows from its own layouts.
    parse_rows = staticmethod(parse_yachtnpcdiceinfo_records)

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["key"], "num", sort_key=KEY_FIELD),
            Column(labels["npcKey"], "num", sort_key="npc_key"),
            Column(labels["npc"], sort_key="npc_name"),
            Column(labels["dicePreset"], "num", sort_key="dice_preset_key"),
            # List columns: they would only sort by their string form.
            Column(labels["dice"]),
            Column(labels["handRanks"]),
            Column(labels["knowledgeKey"], "num", sort_key="knowledge_key"),
            Column(labels["knowledge"], sort_key="knowledge_name"),
            Column(labels["deckLimit"], "num", sort_key="deck_limit"),
            Column(labels["rollCountMax"], "num", sort_key="roll_count_max"),
        ]

    def companions(self, entry: PazEntry) -> list[str]:
        folder = entry.internal_path.rsplit("/", 1)[0]
        return [f"{folder}/{HAND_RANK_FILE}", f"{folder}/{DICE_PRESET_FILE}"]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        rows = self.parse_rows(data)
        korean_names = korean_hand_rank_names(companions.get(HAND_RANK_FILE))
        preset_dice = dice_keys_by_preset(companions.get(DICE_PRESET_FILE))
        return [
            {
                **row,
                "npc_name": character_name(row["npc_key"]),
                "dice_text": keys_text(preset_dice.get(row["dice_preset_key"], [])),
                "hand_rank_names": hand_rank_names(row["hand_rank_keys"], korean_names),
                "knowledge_name": _knowledge_name(row["knowledge_key"]),
            }
            for row in rows
        ]

    def cells(self, record: dict) -> list[str]:
        return [
            e(record[KEY_FIELD]),
            e(record["npc_key"]),
            e(record["npc_name"] or _EMPTY),
            e(record["dice_preset_key"]),
            e(record["dice_text"] or _EMPTY),
            text_list_cell(record["hand_rank_names"], HAND_RANKS_SHOWN) or _EMPTY,
            _number_cell(record["knowledge_key"]),
            e(record["knowledge_name"] or _EMPTY),
            e(record["deck_limit"]),
            _number_cell(record["roll_count_max"]),
        ]
