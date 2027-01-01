from __future__ import annotations

import base64
import codecs
from array import array
import html as _html
import importlib.util
import logging
import io
import re as _re
from abc import ABC, abstractmethod
from collections.abc import Callable, Sequence
from pathlib import Path
import sys
from typing import Protocol

from bdo_models import PazEntry
from gc_pause import gc_paused
from par_mesh import parse_mesh
from paz.table_rename import known_name
from par_animation import parse_animation
from par_skeleton import parse_skeleton
from preview_model import RIG_CLIP, RIG_MESH, RIG_SKELETON, RigView, clip_meta, model_meta, model_view_html, skeleton_meta
# Handlers import the two image functions from this module (handler_api.py).
from preview_views import image_meta, image_view_html, text_view_html
from record_fields import is_display_field, record_text
from table_sort import SORT_DESC, TableSort, sort_order
from ui_text import set_ui_language, ui_text
from xml_highlight import highlight_xml_lines, is_xml_path

_TEXT_LIMIT = 512 * 1024   # bytes shown in text view
# Tried in order. Korean 3ds Max exports (.pa, .pc) are CP949, not UTF-8.
_TEXT_ENCODINGS: tuple[str, ...] = ("utf-8", "cp949")

HEX_ROWS_PER_PAGE    = 512   # 512 × 16 bytes = 8 KB per page
PARSED_RECORDS_PER_PAGE = 500


