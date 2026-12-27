"""The nine layouts of `redbattlefieldstaticstatusmanager.bss` (`docs/file-formats/bss/redbattlefieldstaticstatusmanager_bss.md`).

The file is one record that grew by a few settings at a time. A file with a
win list of two items also fills a longer layout with an empty win list:
Layout 2 files fill Layout 3, Layout 3 files Layout 7 and Layout 5 files
Layout 8. One u64 setting then reads as `_U64_SETTING_LIMIT` or more, so the
wrong layout raises and each file fits one.
"""

from __future__ import annotations

from dataclasses import replace

from _common.client_versions import ClientRange
from .guild_names import reward_item_text
from .layout import NameLookup, TextRef, ValueField, ValueTable, unknown_fields, without_fields
from .rosewar_names import game_key_text


_FILE_NAME = "redbattlefieldstaticstatusmanager.bss"
# Every u64 setting is below 1,000 on every client. In a file of another
# layout a u64 covers two u32 fields and reads as at least this.
_U64_SETTING_LIMIT = 1 << 32


def _u64_setting(offset: int) -> ValueField:
    return ValueField(f"unknown_{offset:02x}", "Q", limit=_U64_SETTING_LIMIT)


def _reward_items(name: str, column: str) -> ValueField:
    """A u32-counted list of (u32 item key, u64 item count)."""
    return ValueField(name, "IQ", column, display=reward_item_text, is_counted_list=True)


_LAYOUT_9_FIELDS: tuple[ValueField, ...] = (
    *unknown_fields((0x04, "I")),
    _u64_setting(0x08),
    *unknown_fields(
        (0x10, "H"),
        (0x12, "H"),
        (0x14, "f"),
        (0x18, "f"),
        (0x1C, "f"),
        (0x20, "H"),
        (0x22, "I"),
        (0x26, "f"),
        (0x2A, "f"),
        (0x2E, "f"),
        (0x32, "I"),
    ),
    _u64_setting(0x36),
    _u64_setting(0x3E),
    _u64_setting(0x46),
    *unknown_fields((0x4E, "I"), (0x52, "I"), (0x56, "I"), (0x5A, "I"), (0x5E, "I")),
    _u64_setting(0x62),
    _u64_setting(0x6A),
    *unknown_fields((0x72, "I"), (0x76, "I"), (0x7A, "I"), (0x7E, "I"), (0x82, "I")),
    ValueField("banner_text_sheet_ref", "I", text=TextRef("banner_text_sheet")),
    ValueField(
        "banner_text_key_ref",
        "I",
        text=TextRef("banner_text_key", "bannerTextKey", NameLookup("banner_text", "bannerText", game_key_text)),
    ),
    ValueField("banner_texture_ref", "I", text=TextRef("banner_texture", "bannerTexture")),
    ValueField("map_texture_ref", "I", text=TextRef("map_texture", "mapTexture")),
    _reward_items("win_reward_items", "victoryRewards"),
    _reward_items("lose_reward_items", "defeatRewards"),
)
_LAYOUT_8_FIELDS = without_fields(
    _LAYOUT_9_FIELDS, "banner_text_sheet_ref", "banner_text_key_ref", "banner_texture_ref", "map_texture_ref"
)
_LAYOUT_7_FIELDS = without_fields(_LAYOUT_8_FIELDS, "unknown_82")
_LAYOUT_6_FIELDS = without_fields(_LAYOUT_7_FIELDS, "unknown_72", "unknown_76", "unknown_7a", "unknown_7e")
_LAYOUT_5_FIELDS = without_fields(_LAYOUT_6_FIELDS, "unknown_52")
_LAYOUT_4_FIELDS = without_fields(_LAYOUT_5_FIELDS, "unknown_6a")
# Layouts 1 to 3 have two more u16 between unknown_10 and unknown_12.
_UP_TO_UNKNOWN_10 = 3
_LAYOUT_3_FIELDS = (
    *_LAYOUT_4_FIELDS[:_UP_TO_UNKNOWN_10],
    ValueField("unknown_after_unknown_10", "H"),
    ValueField("unknown_before_unknown_12", "H"),
    *_LAYOUT_4_FIELDS[_UP_TO_UNKNOWN_10:],
)
_LAYOUT_2_FIELDS = without_fields(_LAYOUT_3_FIELDS, "unknown_3e", "unknown_5a", "unknown_5e", "unknown_62")
_LAYOUT_1_FIELDS = without_fields(_LAYOUT_2_FIELDS, "unknown_46", "unknown_4e", "unknown_56")


def _layout(fields: tuple[ValueField, ...], clients: ClientRange) -> ValueTable:
    return ValueTable(_FILE_NAME, fields, clients=(clients,))


RED_BATTLEFIELD = replace(
    _layout(_LAYOUT_9_FIELDS, ClientRange(3275)),
    older_layouts=(
        _layout(_LAYOUT_8_FIELDS, ClientRange(3258, 3267)),
        _layout(_LAYOUT_7_FIELDS, ClientRange(3242, 3251)),
        _layout(_LAYOUT_6_FIELDS, ClientRange(3235, 3235)),
        _layout(_LAYOUT_5_FIELDS, ClientRange(2849, 3229)),
        _layout(_LAYOUT_4_FIELDS, ClientRange(2844, 2844)),
        _layout(_LAYOUT_3_FIELDS, ClientRange(2819, 2834)),
        _layout(_LAYOUT_2_FIELDS, ClientRange(2811, 2811)),
        _layout(_LAYOUT_1_FIELDS, ClientRange(2803, 2803)),
    ),
)
