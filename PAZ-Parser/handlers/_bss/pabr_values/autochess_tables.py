"""Layout of the auto chess option table that fits the PABR value tables.

The live client no longer ships it: the last client with it is in the doc's
Versions. The other auto chess tables are `.dbss` files with their own handlers.
"""

from __future__ import annotations

from _common.client_versions import ClientRange
from .layout import ValueField, ValueTable


# docs/file-formats/bss/autochessoption_bss.md
_AUTO_CHESS_OPTION: tuple[ValueField, ...] = (
    ValueField("battle_time", "q", "autoChessBattleTime"),
    ValueField("start_time", "q", "autoChessStartTime"),
    ValueField("select_time", "q", "autoChessSelectTime"),
    ValueField("delay_time", "q", "autoChessDelayTime"),
    ValueField("round_max_count", "I", "autoChessMaxRounds"),
    ValueField("max_character_count_on_round", "I", "autoChessCharactersPerRound"),
    ValueField("acquire_experience", "q", "autoChessExp"),
    ValueField("max_character_count_on_game", "I", "autoChessCharactersPerGame"),
)

AUTO_CHESS_TABLES: tuple[ValueTable, ...] = (
    ValueTable("autochessoption.bss", _AUTO_CHESS_OPTION, clients=(ClientRange(1164, 2560),)),
)