class PreviewHandler(ABC):
    lang: str = "en"
    # ui/lang key naming a non-table view's tab next to Hex; None for tables and hex.
    view_label_key: str | None = None

    def companions(self, entry: PazEntry) -> list[str]:
        """Return internal PAZ paths of files this handler needs alongside the main file."""
        return []

    def _data_cache(self, data: bytes, name: str, build_fn):
        """Return a named per-data cache value, rebuilding when data object identity changes.

        Handlers use this to build an index once per data payload and reuse it across
        get_record_count / render_data_page / search_records calls.

        The slot keeps the payload itself, not its id(). A freed payload's id can
        be handed to the next bytes object, and an id-only check would then
        return the old payload's value for different data.

        `build_fn` runs with the garbage collector paused (`gc_pause`): a
        cached value is a big structure that stays alive, and collections
        during its build only walk the loaded LOC and indexes.

        Usage:
            def _my_index(self, data):
                return self._data_cache(data, "index", lambda: build_index(data))
        """
        cache: dict | None = getattr(self, "_handler_caches", None)
        if cache is None:
            self._handler_caches: dict = {}
            cache = self._handler_caches
        slot = cache.get(name)
        if slot is None or slot[0] is not data:
            with gc_paused():
                value = build_fn()
            cache[name] = (data, value)
            return value
        return slot[1]

    def clear_data_cache(self) -> None:
        """Drop every `_data_cache` slot, with the payloads and values it kept."""
        self._handler_caches = {}

    def release_data(self, data: bytes) -> None:
        """Drop the `_data_cache` slots built from `data`, keeping the others.

        For a caller that parses a payload the user is not viewing, so the
        payload and its index do not stay alive in the slot.
        """
        cache: dict | None = getattr(self, "_handler_caches", None)
        if cache:
            self._handler_caches = {name: slot for name, slot in cache.items() if slot[0] is not data}

    def render_text(self, data: bytes, entry: PazEntry, companions: dict[str, bytes]) -> str | None:
        """HTML of a Text tab next to the parsed view, or None for no Text tab.

        For a parsed text format (`.ai` scripts), so the source stays one
        click away; such a handler returns `TextHandler().render(...)`.
        """
        return None

    def parsed_label(self) -> str | None:
        """Name of the Parsed tab in the handler's language, or None for "Parsed"."""
        return None

    def supports_lazy_records(self) -> bool:
        """Return True when the handler supports lazy paging (default: True for all handlers).

        The base implementation caches get_records() per data object so that paging,
        count, and search all reuse the same parse result without re-reading data.
        Override to return False only when the handler requires full eager materialisation
        before any paging, this should be rare and requires explicit justification.
        """
        return True

    def all_records(self, data: bytes, entry: PazEntry, companions: dict[str, bytes]) -> list[dict]:
        """Return get_records() for this data, parsed once and cached.

        Call this rather than get_records(): it shares the parse with paging,
        sorting and search, and builds it with the collector paused. With a
        records source installed (`set_records_source`), the parse may come
        from the disk cache instead.
        """
        return self._data_cache(
            data, "_records", lambda: self._load_records(data, entry, companions)
        )

    def _load_records(self, data: bytes, entry: PazEntry, companions: dict[str, bytes]) -> list[dict]:
        def build() -> list[dict]:
            return self.get_records(data, entry, companions)

        source = _records_source
        return build() if source is None else source.records(self, entry, build)

    def get_record_count(self, data: bytes, entry: PazEntry, companions: dict[str, bytes]) -> int:
        """Return record count. Uses _data_cache to avoid re-parsing on every call."""
        return len(self.all_records(data, entry, companions))

    def render_data_page(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
        page: int,
        page_size: int,
    ) -> str:
        """Render a parsed page from cached records. Override for true streaming/lazy parsing."""
        return self._render_page_of(self.all_records(data, entry, companions), page, page_size)

    def sortable_fields(self) -> tuple[str, ...]:
        """Record fields the parsed table can be sorted by, in column order.

        Empty by default, which renders non-sortable headers. Handlers opt in
        by giving their columns a ``sort_key`` (``_common.html.Column``) and
        returning ``sort_keys(columns)`` here.
        """
        return ()

    def can_sort_by(self, name: str, data: bytes, entry: PazEntry, companions: dict[str, bytes]) -> bool:
        """True when this file can be sorted by record field `name`.

        `sortable_fields()`, plus any field of the records, which the Columns
        menu can add. A handler that pages or sorts from its own index takes
        only the fields it declares, so this never parses its whole file.
        """
        if name in self.sortable_fields():
            return True
        if is_display_field(name) or not self.sorts_records_only():
            return False
        if type(self).get_record_count is not PreviewHandler.get_record_count:
            return False
        return any(name in record for record in self.all_records(data, entry, companions))

    def _render_page_of(self, records: list[dict], page: int, page_size: int) -> str:
        """`render_records_page()`, with the page's records offered as extra columns."""
        # Imported here: a handler reload replaces the `_common` modules.
        from _common.table_view import page_records  # noqa: PLC0415

        start = page * page_size
        with page_records(records[start : start + page_size]):
            return self.render_records_page(records, page, page_size)

    def default_sort(self) -> TableSort | None:
        """Sort a table opens with when the file has no saved sort.

        The first sortable column, descending. Override to pick another field
        from `sortable_fields()`, or return None to keep the `get_records()`
        order when no single field gives it.
        """
        fields = self.sortable_fields()
        return TableSort(fields[0], SORT_DESC) if fields else None

    def render_sorted_page(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
        page: int,
        page_size: int,
        sort: TableSort,
    ) -> str:
        """Render one page of the full record list sorted by `sort`.

        Handlers with their own page-at-a-time index override this together
        with `_build_sort_order`, so sorting never materialises every record.
        """
        views: dict[TableSort, list[dict]] = self._data_cache(data, "_sorted_records", dict)
        records = views.get(sort)
        if records is None:
            all_records = self.all_records(data, entry, companions)
            records = [all_records[index] for index in self.sorted_order(data, entry, companions, sort)]
            views[sort] = records
        return self._render_page_of(records, page, page_size)

    def sorted_order(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
        sort: TableSort,
    ) -> Sequence[int]:
        """File-order record indices in the order `sort` displays them, cached per sort."""
        orders: dict[TableSort, array] = self._data_cache(data, "_sort_orders", dict)
        order = orders.get(sort)
        if order is None:
            order = self._load_sort_order(data, entry, companions, sort)
            orders[sort] = order
        return order

    def _load_sort_order(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
        sort: TableSort,
    ) -> array:
        """Build the order of `sort`, or take it from the records source.

        Only an order computed from the records alone can be cached with
        them; a handler that sorts its own index always builds.
        """
        source = _records_source
        if source is None or not self.sorts_records_only():
            # array("I") holds 4 bytes per row instead of a list of int objects.
            return array("I", self._build_sort_order(data, entry, companions, sort))

        records = self.all_records(data, entry, companions)
        return source.sort_order(self, entry, sort, lambda: array("I", self.records_sort_order(records, sort)))

    def _build_sort_order(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
        sort: TableSort,
    ) -> list[int]:
        """Compute the sort order from get_records(). Override to sort an index instead."""
        return self.records_sort_order(self.all_records(data, entry, companions), sort)

    def records_sort_order(self, records: list[dict], sort: TableSort) -> list[int]:
        """The order `sort` gives `records`. Override for a field that is not a plain value."""
        return sort_order(records, sort.field, sort.descending)

    def sorts_records_only(self) -> bool:
        """True when the sort order comes from `records_sort_order()` alone.

        Then the disk cache can keep the order with the records. False for a
        handler that overrides `_build_sort_order()` to sort its own index.
        """
        return type(self)._build_sort_order is PreviewHandler._build_sort_order

    def search_records(
        self,
        data: bytes,
        entry: PazEntry,
        companions: dict[str, bytes],
        query: str,
    ) -> list[int]:
        """Return matching record indices.

        The first search of a table builds the text of every record, and the
        later ones only read it. Display-only fields (`_` keys, see
        record_fields.py) are skipped.
        """
        q = query.lower()
        texts: list[str] = self._data_cache(
            data, "_search_texts", lambda: list(map(record_text, self.all_records(data, entry, companions)))
        )
        return [i for i, text in enumerate(texts) if q in text]

    @abstractmethod
    def get_records(self, data: bytes, entry: PazEntry, companions: dict[str, bytes]) -> list[dict]:
        """Return all records as plain dicts (raw values, no HTML).

        Parsed-view handlers must implement this. Raise NotImplementedError for
        handlers that only produce hex/text/image output (HexHandler, TextHandler,
        DdsHandler), those are excluded from the parsed tab by `has_parsed` in
        bdo_api.py and this method is never called on them.
        """
        raise NotImplementedError

    @abstractmethod
    def render_records_page(self, records: list[dict], page: int, page_size: int) -> str:
        """Render HTML for one page of records.

        `records` is the full list returned by get_records(). Slice with
        ``records[page * page_size : (page + 1) * page_size]`` inside this method.
        """
        raise NotImplementedError


