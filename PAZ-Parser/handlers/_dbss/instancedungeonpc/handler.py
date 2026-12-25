"""instancedungeonpc.dbss preview handler: the base stats of each class in an instance dungeon."""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from bdo_models import PazEntry

from _common.class_type import LOC_CLASS
from _common.html import Column, e
from _common.loc import loc_text
from _common.offset_table import OffsetTableHandler, keyed_offset_handler
from _common.row_table import RowTableHandler
from .parser import (
    ATTACK_TYPES,
    FILE_NAME,
    KEY_FIELD,
    OFFSET_FILE,
    parse_instancedungeonpc_records,
    parse_instancedungeonpcoffset_rows,
)


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
_TYPE_SEPARATOR = " / "

# (record field, label key) of the number columns after the class.
_STAT_COLUMNS = (("hp", "maxHp"), ("mp", "maxMp"), ("hp_regen", "hpRegen"), ("mp_regen", "mpRegen"))
# (field after the attack type, label key): one column holds the melee, ranged and magic value.
_TYPED_COLUMNS = (
    ("attack_dice", "attack"),
    ("accuracy", "accuracy"),
    ("evasion", "evasion"),
    ("hidden_evasion", "hiddenEvasion"),
    ("damage_reduction", "damageReduction"),
    ("hidden_damage_reduction", "hiddenDamageReduction"),
)


def instance_dungeon_pc_offset_handler() -> OffsetTableHandler:
    return keyed_offset_handler(_LANG_DIR, parse_instancedungeonpcoffset_rows, KEY_FIELD, "classType")


def _value_text(value: str | float) -> str:
    """Attack dice as stored, an f32 stat in its short form (`10.7`)."""
    return value or _EMPTY if isinstance(value, str) else f"{value:g}"


def _typed_text(record: dict, field: str) -> str:
    """`1d6 / 1d6 / 1d6`: the melee, ranged and magic value of one stat."""
    return _TYPE_SEPARATOR.join(_value_text(record[f"{attack_type}_{field}"]) for attack_type in ATTACK_TYPES)


class InstanceDungeonPcHandler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def companions(self, entry: PazEntry) -> list[str]:
        folder = entry.internal_path.rsplit("/", 1)[0]
        return [f"{folder}/{OFFSET_FILE}"]

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["classType"], "num", sort_key=KEY_FIELD),
            Column(labels["class"], sort_key="class_name"),
            *(Column(labels[label], "num", sort_key=field) for field, label in _STAT_COLUMNS),
            *(Column(labels[label]) for _, label in _TYPED_COLUMNS),
        ]

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        records = parse_instancedungeonpc_records(data, companions.get(OFFSET_FILE, b""))
        return [
            {**record, "class_name": None if record[KEY_FIELD] is None else loc_text(LOC_CLASS, record[KEY_FIELD]) or None}
            for record in records
        ]

    def cells(self, record: dict) -> list[str]:
        class_type = record[KEY_FIELD]
        return [
            _EMPTY if class_type is None else e(class_type),
            e(record["class_name"] or _EMPTY),
            *(e(record[field]) for field, _ in _STAT_COLUMNS),
            *(e(_typed_text(record, field)) for field, _ in _TYPED_COLUMNS),
        ]
