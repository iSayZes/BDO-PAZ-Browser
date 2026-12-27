"""Layouts of the client, sound and web option tables that fit the PABR value tables.

Each file's doc is `docs/file-formats/bss/<stem>_bss.md`. The field names follow
the sheets of the version 1784 server datasheets
(`CharacterLobby_Table`, `BgmState_Table`, `BgmStateSA_Table`, `SA_Web_URL`
and `Leddevice`). `weburl.bss` has rows of its own size and its own handler
(`_bss/weburl/`).
"""

from __future__ import annotations

from dataclasses import replace

from _common.client_versions import ClientRange
from .client_names import rgb_text
from .fields import CHARACTER_KEY, with_narrow_keys
from .layout import RowCount, TextRef, ValueField, ValueTable


def _text(name: str, column: str) -> ValueField:
    """A string-table index `<name>_ref`; the record keeps its string as `<name>`."""
    return ValueField(f"{name}_ref", "I", text=TextRef(name, column))


# The URLs of sha_weburl.bss. The source sheet has one CashShop column, stored three times.
# Each older layout ends earlier in this list.
_SHA_WEB_URL_FIELDS = (
    _text("record_client", "recordClient"),
    _text("event_banner", "eventBanner"),
    _text("cash_shop", "cashShop"),
    ValueField("cash_shop_ref_dup", "I"),
    ValueField("cash_shop_ref_dup2", "I"),
    _text("replay", "replay"),
    _text("payment", "payment"),
)

# The row key of the two background music tables (bgmstate_bss.md, bgmstatesa_bss.md).
_BGM_INDEX = ValueField("index", "H", "index")
_BGM_EVENT_NAME = _text("event_name", "eventName")
_BGM_EVENT = _text("bgm_event", "bgmEvent")
_BGM_PROCESSOR_TYPE = ValueField("processor_type", "B", "processorType")
_BGM_LOBBY_MODE = ValueField("lobby_mode", "B", "lobbyMode")
_BGM_GAME_CONDITION = _text("game_condition", "gameCondition")
# The fields the older layouts of both tables have and the newest lack. The
# handler shows the newest layout's columns, so these get none.
_BGM_BANK_NAME = ValueField("bank_name_ref", "I", text=TextRef("bank_name"))
_BGM_MUSIC_INDEX = ValueField("music_index", "I")


def _bgm_table(
    file_name: str, fields: tuple[ValueField, ...], count_key: str, clients: ClientRange
) -> ValueTable:
    return ValueTable(
        file_name,
        fields,
        RowCount.COUNTED,
        count_key=count_key,
        first_fields=(_BGM_INDEX.name,),
        clients=(clients,),
    )


# Layout 2 stores the key first and the bank name and music index next to
# the event name, and Layout 1 has client_type and no music_index.
_BGM_STATE = replace(
    _bgm_table(
        "bgmstate.bss",
        (_BGM_EVENT_NAME, _BGM_EVENT, _BGM_INDEX, _BGM_PROCESSOR_TYPE, _BGM_LOBBY_MODE),
        "bgmStates",
        ClientRange(1886),
    ),
    older_layouts=(
        _bgm_table(
            "bgmstate.bss",
            (_BGM_INDEX, _BGM_PROCESSOR_TYPE, _BGM_LOBBY_MODE, _BGM_BANK_NAME, _BGM_EVENT_NAME, _BGM_MUSIC_INDEX),
            "bgmStates",
            ClientRange(1267, 1881),
        ),
        _bgm_table(
            "bgmstate.bss",
            (
                _BGM_INDEX,
                ValueField("client_type", "B"),
                _BGM_PROCESSOR_TYPE,
                _BGM_LOBBY_MODE,
                _BGM_BANK_NAME,
                _BGM_EVENT_NAME,
            ),
            "bgmStates",
            ClientRange(1250, 1261),
        ),
    ),
)
# Layout 1 stores the key first, with the bank name and music index.
_BGM_STATE_SA = replace(
    _bgm_table(
        "bgmstatesa.bss",
        (_BGM_EVENT_NAME, _BGM_EVENT, _BGM_GAME_CONDITION, _BGM_INDEX),
        "gameConditions",
        ClientRange(1886),
    ),
    older_layouts=(
        _bgm_table(
            "bgmstatesa.bss",
            (_BGM_INDEX, _BGM_BANK_NAME, _BGM_EVENT_NAME, _BGM_MUSIC_INDEX, _BGM_GAME_CONDITION),
            "gameConditions",
            ClientRange(1267, 1881),
        ),
    ),
)

_LED_EFFECTS = (_text("asus", "asus"), _text("razer", "razer"))
_LED_KEYS = (ValueField("device_type", "H", "deviceType"), ValueField("animation_no", "H", "animationNo"))
_LED_DEVICE = ValueTable(
    "leddevice.bss",
    (*_LED_KEYS, *_LED_EFFECTS, ValueField("real_rgb", "i", "realRgb", display=rgb_text)),
    RowCount.COUNTED,
    count_key="ledEffects",
    first_fields=("animation_no",),
    clients=(ClientRange(1335),),
)
# Layout 3 cuts the colour to its low 16 bits, which give no colour to show, so
# real_rgb_low has no column. Layout 2 has no colour, Layout 1 no device type either.
_LED_DEVICE = replace(
    _LED_DEVICE,
    older_layouts=(
        replace(
            _LED_DEVICE,
            fields=(*_LED_KEYS, *_LED_EFFECTS, ValueField("real_rgb_low", "h")),
            clients=(ClientRange(1321, 1333),),
        ),
        replace(_LED_DEVICE, fields=(*_LED_KEYS, *_LED_EFFECTS), clients=(ClientRange(1156, 1319),)),
        replace(
            _LED_DEVICE,
            fields=(ValueField("animation_no", "B", "animationNo"), *_LED_EFFECTS),
            clients=(ClientRange(1137, 1149),),
        ),
    ),
)


CLIENT_TABLES: tuple[ValueTable, ...] = (
    with_narrow_keys(
        ValueTable(
            "characterlobby.bss",
            (
                CHARACTER_KEY,
                ValueField("zoom_in_max", "f", "zoomInMax"),
                ValueField("zoom_out_max", "f", "zoomOutMax"),
            ),
            RowCount.COUNTED,
            count_key="lobbyCharacters",
        ),
        1109,
    ),
    _BGM_STATE,
    _BGM_STATE_SA,
    ValueTable(
        "sha_weburl.bss",
        _SHA_WEB_URL_FIELDS,
        clients=(ClientRange(1485),),
        older_layouts=(
            ValueTable("sha_weburl.bss", _SHA_WEB_URL_FIELDS[:6], clients=(ClientRange(1481, 1481),)),
            ValueTable("sha_weburl.bss", _SHA_WEB_URL_FIELDS[:5], clients=(ClientRange(1358, 1474),)),
            ValueTable("sha_weburl.bss", _SHA_WEB_URL_FIELDS[:1], clients=(ClientRange(1355, 1355),)),
        ),
    ),
    _LED_DEVICE,
)