class RecordsSource(Protocol):
    """Where `all_records()` and `sorted_order()` get a parse: the disk cache, or `build()` itself."""

    def records(
        self,
        handler: PreviewHandler,
        entry: PazEntry,
        build: Callable[[], list[dict]],
    ) -> list[dict]: ...

    def sort_order(
        self,
        handler: PreviewHandler,
        entry: PazEntry,
        sort: TableSort,
        build: Callable[[], array],
    ) -> array:
        """The order `sort` gives the records `records()` last returned for `entry`."""
        ...


# None parses every time; the app installs its disk cache (api/bdo_records_store.py).
_records_source: RecordsSource | None = None


def set_records_source(source: RecordsSource | None) -> None:
    """Install where `all_records()` gets a parse from, or None to always parse."""
    global _records_source
    _records_source = source


# ── Text ──────────────────────────────────────────────────────────────────────

def decode_text(data: bytes, is_truncated: bool = False) -> str:
    """Decode with the first of `_TEXT_ENCODINGS` that reads the whole buffer.

    A truncated buffer may end inside a multibyte character; that tail is
    dropped instead of failing the encoding. When none fits, UTF-8 with
    replacement characters.
    """
    return decode_text_with_encoding(data, is_truncated)[0]


def decode_text_with_encoding(data: bytes, is_truncated: bool = False) -> tuple[str, str]:
    """`decode_text()` and the name of the encoding that read the buffer."""
    for encoding in _TEXT_ENCODINGS:
        decoder = codecs.getincrementaldecoder(encoding)()
        try:
            return decoder.decode(data, final=not is_truncated), encoding
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="replace"), "utf-8"


