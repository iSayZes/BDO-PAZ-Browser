"""Row fields and table columns of the life skill mastery tables.

Every row is an f32 mastery threshold followed by the file's fields. Older
clients store some fields as u16 (`OlderRow`). Rates are stored with
1,000,000 = 100%. The gathering and processing tables hold one row group per
type (`sub_types`). Field names come from the client Lua that reads each
table, or from the sheet columns where no Lua reads the field (see
docs/file-formats/bss/masterystatdata_bss.md).
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum

from _common.client_versions import ClientRange

from .alchemy import extra_item_rates
from .sub_types import GATHERING_TYPES, PROCESSING_TYPES, SubTypeLabel


class CellFormat(Enum):
    # A rate shown like PaGlobalFunc_GlobalUtil_RoundRateToSecondPoint: percent, 2 decimals.
    RATE_2 = "rate2"
    # PaGlobalFunc_GlobalUtil_RoundRateToThridPoint: percent, 3 decimals.
    RATE_3 = "rate3"
    # A whole number shown as is, such as a batch count.
    COUNT = "count"


@dataclass(frozen=True)
class ShownColumn:
    field: str
    label_key: str
    cell_format: CellFormat = CellFormat.RATE_2


@dataclass(frozen=True)
class OlderRow:
    """An older row shape of one file: `u16_fields` are u16 there, every
    other field keeps its type. `number` is its Layout N in the doc."""

    number: int
    u16_fields: frozenset[str]
    # Test clients this row reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


@dataclass(frozen=True)
class RowLayout:
    """The row struct of one layout, as the parser tries it."""

    number: int
    row: struct.Struct
    clients: tuple[ClientRange, ...] = ()


# The doc's newest layout, the one every file has today.
LIVE_LAYOUT = 2


@dataclass(frozen=True)
class MasteryTable:
    file_name: str
    # Fields after the f32 mastery at +0x00, in row order.
    fields: tuple[str, ...]
    # Columns after the Mastery column.
    columns: tuple[ShownColumn, ...]
    # Fields stored as f32 or i64. Every other field is a u32.
    float_fields: frozenset[str] = frozenset()
    i64_fields: frozenset[str] = frozenset()
    # The names of a u32 list at the end of the row, whose length is the last
    # of `fields`. A row that stores fewer values leaves the rest None.
    counted_fields: tuple[str, ...] = ()
    # Extra record fields computed from the parsed row.
    derive: Callable[[dict], dict] | None = None
    # Group index -> type name, for files that hold one row group per type;
    # None for files with a single row list.
    sub_types: dict[int, SubTypeLabel] | None = None
    # Older row shapes, newest first, and the clients of the live row when
    # there are any.
    older_rows: tuple[OlderRow, ...] = ()
    live_clients: tuple[ClientRange, ...] = ()

    def _row(self, u16_fields: frozenset[str]) -> struct.Struct:
        return struct.Struct("<f" + "".join(self._code(name, u16_fields) for name in self.fields))

    def _code(self, name: str, u16_fields: frozenset[str]) -> str:
        if name in self.float_fields:
            return "f"
        if name in self.i64_fields:
            return "q"
        return "H" if name in u16_fields else "I"

    @property
    def row(self) -> struct.Struct:
        """The live row, up to the counted list."""
        return self._row(frozenset())

    @property
    def layouts(self) -> tuple[RowLayout, ...]:
        """Every row shape, newest first."""
        return (
            RowLayout(LIVE_LAYOUT, self.row, self.live_clients),
            *(RowLayout(older.number, self._row(older.u16_fields), older.clients) for older in self.older_rows),
        )


FISHING = MasteryTable(
    file_name="fishingstatdata.bss",
    fields=("rate",),
    columns=(ShownColumn("rate", "prizeCatchRate"),),
)

COOKING = MasteryTable(
    file_name="cookingstatdata.bss",
    fields=(
        "speed_cook_rate",
        "basic_max_drop_rate",
        "add_critical_drop_rate",
        "add_critical_max_drop_rate",
        "add_royal_trade_bonus",
    ),
    columns=(
        ShownColumn("speed_cook_rate", "massCooking"),
        ShownColumn("basic_max_drop_rate", "maxDishes"),
        ShownColumn("add_critical_drop_rate", "higherGradeDish"),
        ShownColumn("add_critical_max_drop_rate", "maxHigherGradeDishes"),
        ShownColumn("add_royal_trade_bonus", "imperialProfit"),
    ),
)

# hunting_rate is the sheet's AddDropCountRate_0, the only pair field that is not 0 from client 911 on.
HUNTING = MasteryTable(
    file_name="huntingstatdata.bss",
    fields=(
        "add_drop_rate_0",
        "hunting_rate",
        "add_drop_rate_1",
        "add_drop_count_rate_1",
        "add_drop_rate_2",
        "add_drop_count_rate_2",
        "add_drop_rate_3",
        "add_drop_count_rate_3",
    ),
    columns=(ShownColumn("hunting_rate", "butcheringRate"),),
)

ALCHEMY = MasteryTable(
    file_name="alchemystatdata.bss",
    fields=(
        "basic_max_drop_rate",
        "add_royal_trade_bonus",
        "event_drop_key_1",
        "event_drop_rate_0",
        "event_drop_key_2",
        "event_drop_rate_1",
        "event_drop_key_3",
        "event_drop_rate_2",
        "event_drop_rate",
    ),
    columns=(
        ShownColumn("basic_max_drop_rate", "maxProducts"),
        ShownColumn("extra_basic_item_rate", "extraBasicItems", CellFormat.RATE_3),
        ShownColumn("extra_special_item_rate", "extraSpecialItems", CellFormat.RATE_3),
        ShownColumn("extra_rare_item_rate", "extraRareItems", CellFormat.RATE_3),
        ShownColumn("add_royal_trade_bonus", "imperialProfit"),
    ),
    derive=extra_item_rates,
    # Client 2726 widened the three keys from u16 to u32.
    older_rows=(
        OlderRow(
            1, frozenset({"event_drop_key_1", "event_drop_key_2", "event_drop_key_3"}), (ClientRange(946, 2717),),
        ),
    ),
    live_clients=(ClientRange(2726),),
)

# The counted values follow CppEnums.ServantStatType. The Lua reads the first
# four (getVariedStatByIndex 0 to 3), no UI shows the cannon four, and clients
# before 1338 do not store them.
SAIL = MasteryTable(
    file_name="sailstatdata.bss",
    fields=(
        "add_pv",
        "value_count",
    ),
    counted_fields=(
        "acceleration",
        "max_move_speed",
        "cornering_speed",
        "brake_speed",
        "cannon_cool_time",
        "cannon_accuracy",
        "max_length",
        "max_angle",
    ),
    columns=(
        ShownColumn("acceleration", "accel"),
        ShownColumn("max_move_speed", "speed"),
        ShownColumn("cornering_speed", "turn"),
        ShownColumn("brake_speed", "brake"),
    ),
    float_fields=frozenset({"add_pv"}),
)

# Columns in tooltip order (rate1 to rate3), which differs from row order.
TRAINING = MasteryTable(
    file_name="trainingstatdata.bss",
    fields=("add_horse_capture_rate", "add_mating_rate", "add_vehicle_experience_rate"),
    columns=(
        ShownColumn("add_horse_capture_rate", "horseCaptureRate"),
        ShownColumn("add_vehicle_experience_rate", "mountExp"),
        ShownColumn("add_mating_rate", "higherTierHorse"),
    ),
)

# Pairs of getCollectingStatAddDropRate(i) and getCollectingStatAddDropCountRate(i)
# for the basic, special and rare resources; the Lua does not read the fourth pair.
GATHERING = MasteryTable(
    file_name="collectingstatdata.bss",
    fields=(
        "add_drop_rate_0",
        "add_drop_count_rate_0",
        "add_drop_rate_1",
        "add_drop_count_rate_1",
        "add_drop_rate_2",
        "add_drop_count_rate_2",
        "add_drop_rate_3",
        "add_drop_count_rate_3",
    ),
    columns=(
        ShownColumn("add_drop_rate_0", "basicDropRate"),
        ShownColumn("add_drop_count_rate_0", "basicQuantity"),
        ShownColumn("add_drop_rate_1", "specialDropRate"),
        ShownColumn("add_drop_count_rate_1", "specialQuantity"),
        ShownColumn("add_drop_rate_2", "rareDropRate"),
        ShownColumn("add_drop_count_rate_2", "rareQuantity"),
    ),
    sub_types=GATHERING_TYPES,
)

# count_rate is what ToClient_getManufacturingStatCountRate returns, the
# number of mass processing batches.
PROCESSING = MasteryTable(
    file_name="manufacturingstat.bss",
    fields=("reduction_time_rate", "count_rate"),
    i64_fields=frozenset({"count_rate"}),
    columns=(
        ShownColumn("count_rate", "massProcessBatches", CellFormat.COUNT),
        ShownColumn("reduction_time_rate", "timeReduction"),
    ),
    sub_types=PROCESSING_TYPES,
)

MASTERY_TABLES: tuple[MasteryTable, ...] = (
    FISHING,
    COOKING,
    HUNTING,
    ALCHEMY,
    SAIL,
    TRAINING,
    GATHERING,
    PROCESSING,
)
