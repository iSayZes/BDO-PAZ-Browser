"""Which copy the doc check reads when several PAZ paths share a file name."""
from __future__ import annotations

from bdo_models import PazEntry
from cli.game_files import base_copies, x64_copies


def _entry(path: str) -> PazEntry:
    return PazEntry("pad00001.paz", path, 0, 0, 0, 0, 0)


def test_the_base_copy_wins_over_a_language_folder_copy() -> None:
    base = _entry("gamecommondata/binary/regioninfo_linkandcheckvalid2.bss")
    language = _entry("gamecommondata/binary/en/regioninfo_linkandcheckvalid2.bss")

    assert base_copies([language, base]) == [base]


def test_copies_at_the_same_depth_stay_ambiguous() -> None:
    first = _entry("mapdata_real/spawnplacementfieldgrid/1/fileinfo.bss")
    second = _entry("mapdata_real/spawnplacementfieldgrid/2/fileinfo.bss")

    assert base_copies([first, second]) == [first, second]


def test_the_64_bit_script_wins_over_its_32_bit_twin() -> None:
    x64 = _entry("luacscript/x64/widget/tooltip/panel_tooltip_item.luac")
    x86 = _entry("luacscript/x86/widget/tooltip/panel_tooltip_item.luac")

    assert x64_copies([x86, x64]) == [x64]


def test_a_32_bit_script_without_a_twin_at_its_path_stays() -> None:
    x86 = _entry("luacscript/x86/widget/tooltip/panel_tooltip_item.luac")
    elsewhere = _entry("luacscript/x64/window/panel_tooltip_item.luac")

    assert x64_copies([x86]) == [x86]
    assert x64_copies([x86, elsewhere]) == [x86, elsewhere]
