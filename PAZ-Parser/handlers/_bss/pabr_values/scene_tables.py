"""Layouts of the area event, loading movie, cutscene and region drop list tables.

None of them is in the live client any more, so each layout's `clients` ends
before it. The doc of each file is `docs/file-formats/bss/<stem>_bss.md`. The
field names follow a private server's sheets on client 1784.
"""

from __future__ import annotations

from dataclasses import replace

from _common.client_versions import ClientRange
from _common.offset_table import offset_text
from _common.town import town_name
from .layout import (
    Framing,
    NameLookup,
    RowCount,
    TextRef,
    ValueField,
    ValueTable,
    fields_through,
    unknown_fields,
    without_fields,
)


_REGION_KEY = ValueField("region_key", "H", "regionKey", NameLookup("region_name", "region", town_name))


def _string(name: str, column: str) -> ValueField:
    """A string-table index stored as `<name>_ref`, its string as `name`."""
    return ValueField(f"{name}_ref", "I", text=TextRef(name, column))


# areaeventcalltable_bss.md: Layout 1 ends a row at param_0_ref.
_AREA_EVENT_FIELDS: tuple[ValueField, ...] = (
    ValueField("position_x", "f", "x"),
    ValueField("position_y", "f", "y"),
    ValueField("position_z", "f", "z"),
    ValueField("index", "I", "index"),
    ValueField("radius", "f", "radius"),
    ValueField("param_type", "B", "paramType"),
    _string("param_0", "param0"),
    ValueField("cool_time", "q", "coolTime"),
    ValueField("unknown_21", "q"),
)
_AREA_EVENT = ValueTable(
    "areaeventcalltable.bss",
    _AREA_EVENT_FIELDS,
    RowCount.COUNTED,
    count_key="areaEvents",
    first_fields=("index",),
    clients=(ClientRange(1698, 1897),),
)
_AREA_EVENT_CALL = replace(
    _AREA_EVENT,
    older_layouts=(
        replace(_AREA_EVENT, fields=fields_through(_AREA_EVENT_FIELDS, "param_0_ref"), clients=(ClientRange(1690, 1690),)),
    ),
)

# loadingmoviepathinfo_bss.md: Layout 1 has one string index after the movie, not two.
_MOVIE_FIELDS: tuple[ValueField, ...] = (
    ValueField("movie_contents_type", "B", "movieContentsType"),
    _string("bink_path", "binkPath"),
    _string("web_path", "webPath"),
    _string("image_path", "imagePath"),
)
_LOADING_MOVIE_PATH = ValueTable(
    "loadingmoviepathinfo.bss",
    _MOVIE_FIELDS,
    RowCount.COUNTED,
    count_key="loadingMovies",
    clients=(ClientRange(1608, 2005),),
    older_layouts=(
        ValueTable(
            "loadingmoviepathinfo.bss",
            (
                *fields_through(_MOVIE_FIELDS, "bink_path_ref"),
                ValueField("unknown_str_ref", "I", text=TextRef("unknown_str")),
            ),
            RowCount.COUNTED,
            count_key="loadingMovies",
            clients=(ClientRange(1504, 1504),),
        ),
    ),
)

# newcutscenedatatable_bss.md: Layout 1 has no unknown_16. The rows of clients
# 1790 to 1854 are empty and fit both.
_CUTSCENE_FIELDS: tuple[ValueField, ...] = (
    _REGION_KEY,
    # lookup3 hash of the file name without its `.pas` (`ascii_key_hash`).
    ValueField("cutscene_file_name_hash", "I", "cutsceneHash", display=offset_text),
    _string("cutscene_file_name", "cutsceneFile"),
    _string("start_condition", "startCondition"),
    _string("start_execute", "startExecute"),
    _string("end_execute", "endExecute"),
    *unknown_fields((0x16, "I")),
)
_CUTSCENE = ValueTable(
    "newcutscenedatatable.bss",
    _CUTSCENE_FIELDS,
    RowCount.COUNTED,
    count_key="cutscenes",
    first_fields=("cutscene_file_name_hash",),
    clients=(ClientRange(1790, 1921),),
)
_CUTSCENE_DATA = replace(
    _CUTSCENE,
    older_layouts=(
        replace(_CUTSCENE, fields=without_fields(_CUTSCENE_FIELDS, "unknown_16"), clients=(ClientRange(1759, 1784),)),
    ),
)


SCENE_TABLES: tuple[ValueTable, ...] = (
    _AREA_EVENT_CALL,
    _LOADING_MOVIE_PATH,
    _CUTSCENE_DATA,
    # The region keys of regiondropitem.dbss in the order of its `index`.
    ValueTable(
        "regiondropitemsortedregionkey.bss",
        (_REGION_KEY,),
        RowCount.COUNTED,
        Framing.BARE,
        "dropRegions",
        clients=(ClientRange(1239, 2959),),
    ),
)
