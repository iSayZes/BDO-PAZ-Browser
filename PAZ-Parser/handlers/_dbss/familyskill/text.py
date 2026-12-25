"""Texts of the family skills: the LOC names, shared with `familyskillcommon.bss`, and the module values."""

from __future__ import annotations

from _common.inline_text import decode_inline_text
from _common.loc import loc_tagged, loc_text
from _common.rate import rate_percent


# LOC type 69, keyed by the family skill key: the name at str_id4 0, the description at 1.
LOC_FAMILY_SKILL = 69
_DESCRIPTION_ID4 = 1
# Key 99 is no skill: it holds the window's text, the `description_kr` of familyskillcommon.bss.
_COMMON_DESCRIPTION_KEY = 99
# Black Spirit's Rage recovery: a parameter of 1 is 0.01% (familyskill_dbss.md, Modules).
_RAGE_MODULE = 2
_RAGE_PARAMS_PER_PERCENT = 100
# Marketplace fee cut, on the 1,000,000 = 100% scale.
_FEE_MODULE = 3


def family_skill_name(key: int, name_kr: str = "") -> str:
    """The skill's name in the user's language, else `name_kr`."""
    return loc_text(LOC_FAMILY_SKILL, key) or name_kr


def family_skill_description(key: int, description_kr: str) -> str:
    """The skill's description in the user's language, else `description_kr`."""
    return loc_text(LOC_FAMILY_SKILL, key, _DESCRIPTION_ID4) or description_kr


def common_description_tagged(description_kr: str) -> str:
    """The window text with its PA tags in the user's language, else `description_kr`."""
    return loc_tagged(LOC_FAMILY_SKILL, _COMMON_DESCRIPTION_KEY) or decode_inline_text(description_kr)


def module_value_text(module_no: int, param: int) -> str:
    """`+1` for a flat bonus, `0.05%` or `0.5%` for the two percent modules."""
    if module_no == _RAGE_MODULE:
        return f"{param / _RAGE_PARAMS_PER_PERCENT:g}%"
    if module_no == _FEE_MODULE:
        return rate_percent(param)
    return f"+{param}"
