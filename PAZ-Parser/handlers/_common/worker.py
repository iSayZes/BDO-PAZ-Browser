"""Plantation workers: grade, name color and stat scales, shared by the worker tables.

Grade comes from `lop_exchange_key` of `plantworker.bss`, the garden pruning
exchange, which has one key per grade: 28023 base, 28024 Skilled, 28025
Professional, 28026 Artisan and 28027 for named workers such as Acher. Naive
workers share 28023 with base workers, so on that key the English name
decides ("Naive ..."). A few workers are white whatever their key and are listed
by ID. All of it was checked against the in-game name colors on 2026-09-28.

The files store stats as scaled integers. Divided by these scales they read as
the game's worker window shows them (a base Giant Worker: work speed 30.00,
move speed 2.00, luck 5.00). Records keep the raw integers, so sorting and
export stay exact.

The species byte of `plantworker.bss` and the species lists of `plantzone.dbss`
and `houseinforeceipe.dbss` share one set of values. The client has no name
list for them, so the names in `_common/lang/` (`workerSpecies`) are the race
words in the worker names that hold each value ("Goblin Worker").
"""

from __future__ import annotations

from collections.abc import Sequence
from enum import IntEnum
from pathlib import Path

from _common.html import e
from _common.lang import load_handler_strings


class WorkerGrade(IntEnum):
    # White in game: Naive workers, and the unused and dev workers below.
    NAIVE = 0
    BASE = 1
    SKILLED = 2
    PROFESSIONAL = 3
    ARTISAN = 4
    NAMED = 5


_COMMON_LANG_DIR = Path(__file__).parent / "lang"

_BASE_LOP_EXCHANGE = 28023
_GRADE_BY_LOP_EXCHANGE: dict[int, WorkerGrade] = {
    _BASE_LOP_EXCHANGE: WorkerGrade.BASE,
    28024: WorkerGrade.SKILLED,
    28025: WorkerGrade.PROFESSIONAL,
    28026: WorkerGrade.ARTISAN,
    28027: WorkerGrade.NAMED,
}
_NAIVE_WORD = "Naive"
# White in game whatever their key: the dev workers QA Worker: Time / Luck,
# Grand Chamberlain, Temporary Laborer and QA Super Worker (base key), and the
# unused Demibeast Worker 8007 (Skilled key, upgrades into Artisan Fadus 8006).
_WHITE_WORKER_IDS = frozenset({7996, 7997, 7998, 7999, 8000, 8007})

WORK_SPEED_SCALE = 1_000_000
MOVE_SPEED_SCALE = 100
LUCK_SCALE = 10_000

_EMPTY = "-"


def worker_grade(lop_exchange_key: int | None, worker_id: int, name: str) -> WorkerGrade | None:
    """The worker's grade, or None for an exchange key this table does not know."""
    if worker_id in _WHITE_WORKER_IDS:
        return WorkerGrade.NAIVE
    grade = _GRADE_BY_LOP_EXCHANGE.get(lop_exchange_key) if lop_exchange_key is not None else None
    if grade is WorkerGrade.BASE and _NAIVE_WORD in name.split():
        return WorkerGrade.NAIVE
    return grade


def format_stat(raw: int | None, scale: int) -> str:
    """A raw stat as the game shows it, with two decimals; a dash when missing."""
    if raw is None:
        return _EMPTY
    return f"{raw / scale:.2f}"


def worker_name_cell(name: str | None, grade: WorkerGrade | None) -> str:
    """The worker name in its in-game grade color; plain text without a grade."""
    if not name:
        return _EMPTY
    if grade is None:
        return e(name)
    return f'<span class="worker-grade-{grade.value}">{e(name)}</span>'


def _species_strings(lang: str) -> dict:
    return load_handler_strings(lang, _COMMON_LANG_DIR)["workerSpecies"]


def worker_species_label(lang: str) -> str:
    """Column header of the worker species, the client's own "Worker Race"."""
    return _species_strings(lang)["label"]


def worker_species_text(lang: str, species: Sequence[int]) -> str | None:
    """`Goblin, Human`: the name of each species, a value without a name as its number.

    None for no species, so a sorted column puts the row last.
    """
    names = _species_strings(lang)
    return ", ".join(names.get(str(value), str(value)) for value in species) or None
