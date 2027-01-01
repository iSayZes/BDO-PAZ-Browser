"""User config in `paz_config.json` in the Data Folder: settings and per-file table sorts."""

from __future__ import annotations

import json
import logging
import os
import threading
from collections.abc import Callable, Collection
from pathlib import Path

import app_dirs
from file_retry import retry_while_in_use
from table_sort import TableSort

from .config_migrations import VERSION_KEY, current_version, migrate, needs_migration

# Where the config lived before the Data Folder; `bdo_app.main()` moves it over.
LEGACY_CONFIG_FILE = Path(__file__).parent.parent / app_dirs.CONFIG_NAME
# Next to the config: the last config that could not be read or migrated.
BACKUP_NAME = "paz_config.backup.json"

# {"buff.dbss": {"field": "duration_ms", "dir": "desc"}, ...}
_TABLE_SORT_KEY = "table_sort"

# The page's calls and the background threads share the config, and Windows
# refuses to replace a file another thread has open. Reentrant: a change reads
# and writes under one hold.
_config_lock = threading.RLock()


def config_file() -> Path:
    """`paz_config.json` in the Data Folder in use (`app_dirs.py`)."""
    return app_dirs.config_file()


def load_config() -> dict:
    """The saved settings, brought to the current config version (`config_migrations.py`).

    A config that isn't a JSON object, or can't be migrated, is renamed to
    `paz_config.backup.json` and the app starts with default settings, so the
    next save can't overwrite it. A migrated config is saved right away.
    """
    path = config_file()
    try:
        return _read_config(path)
    except OSError:
        logging.warning("Could not read the settings from %s", path, exc_info=True)
        return {}


