"""Enhancement difficulty names (`enchant_difficulty`).

`CppEnums.EnchantDifficulty` in `global_define_cpp_enum.luac` numbers the names `0`
to `3` on client 3561. `panel_tooltip_item.luac` compares with a fifth one,
`__eEnchantDifficulty_NotExtractHard`, which leaves `4` for it, the only other value
items store. See Enchant Difficulty in itemenchantbackend_dbss.md.
"""

from __future__ import annotations

# The item tooltip shows no difficulty line.
NO_ENCHANT_DIFFICULTY = 0

ENCHANT_DIFFICULTY_NAMES: tuple[str, ...] = ("None", "Easy", "Normal", "Hard", "NotExtractHard")
