"""Cell text of the Shadow Arena and crew match tables in `shadowarena_tables.py`."""

from __future__ import annotations

from types import MappingProxyType

from _common.binary import whole_float
from _common.class_type import class_name
from _common.string_hash import ascii_key_hash
from _dbss.characterstatic.parser import NO_CLASS_TYPE


_LIST_SEPARATOR = ", "
# Decimals of a stored f32 the cell keeps: `0.8` is stored as 0.800000011920929.
_FLOAT_DIGITS = 6
# The instance field key of an unset option.
_NO_FIELD = 0xFFFF
# The action names of the `BattleLoyaleOption_Table` and `CrewBattleFieldOption`
# sheets of the version 1784 server datasheets; the hashes the files store are the
# hashes of these names (shadowarenagameoption_bss.md, crewmatchoption_bss.md).
_ACTION_NAMES: tuple[str, ...] = ("WAIT_2", "DIE_JUMP", "SOCIAL_Cheer", "SOCIAL_CRY")
_ACTIONS = MappingProxyType({ascii_key_hash(name): name for name in _ACTION_NAMES})


def action_text(action_hash: int) -> str:
    """The sheet's action name of a hash, else the hash as `0x2FBB89AB`; `-` for 0."""
    if action_hash == 0:
        return "-"
    return _ACTIONS.get(action_hash, f"0x{action_hash:08X}")


def field_map_key_text(key: int) -> str:
    """An `instancefield.dbss` key, `-` for 0xFFFF."""
    return "-" if key == _NO_FIELD else str(key)


def tutorial_class_text(class_type: int) -> str:
    """The class type, `-` for `NO_CLASS_TYPE`."""
    return "-" if class_type == NO_CLASS_TYPE else str(class_type)


def tutorial_class_name(class_type: int) -> str:
    """The LOC name of the class or Shadow Arena hero (`53` Peony), '' for `NO_CLASS_TYPE`."""
    return "" if class_type == NO_CLASS_TYPE else class_name(class_type)


def float_text(value: float) -> str:
    """An f32 without the noise of its binary form: `0.800000011920929` -> `0.8`."""
    return str(whole_float(round(value, _FLOAT_DIGITS)))


def float_list_text(values: list[float]) -> str:
    """`0.1, 0.8, 0.3, 1`: every value of an f32 list, in list order."""
    return _LIST_SEPARATOR.join(float_text(value) for value in values)
