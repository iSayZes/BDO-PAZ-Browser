"""The process-wide settings that opening a client or saving the app settings changes."""
from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager

import _common.pa_text as pa_text
import bdo_preview
from paz.table_rename import are_tables_renamed, set_tables_renamed


def reset_process_state() -> None:
    """What tests expect: English, no client (the live reading), old table names and no game text tags."""
    bdo_preview.set_handler_lang("en")
    bdo_preview.set_handler_client(None)
    set_tables_renamed(False)
    pa_text.set_show_pa_tags(False)


@contextmanager
def kept_process_state() -> Iterator[None]:
    """Put the settings back as they were, so a client opened inside leaves no trace in the running test."""
    lang = bdo_preview._handler_lang
    client = bdo_preview.handler_client()
    is_renamed = are_tables_renamed()
    shows_tags = pa_text._show_pa_tags
    try:
        yield
    finally:
        bdo_preview.set_handler_lang(lang)
        bdo_preview.set_handler_client(client)
        set_tables_renamed(is_renamed)
        pa_text.set_show_pa_tags(shows_tags)
