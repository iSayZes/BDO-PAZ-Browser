"""Layouts of the quiz, photo mode and world map option tables that fit the PABR value tables.

Each file's doc is `docs/file-formats/bss/<stem>_bss.md`. The quiz names follow
the `Social_Quiz` sheet of a private server's `DataSheets.bexcel` on client
1784, the photo mode name the client Lua of client 3482; the photo mode
table has a layout per client range. No source names a
field of `worldmapoptionstaticstatusmanager.bss`, so its view shows the row
bytes. `classinputdata.bss` and `classcooltimeuilist.bss` of the same batch
have rows of their own size and their own handlers (`_bss/classinputdata/`,
`_bss/classcooltimeuilist/`).
"""

from __future__ import annotations

from _common.client_versions import ClientRange
from _common.contents_group import contents_groups_text
from .layout import NameLookup, RowCount, TextRef, ValueField, ValueTable, unknown_fields
from .rosewar_names import game_key_text
from .ui_names import quiz_action_text, quiz_answer_text


# The world position of a worldmapoptionstaticstatusmanager.bss row: x, y, z.
_POSITION_AXES = 3


def _photo_mode_table(
    file_name: str,
    clients: tuple[ClientRange, ...],
    tail: tuple[ValueField, ...] = (),
    older_layouts: tuple[ValueTable, ...] = (),
) -> ValueTable:
    """One layout of the photo mode weather presets; the layouts differ in `tail` only.

    The handler registers the file names of `older_layouts` too.
    """
    return ValueTable(
        file_name,
        (
            ValueField("unknown_00", "I"),
            ValueField(
                "weather_name_ref",
                "I",
                text=TextRef("weather_name", "weatherNameKey", NameLookup("weather", "weather", game_key_text)),
            ),
        ),
        RowCount.COUNTED,
        count_key="weatherPresets",
        tail=tail,
        index_column="weatherPreset",
        older_file_names=tuple(layout.file_name for layout in older_layouts),
        clients=clients,
        older_layouts=older_layouts,
    )


# Layout 1, photomodestaticstatus.bss: the string table follows the rows.
_PHOTO_MODE_LAYOUT_1 = _photo_mode_table("photomodestaticstatus.bss", (ClientRange(1933, 3483),))
# Layout 2, photomodestaticstatusmanager.bss from client 3537 on: a u32-counted
# list of u16 region keys after the rows.
_PHOTO_MODE_LAYOUT_2 = _photo_mode_table(
    "photomodestaticstatusmanager.bss",
    (ClientRange(3537),),
    (ValueField("unknown_region_keys", "H", is_counted_list=True),),
    (_PHOTO_MODE_LAYOUT_1,),
)


UI_TABLES: tuple[ValueTable, ...] = (
    ValueTable(
        "quizactionstaticstatus.bss",
        (
            ValueField("answer_type", "B", "answerType", display=quiz_answer_text),
            ValueField("action_hashes", "I", "quizActions", display=quiz_action_text, is_counted_list=True),
            ValueField(
                "contents_group_hashes",
                "I",
                "contentsGroups",
                is_counted_list=True,
                list_display=contents_groups_text,
            ),
        ),
        RowCount.COUNTED,
        count_key="quizAnswers",
    ),
    _PHOTO_MODE_LAYOUT_2,
    ValueTable(
        "worldmapoptionstaticstatusmanager.bss",
        (
            *unknown_fields((0x00, "H"), (0x02, "H")),
            ValueField("unknown_04", "f", fixed_count=_POSITION_AXES),
        ),
        RowCount.COUNTED,
    ),
)
