from __future__ import annotations

from bdo_models import PazEntry
from bdo_preview import has_preview, is_handled_file

_DISK_VIRTUAL_PREFIX = "__disk__"

# Icon names of the UI sprite (ui/js/core/icons.js) by file extension, for
# files no handler reads (_file_icon()). Covers every built-in view's extension
# (bdo_preview._REGISTRY), so a file with a preview never gets the plain icon.
_ICON_MAP: dict[str, str] = {
    ".dds": "image", ".dds1": "image", ".dds11": "image", ".png": "image", ".jpg": "image",
    ".bmp": "image", ".gif": "image", ".tga": "image", ".tif": "image", ".svg": "image",
    ".xml": "code", ".json": "code", ".yaml": "code", ".yml": "code",
    ".htm": "code", ".html": "code", ".lua": "code", ".css": "code", ".js": "code", ".h": "code",
    # XML: NPC AI state machines (.ai), class combo lists (.cl, character/pcaiscript/)
    ".ai": "code", ".cl": "code", ".mxml": "code", ".xmp": "code", ".weathercolortablexml": "code",
    ".txt": "text", ".log": "text", ".csv": "text", ".ini": "text", ".cfg": "text",
    ".srt": "text", ".ifl": "text",
    ".pa": "text", ".pc": "text", ".ph": "text", ".pm": "text", ".pami": "text",
    ".webm": "video",
    # PAR meshes, skeletons and animation clips (Model view)
    ".pam": "archive", ".pcm": "archive", ".pac": "archive", ".pab": "archive", ".paa": "archive",
}
FOLDER_ICON = "folder"
# Icons of handled files by extension, in place of the table icon `parsed`.
_HANDLED_ICON_MAP: dict[str, str] = {
    ".ai": "ai",
    ".cl": "combo",
}


def _norm(path: str) -> str:
    return path.replace("\\", "/")


def fold_entry_map(entry_map: dict[str, PazEntry]) -> dict[str, PazEntry]:
    """Lowercased path -> entry, for the paths of `entry_map` not lowercase already.

    Nearly every client path is lowercase (all but 14 of 872,774 on client
    3458), so a full lowercase copy of the map would hold about 116 MB to
    find the few others.
    """
    return {path.lower(): entry for path, entry in entry_map.items() if not path.islower()}


def _file_icon(name: str) -> str:
    """The tree icon for file `name`: when a handler reads it `loc`, the
    extension's handled icon (`ai`, `combo`) or `parsed`; else by extension, `file` for
    a `.bss`/`.dbss` without a handler or an unknown kind."""
    ext = name[name.rfind("."):].lower() if "." in name else ""
    if ext == ".loc":
        return "loc"
    if is_handled_file(name):
        return _HANDLED_ICON_MAP.get(ext, "parsed")
    return _ICON_MAP.get(ext, "file")


def file_row_fields(name: str) -> dict[str, str | bool]:
    """The icon fields of a file row in the tree or a search: its `icon` name,
    and `supported`, True when the file has a preview other than the hex view."""
    return {"icon": _file_icon(name), "supported": has_preview(name)}


def search_result(path: str, shown_path: str) -> dict:
    """The file-search row for normalised PAZ path `path`, shown as `shown_path` (`ApiState._shown_path`)."""
    name = shown_path.rsplit("/", 1)[-1]
    return {"id": path, "name": name, "path": shown_path, **file_row_fields(name)}