def render_text_view(data: bytes, entry: PazEntry) -> str:
    """The Text view of `data`: numbered lines, XML colours for XML files.

    Shows the first `_TEXT_LIMIT` bytes, with a note when the file is longer.
    """
    truncated = len(data) > _TEXT_LIMIT
    content, encoding = decode_text_with_encoding(data[:_TEXT_LIMIT], is_truncated=truncated)
    note = ""
    if truncated:
        text = ui_text("preview.truncated", shown=_TEXT_LIMIT // 1024, total=len(data) // 1024)
        note = f'<div class="hex-note">{_html.escape(text)}</div>'
    highlight = highlight_xml_lines if is_xml_path(entry.internal_path) else None
    return text_view_html(content, encoding, note, highlight)


class ViewHandler(PreviewHandler):
    """A view of the whole file (text, image, model, video, hex) with no records.

    has_parsed_view() is False for these, so the record methods are never called.
    """

    def get_records(self, data: bytes, entry: PazEntry, companions: dict[str, bytes]) -> list[dict]:
        raise NotImplementedError

    def render_records_page(self, records: list[dict], page: int, page_size: int) -> str:
        raise NotImplementedError


class TextHandler(ViewHandler):
    """Renders plain text files. Does not produce a parsed view."""

    # The tab the UI shows this view under, next to Hex.
    view_label_key = "preview.tabText"

    def render(self, data: bytes, entry: PazEntry, companions: dict[str, bytes]) -> str:
        return render_text_view(data, entry)


# ── DDS / Image ───────────────────────────────────────────────────────────────

class DdsHandler(ViewHandler):
    """Renders DDS / image files. Does not produce a parsed view."""

    view_label_key = "preview.tabImage"

    def render(self, data: bytes, entry: PazEntry, companions: dict[str, bytes]) -> str:
        name = Path(entry.internal_path).name
        ext  = Path(entry.internal_path).suffix.lower()

        if ext == ".gif":
            b64 = base64.b64encode(data).decode()
            return image_view_html(f"data:image/gif;base64,{b64}", name, image_meta(None, None, data, "GIF"))

        try:
            from PIL import Image
        except ImportError:
            return f'<div class="error">{_html.escape(ui_text("preview.pillowMissing"))}</div>'

        try:
            img = Image.open(io.BytesIO(data)).convert("RGBA")
        except Exception:
            return HexHandler().render(data, entry, companions)

        buf = io.BytesIO()
        img.save(buf, format="PNG")
        b64  = base64.b64encode(buf.getvalue()).decode()
        return image_view_html(f"data:image/png;base64,{b64}", name, image_meta(img.width, img.height, data))


# ── 3D model ──────────────────────────────────────────────────────────────────

class ModelHandler(ViewHandler):
    """Draws the PAR meshes (`.pam`, `.pcm`, `.pac`), skeletons (`.pab`) and clips (`.paa`)
    in a WebGL view (ui/js/features/model-view.js); a `.pac` can be posed and played on its skeleton."""

    view_label_key = "preview.tabModel"

    def render(self, data: bytes, entry: PazEntry, companions: dict[str, bytes]) -> str:
        extension = Path(entry.internal_path).suffix.lower()
        if extension == ".pab":
            skeleton = parse_skeleton(data)
            return model_view_html(b"", b"", b"", [], skeleton_meta(skeleton.bone_count), RigView(RIG_SKELETON))
        if extension == ".paa":
            animation = parse_animation(data)
            return model_view_html(b"", b"", b"", [], clip_meta(len(animation.nodes), animation.duration),
                                   RigView(RIG_CLIP))
        mesh = parse_mesh(data)
        submeshes = [(part.first_index, part.index_count, part.texture) for part in mesh.submeshes]
        skin = mesh.skin
        # A mesh with no triangles shows its note, posed or not.
        rig = None if skin is None or not skin.palette or not mesh.triangle_count else RigView(
            RIG_MESH, skin.palette, skin.bone_indices.tobytes(), skin.bone_weights.tobytes(),
        )
        return model_view_html(
            mesh.positions.tobytes(),
            b"" if mesh.uvs is None else mesh.uvs.tobytes(),
            mesh.indices.tobytes(),
            submeshes,
            model_meta(mesh.vertex_count, mesh.triangle_count, len(mesh.submeshes)),
            rig,
        )


# ── Streamed previews ────────────────────────────────────────────────────────

class StreamPreviewHandler(ViewHandler):
    """Renders a primary preview from a local stream URL instead of raw bytes."""

    mime_type = "application/octet-stream"

    def render_stream(self, stream_url: str, entry: PazEntry) -> str:
        raise NotImplementedError


class VideoHandler(StreamPreviewHandler):
    """Renders browser-native video formats through the local stream server."""

    def __init__(self, mime_type: str) -> None:
        self.mime_type = mime_type

    def render_stream(self, stream_url: str, entry: PazEntry) -> str:
        name = _html.escape(Path(entry.internal_path).name)
        url = _html.escape(stream_url, quote=True)
        return (
            f'<div class="video-view">'
            f'<video controls crossorigin="anonymous" data-stream-thumbnail="first-frame" '
            f'preload="metadata" src="{url}" title="{name}">'
            f'</video>'
            f'</div>'
        )


# ── Hex dump ──────────────────────────────────────────────────────────────────

class HexHandler(ViewHandler):
    """Renders raw hex dump. Does not produce a parsed view."""

    _ROW = 16

    def render(self, data: bytes, entry: PazEntry, companions: dict[str, bytes]) -> str:
        return self.render_page(data, 0)

    def render_page(self, data: bytes, page: int, rows_per_page: int = HEX_ROWS_PER_PAGE) -> str:
        byte_start = page * rows_per_page * self._ROW
        chunk      = data[byte_start : byte_start + rows_per_page * self._ROW]
        return self.render_bytes(chunk, byte_start)

    def render_bytes(self, chunk: bytes, base_offset: int) -> str:
        """Render an already-sliced byte range starting at `base_offset`."""
        rows = "".join(
            self._row_html(base_offset + i, chunk[i:i + self._ROW])
            for i in range(0, len(chunk), self._ROW)
        )
        return f'<div class="hex-view">{rows}</div>'

    @staticmethod
    def page_count(data: bytes, rows_per_page: int = HEX_ROWS_PER_PAGE) -> int:
        total_rows = (len(data) + HexHandler._ROW - 1) // HexHandler._ROW
        return max(1, (total_rows + rows_per_page - 1) // rows_per_page)

    @staticmethod
    def page_count_for_size(size: int, rows_per_page: int = HEX_ROWS_PER_PAGE) -> int:
        """Page count when only the byte length is known (no full payload needed)."""
        total_rows = (size + HexHandler._ROW - 1) // HexHandler._ROW
        return max(1, (total_rows + rows_per_page - 1) // rows_per_page)

    def _row_html(self, offset: int, chunk: bytes) -> str:
        hex_part   = " ".join(f"{b:02X}" for b in chunk)
        ascii_part = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)
        n          = self._ROW
        return (
            f'<div class="hex-row">'
            f'<span class="hex-offset">{offset:08X}</span>'
            f'<span class="hex-bytes">{_html.escape(f"{hex_part:<{n * 3}}")}</span>'
            f'<span class="hex-ascii">{_html.escape(ascii_part)}</span>'
            f'</div>'
        )


# ── Alt-view (two-tab: primary render + alternate render) ─────────────────────

class AltViewHandler(ViewHandler):
    """Two-tab handler with a primary view (e.g. text) and an alternate view (e.g. rendered).

    Override render() for the primary tab and render_alt() for the secondary tab.
    Set primary_label_key / alt_label_key to the `ui/lang` keys that name the tabs.
    """

    primary_label_key: str = "preview.tabText"
    alt_label_key: str = "preview.tabRendered"

    @abstractmethod
    def render(self, data: bytes, entry: PazEntry, companions: dict[str, bytes]) -> str: ...

    @abstractmethod
    def render_alt(self, data: bytes, entry: PazEntry, companions: dict[str, bytes]) -> str: ...


class SvgHandler(AltViewHandler):
    """SVG files: Text tab shows source, Rendered tab shows the image inline."""

    primary_label_key = "preview.tabText"
    alt_label_key = "preview.tabRendered"

    def render(self, data: bytes, entry: PazEntry, companions: dict[str, bytes]) -> str:
        return render_text_view(data, entry)

    def render_alt(self, data: bytes, entry: PazEntry, companions: dict[str, bytes]) -> str:
        text = data.decode("utf-8", errors="replace")
        # Strip XML declaration and DOCTYPE, external DTD references block Chromium data-URI rendering
        text = _re.sub(r"<\?xml[^?]*\?>", "", text)
        text = _re.sub(r"<!DOCTYPE[^>]*>", "", text)
        b64  = base64.b64encode(text.encode("utf-8")).decode()
        name = _html.escape(Path(entry.internal_path).name)
        return (
            f'<div class="img-view">'
            f'<div class="img-scroll">'
            f'<img src="data:image/svg+xml;base64,{b64}" alt="{name}">'
            f'</div></div>'
        )


# ── Registry ──────────────────────────────────────────────────────────────────

_image_handler = DdsHandler()
_model_handler = ModelHandler()
_webm_handler = VideoHandler("video/webm")

_REGISTRY: dict[str, PreviewHandler] = {
    **{ext: TextHandler() for ext in (
        ".xml", ".json", ".txt", ".csv", ".ini", ".cfg",
        ".log", ".htm", ".html", ".yaml", ".yml", ".lua",
        ".ai", ".css", ".js", ".h", ".srt",
        ".mxml", ".weathercolortablexml", ".xmp",
        ".cl", ".ifl",
        # 3ds Max text exports of meshes and animations
        ".pa", ".pc", ".ph", ".pm", ".pami",
    )},
    **{ext: _image_handler for ext in (
        ".dds", ".dds1", ".dds11",
        ".png", ".jpg", ".bmp", ".gif", ".tga", ".tif",
    )},
    # PAR meshes (static, collision, character), skeletons and animation clips
    **{ext: _model_handler for ext in (".pam", ".pcm", ".pac", ".pab", ".paa")},
    ".webm": _webm_handler,
    ".svg": SvgHandler(),
}

# The built-in views. A plugin may replace one (`.ai`); see is_plugin_key().
_BUILTIN_HANDLERS: dict[str, PreviewHandler] = dict(_REGISTRY)
_PLUGIN_MODULE_NAMES: list[str] = []
_PLUGIN_SYS_MODULES: set[str] = set()
# Resolved folders already loaded, so a second entry point call is a no-op.
_LOADED_PLUGIN_DIRS: set[str] = set()
# Plugin file name -> why it failed to import, for the loads so far.
_PLUGIN_FAILURES: dict[str, str] = {}

_hex_handler = HexHandler()
_handler_lang = PreviewHandler.lang
# The client version handlers read the loaded folder as; None before a folder
# loads. Handlers read it through `_common/effective_client.py`.
_handler_client: int | None = None

# Files named only by their grid cell (`553_364.bss`, the spawn grid cells in
# `mapdata_*/spawnplacementfieldgrid/`) share one format and one registry key.
GRID_CELL_KEY = "x_y.bss"
_GRID_CELL_NAME = _re.compile(r"^\d+_\d+\.bss$")


def _name_key(name: str) -> str:
    """The registry key of a lower-case file name: `x_y.bss` for a grid cell, else the name.

    A table's NA copy looks up its plain name (`#na#quest.bss` reads as
    `quest.bss`, `paz/na_copy.py`), and a table client 3569 renamed its old
    one (`title.bss` reads as `title.dbss`, `paz/table_rename.py`).
    """
    name = known_name(name, _REGISTRY.__contains__)
    return GRID_CELL_KEY if name[:1].isdigit() and _GRID_CELL_NAME.match(name) else name


def table_path(path: str) -> str:
    """The lower-case `path` under the file name its handler is registered by: a table's NA copy
    without its prefix, a renamed table as `x.dbss`. Any other path comes back as it is.
    """
    return known_name(path, lambda known: known.rpartition("/")[2] in _REGISTRY)


def get_handler(name: str, ext: str) -> PreviewHandler:
    """Return best handler for a file: filename match → extension → HexHandler."""
    return (
        _REGISTRY.get(_name_key(name.lower()))
        or _REGISTRY.get(ext.lower())
        or _hex_handler
    )


def has_parsed_view(handler: PreviewHandler) -> bool:
    """True when the handler builds records, so get_records() may be called."""
    return not isinstance(handler, ViewHandler)


def register_handler(key: str, handler: PreviewHandler) -> None:
    """Register by filename (e.g. 'titleoffset.dbss') or extension (e.g. '.dbss')."""
    _REGISTRY[key.lower()] = handler


def set_handler_lang(lang: str) -> None:
    """Propagate the active UI language to all registered handlers and `ui_text()`.

    Tables parsed in the old language hold its labels, so a change drops them.
    """
    global _handler_lang
    is_change = lang != _handler_lang
    _handler_lang = lang
    set_ui_language(lang)
    for handler in _REGISTRY.values():
        handler.lang = lang
    _hex_handler.lang = lang
    if is_change:
        clear_handler_caches()


def set_handler_client(client: int | None) -> None:
    """Set the client version handlers read the loaded folder as.

    Today the `.meta` version of the folder. Tables parsed for another client
    may hold another reading of the same bytes, so a change drops them.
    """
    global _handler_client
    is_change = client != _handler_client
    _handler_client = client
    if is_change:
        clear_handler_caches()


def handler_client() -> int | None:
    """The client version set by `set_handler_client()`, or None before a folder loads."""
    return _handler_client


def parsed_handlers() -> list[PreviewHandler]:
    """Every registered handler instance with a parsed view, once each."""
    unique = {id(handler): handler for handler in _REGISTRY.values()}
    return [handler for handler in unique.values() if has_parsed_view(handler)]


def clear_handler_caches() -> None:
    """Drop the `_data_cache` slots of every parsed handler, with their payloads."""
    for handler in parsed_handlers():
        handler.clear_data_cache()


def is_plugin_key(key: str) -> bool:
    """True when a handler from `handlers/`, not a built-in view, is registered under `key`.

    A plugin may take over a built-in key: the `.ai` handler replaces the
    text view of `.ai` files.
    """
    handler = _REGISTRY.get(key)
    return handler is not None and handler is not _BUILTIN_HANDLERS.get(key)


def get_binary_handlers() -> list[str]:
    """Return sorted list of registered binary (non-builtin) handler keys."""
    return sorted(k for k in _REGISTRY if is_plugin_key(k))


def _first_plugin_key(keys: Sequence[str]) -> str | None:
    """The first of `keys` that is registered, when a plugin reads it; else None."""
    for key in keys:
        if key in _REGISTRY:
            return key if is_plugin_key(key) else None
    return None


def handler_key(name: str, ext: str) -> str | None:
    """The registry key a binary handler reads file `name` under, as get_handler() looks it up.

    None when only a built-in view, or the hex view, reads it.
    """
    return _first_plugin_key((_name_key(name.lower()), ext.lower()))


def _registry_keys(name: str) -> tuple[str, ...]:
    """The registry keys get_handler() tries for `name`: full name, then extension.

    Skips `Path` for speed: is_handled_file() runs once per PAZ entry when the
    handled-only view is built.
    """
    name = name.lower()
    _, dot, ext = name.rpartition(".")
    key = _name_key(name)
    return (key, f".{ext}") if dot else (key,)


def is_handled_file(name: str) -> bool:
    """True when a registered binary handler, not a built-in view, reads `name`."""
    return _first_plugin_key(_registry_keys(name)) is not None


def has_preview(name: str) -> bool:
    """True when a handler or a built-in text, image or video view reads `name`,
    False when it opens in the hex view only."""
    return any(key in _REGISTRY for key in _registry_keys(name))


def get_builtin_formats() -> list[str]:
    """Return sorted list of built-in (text/image) format extensions a plugin has not taken over."""
    return sorted(k for k in _BUILTIN_HANDLERS if not is_plugin_key(k))


def unique_format_keys(entries: list[PazEntry]) -> list[str]:
    """Return sorted unique format keys derived from PAZ entries.

    Formats with a named registry entry (e.g. 'title.dbss') are keyed by
    full filename so each is counted separately. Everything else is keyed by
    extension (e.g. '.pac'), grouping unknown variants together.
    """
    keys: set[str] = set()
    for entry in entries:
        name = entry.internal_path.replace("\\", "/").rsplit("/", 1)[-1].lower()
        if "." not in name:
            continue
        ext  = "." + name.rsplit(".", 1)[-1]
        name = _name_key(name)
        if name in _REGISTRY:
            keys.add(name)
        elif ext in (".bss", ".dbss"):
            keys.add(name)
        else:
            keys.add(ext)
    return sorted(keys)


# ── Plugin auto-loader ────────────────────────────────────────────────────────

# The handlers that ship with the code. Importing this module loads none:
# each entry point names the folder, so the exe can pick an updated handler
# pack first.
BUNDLED_HANDLERS_DIR = Path(__file__).parent / "handlers"


def use_handlers_dir(handlers_dir: Path) -> None:
    """Put `handlers_dir` first on the import path.

    The core imports `_common` (`api/`, `cli/`, `bench/stages.py`), so an entry
    point calls this before importing them: `bdo_app.py`, `benchmark.py`, and
    `conftest.py` for the tests.
    """
    handlers_path = str(handlers_dir.resolve())
    if handlers_path not in sys.path:
        sys.path.insert(0, handlers_path)


def load_plugins(handlers_dir: Path) -> None:
    """Import every *.py file in handlers_dir that doesn't start with '_'.

    Nothing is registered until an entry point calls this: `bdo_app.main()`,
    `bench.cli.main()` and the test session in `conftest.py`. A second call
    for the same folder does nothing; `reload_plugins()` imports them again.
    """
    if not handlers_dir.is_dir():
        return

    handlers_path = str(handlers_dir.resolve())
    if handlers_path in _LOADED_PLUGIN_DIRS:
        return
    _LOADED_PLUGIN_DIRS.add(handlers_path)
    use_handlers_dir(handlers_dir)

    before = set(sys.modules)

    for py_file in sorted(handlers_dir.glob("*.py")):
        if py_file.name.startswith("_"):
            continue

        spec = importlib.util.spec_from_file_location(py_file.stem, py_file)

        if spec is None or spec.loader is None:
            continue

        module = importlib.util.module_from_spec(spec)

        try:
            sys.modules[py_file.stem] = module
            spec.loader.exec_module(module)
            _PLUGIN_MODULE_NAMES.append(py_file.stem)
        except Exception as ex:
            logging.warning("Failed to load handler %s", py_file.name, exc_info=True)
            _PLUGIN_FAILURES[py_file.name] = f"{type(ex).__name__}: {ex}"

    _PLUGIN_SYS_MODULES.update(set(sys.modules) - before)


def plugin_failures() -> dict[str, str]:
    """Plugin file name -> the error it failed to import with; empty when all loaded."""
    return dict(_PLUGIN_FAILURES)


def reload_plugins(handlers_dir: Path) -> None:
    """Clear plugin-registered handlers and re-import all plugins.

    A built-in key a plugin took over gets its built-in view back first.
    """
    _REGISTRY.clear()
    _REGISTRY.update(_BUILTIN_HANDLERS)
    for name in _PLUGIN_SYS_MODULES:
        sys.modules.pop(name, None)
    _PLUGIN_SYS_MODULES.clear()
    _PLUGIN_MODULE_NAMES.clear()
    _LOADED_PLUGIN_DIRS.clear()
    _PLUGIN_FAILURES.clear()
    load_plugins(handlers_dir)