def _read_config(path: Path) -> dict:
    """`load_config()` of `path`, but raises OSError when the file is there and can't be opened."""
    with _config_lock:
        try:
            text = retry_while_in_use(lambda: path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return {}
        return _parse_config(path, text)


def _parse_config(path: Path, text: str) -> dict:
    """The settings in `text`, migrated; {} after backing up a config that can't be used."""
    try:
        cfg = json.loads(text)
        if not isinstance(cfg, dict):
            raise ValueError(f"the settings are a JSON {type(cfg).__name__}, not an object")
        if not needs_migration(cfg):
            return cfg
        migrated = migrate(cfg)
    except Exception:
        # Any failure, a bug in a migration step included: the app must still start.
        logging.warning("Could not read the settings in %s, starting with defaults", path, exc_info=True)
        _back_up(path)
        return {}

    _write_config(path, migrated)
    return migrated


def show_pa_tags_setting(cfg: dict) -> bool:
    """The "Show game text tags" setting; off unless saved as true."""
    return cfg.get("show_pa_tags") is True


def handled_only_setting(cfg: dict) -> bool:
    """The "Show only handled tables" setting; off unless saved as true."""
    return cfg.get("handled_only") is True


EDIT_ACCEPTED_KEY = "edit_warning_accepted"


def edit_accepted_setting(cfg: dict) -> bool:
    """True once the editor's warning about the live servers was accepted."""
    return cfg.get(EDIT_ACCEPTED_KEY) is True


# The PAZ folders of live clients the user chose to write to, one question each.
_LIVE_FOLDERS_KEY = "live_folders_accepted"


def is_live_folder_accepted(cfg: dict, paz_root: Path) -> bool:
    """True once the user said yes to writing into the live client in `paz_root`."""
    return app_dirs.normalized_path(paz_root) in _live_folders(cfg)


def accept_live_folder(paz_root: Path) -> None:
    """Remember that yes, so the folder is not asked about again."""
    folder = app_dirs.normalized_path(paz_root)

    def add(cfg: dict) -> dict | None:
        folders = _live_folders(cfg)
        return None if folder in folders else {_LIVE_FOLDERS_KEY: [*folders, folder]}

    _update_config(add)


def _live_folders(cfg: dict) -> list[str]:
    saved = cfg.get(_LIVE_FOLDERS_KEY)
    return [folder for folder in saved if isinstance(folder, str)] if isinstance(saved, list) else []


EDIT_UNKNOWN_FIELDS_KEY = "edit_unknown_fields"


def edit_unknown_fields_setting(cfg: dict) -> bool:
    """The Edit tab's "Edit unknown fields" choice; off unless saved as true."""
    return cfg.get(EDIT_UNKNOWN_FIELDS_KEY) is True


SHOW_UNKNOWN_FIELDS_KEY = "show_unknown_fields"


def show_unknown_fields_setting(cfg: dict) -> bool:
    """The "Show unknown fields" choice of the Columns menu, for every table; off unless saved as true."""
    return cfg.get(SHOW_UNKNOWN_FIELDS_KEY) is True


def check_app_updates_setting(cfg: dict) -> bool:
    """The exe's "Check for updates on start" setting; on unless saved as false."""
    return cfg.get("check_app_updates") is not False


def keep_map_updated_setting(cfg: dict) -> bool:
    """The "Keep map updated" setting; off until the Map view's first build turns it on."""
    return cfg.get("keep_map_updated") is True


def update_handlers_setting(cfg: dict) -> bool:
    """The exe's "Update handlers on start" setting; on unless saved as false."""
    return cfg.get("update_handlers") is not False


# "Parsed table cache": never, when a table is opened, or every table in the background.
RECORDS_CACHE_MODES = ("off", "open", "all")
_DEFAULT_RECORDS_CACHE_MODE = "open"


def records_cache_setting(cfg: dict) -> str:
    """The "Parsed table cache" mode; "open" unless a valid mode is saved."""
    mode = cfg.get("records_cache")
    return mode if mode in RECORDS_CACHE_MODES else _DEFAULT_RECORDS_CACHE_MODE


def dismissed_loc_warnings(cfg: dict) -> frozenset[str]:
    """Languages whose missing-LOC corner warning was dismissed for good."""
    codes = cfg.get("loc_warning_dismissed")
    return frozenset(code for code in codes if isinstance(code, str)) if isinstance(codes, list) else frozenset()


# The bottom bar's Output folder, where Extract writes.
OUTPUT_PATH_KEY = "output_path"
# Longer than any Windows path; a longer value is not a folder.
_OUTPUT_PATH_MAX_LENGTH = 32767


def output_path_setting(cfg: dict) -> str:
    """The saved Output folder; '' when none is saved."""
    path = cfg.get(OUTPUT_PATH_KEY)
    return path if isinstance(path, str) and len(path) <= _OUTPUT_PATH_MAX_LENGTH else ""


# The Map view's Filters panel (map-filters.js): {"choices": {card: {row: on}},
# "collapsed": [card, ...], "open": bool}, only the toggles the user changed.
MAP_FILTERS_KEY = "map_filters"
# More cards or rows than the panel will ever have; bigger saved data is cut.
_MAP_FILTER_MAX_ITEMS = 200


def map_filters_setting(cfg: dict) -> dict:
    """The saved Map view filters, with anything not of the right shape dropped."""
    saved = cfg.get(MAP_FILTERS_KEY)
    saved = saved if isinstance(saved, dict) else {}
    return {
        "choices": _filter_choices(saved.get("choices")),
        "collapsed": [card for card in _list(saved.get("collapsed")) if isinstance(card, str)][:_MAP_FILTER_MAX_ITEMS],
        "open": saved.get("open") is not False,
    }


def _filter_choices(value: object) -> dict[str, dict[str, bool]]:
    if not isinstance(value, dict):
        return {}
    cards = list(value.items())[:_MAP_FILTER_MAX_ITEMS]
    return {
        card: {row: on for row, on in list(rows.items())[:_MAP_FILTER_MAX_ITEMS] if isinstance(on, bool)}
        for card, rows in cards
        if isinstance(card, str) and isinstance(rows, dict)
    }


def _list(value: object) -> list:
    return value if isinstance(value, list) else []


def save_config(updates: dict) -> None:
    _update_config(lambda _cfg: updates)


def _update_config(change: Callable[[dict], dict | None]) -> None:
    """Save the keys `change` returns for the current settings; None saves nothing.

    Nothing is written when the settings can't be read: the other keys would be lost.
    """
    path = config_file()
    with _config_lock:
        try:
            cfg = _read_config(path)
        except OSError:
            logging.warning("Could not read the settings from %s, change not saved", path, exc_info=True)
            return
        updates = change(cfg)
        if updates is not None:
            # A config from a newer app keeps its own version and keys.
            _write_config(path, {VERSION_KEY: current_version(), **cfg, **updates})


def _write_config(path: Path, cfg: dict) -> None:
    """Write through a temporary file, so a crash mid-write can't leave half a config."""
    temp = path.with_name(f"{path.name}.tmp")
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        temp.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
        retry_while_in_use(lambda: os.replace(temp, path))
    except OSError:
        logging.warning("Could not save the settings to %s", path, exc_info=True)


def _back_up(path: Path) -> None:
    """Rename an unreadable config to `paz_config.backup.json`, replacing an older backup."""
    try:
        os.replace(path, path.with_name(BACKUP_NAME))
    except OSError:
        logging.warning("Could not rename %s to %s", path, BACKUP_NAME, exc_info=True)


# The preview tab last picked per file type: {".dbss": "parsed", ".xml": "hex"}.
# A file of that type opens on it when it has that tab (tree.js).
PREVIEW_TABS_KEY = "preview_tabs"
PREVIEW_TAB_NAMES = frozenset({"hex", "parsed", "text", "edit"})
# Extensions that share one remembered tab: .bss and .dbss are both tables,
# .dds1 and .dds11 are DDS images.
_PREVIEW_TAB_TYPES = {".bss": ".dbss", ".dds1": ".dds", ".dds11": ".dds"}
# More file types than the client has; a bigger saved table is cut.
_PREVIEW_TABS_MAX_ITEMS = 500


def preview_tab_type(internal_path: str) -> str:
    """The file type a remembered tab is kept under: the lowercased extension,
    with `_PREVIEW_TAB_TYPES` folding some together; "" without an extension."""
    stem, dot, ext = _file_name(internal_path).rpartition(".")
    ext = f".{ext}" if dot and stem else ""
    return _PREVIEW_TAB_TYPES.get(ext, ext)


def _saved_preview_tabs(cfg: dict) -> dict[str, str]:
    saved = cfg.get(PREVIEW_TABS_KEY)
    if not isinstance(saved, dict):
        return {}
    items = list(saved.items())[:_PREVIEW_TABS_MAX_ITEMS]
    return {kind: tab for kind, tab in items if isinstance(kind, str) and tab in PREVIEW_TAB_NAMES}


def preview_tab_setting(cfg: dict, internal_path: str) -> str | None:
    """The tab last picked for files of `internal_path`'s type, or None."""
    return _saved_preview_tabs(cfg).get(preview_tab_type(internal_path))


def save_preview_tab_setting(internal_path: str, tab: str) -> None:
    """Remember `tab` for files of `internal_path`'s type. Writes only when it changed."""
    if tab not in PREVIEW_TAB_NAMES:
        return
    kind = preview_tab_type(internal_path)

    def change(cfg: dict) -> dict | None:
        tabs = _saved_preview_tabs(cfg)
        return None if tabs.get(kind) == tab else {PREVIEW_TABS_KEY: {**tabs, kind: tab}}

    _update_config(change)


def table_sort_file_key(internal_path: str) -> str:
    """Config key for a file's sort: its lowercased file name.

    Handlers are chosen by file name, so every file sharing a name shares its
    columns and can share a sort.
    """
    return _file_name(internal_path)


def _file_name(internal_path: str) -> str:
    """The lowercased file name of a PAZ path."""
    return internal_path.replace("\\", "/").rsplit("/", 1)[-1].lower()


def _saved_table_sorts(cfg: dict) -> dict:
    sorts = cfg.get(_TABLE_SORT_KEY)
    return sorts if isinstance(sorts, dict) else {}


def saved_sort_field(file_key: str) -> str | None:
    """The record field of a file's saved sort, which may no longer be sortable."""
    saved = _saved_table_sorts(load_config()).get(file_key)
    name = saved.get("field") if isinstance(saved, dict) else None
    return name if isinstance(name, str) else None


def load_table_sort(file_key: str, sortable_fields: Collection[str]) -> TableSort | None:
    """The saved sort for a file, if its field is still sortable.

    A malformed entry, or one whose field the handler no longer declares, is
    dropped from the config so the file opens in its default sort from then on.
    """
    if file_key not in _saved_table_sorts(load_config()):
        return None

    sort = peek_table_sort(file_key, sortable_fields)
    if sort is None:
        forget_table_sort(file_key)
    return sort


def peek_table_sort(file_key: str, sortable_fields: Collection[str]) -> TableSort | None:
    """`load_table_sort()` without dropping a stale entry, so it never writes the config."""
    saved = _saved_table_sorts(load_config()).get(file_key)
    sort = TableSort.parse(saved.get("field"), saved.get("dir")) if isinstance(saved, dict) else None
    return sort if sort is not None and sort.field in sortable_fields else None


def save_table_sort(file_key: str, sort: TableSort) -> None:
    """Remember a file's sort. Writes only when it changed."""

    def change(cfg: dict) -> dict | None:
        sorts = _saved_table_sorts(cfg)
        return None if sorts.get(file_key) == sort.to_dict() else {_TABLE_SORT_KEY: {**sorts, file_key: sort.to_dict()}}

    _update_config(change)


# The Columns menu's picks per file, column key -> shown and -> pinned:
# {"buff.dbss": {"group": true, "duration_ms": false}, ...}
TABLE_COLUMNS_KEY = "table_columns"
TABLE_PINS_KEY = "table_pins"
# More columns than any table has; bigger saved data is cut.
_TABLE_COLUMNS_MAX_ITEMS = 1000


def _saved_column_picks(cfg: dict, setting: str) -> dict:
    saved = cfg.get(setting)
    return saved if isinstance(saved, dict) else {}


def column_picks(cfg: dict, setting: str, file_key: str) -> dict[str, bool]:
    """What was picked for a file's columns in `setting`, one of the two keys above; {} for the defaults."""
    saved = _saved_column_picks(cfg, setting).get(file_key)
    if not isinstance(saved, dict):
        return {}
    items = list(saved.items())[:_TABLE_COLUMNS_MAX_ITEMS]
    return {key: value for key, value in items if isinstance(key, str) and isinstance(value, bool)}


def save_column_pick(setting: str, file_key: str, column: str, value: bool) -> None:
    """Remember a pick for one column of a file. Writes only when it changed."""

    def change(cfg: dict) -> dict | None:
        picks = column_picks(cfg, setting, file_key)
        if picks.get(column) is value:
            return None
        return {setting: {**_saved_column_picks(cfg, setting), file_key: {**picks, column: value}}}

    _update_config(change)


def forget_column_picks(file_key: str) -> None:
    """Bring back a file's default columns and pins. Writes only when some were picked."""

    def change(cfg: dict) -> dict | None:
        saved = {setting: _saved_column_picks(cfg, setting) for setting in (TABLE_COLUMNS_KEY, TABLE_PINS_KEY)}
        updates = {
            setting: {key: value for key, value in files.items() if key != file_key}
            for setting, files in saved.items()
            if file_key in files
        }
        return updates or None

    _update_config(change)


def forget_table_sort(file_key: str) -> None:
    """Drop a file's saved sort. Writes only when there is one."""

    def change(cfg: dict) -> dict | None:
        sorts = _saved_table_sorts(cfg)
        if file_key not in sorts:
            return None
        return {_TABLE_SORT_KEY: {key: value for key, value in sorts.items() if key != file_key}}

    _update_config(change)
