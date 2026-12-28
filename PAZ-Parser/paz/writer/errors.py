"""The error of the PAZ writer, with a text the app and the CLI can show."""

from __future__ import annotations

from ui_text import ui_text


class WriterError(Exception):
    """A write that was refused or undone; the client's files are as they were before it.

    `key` names the text in the `writer` section of `ui/lang/*.json`.
    """

    def __init__(self, key: str, **args: object) -> None:
        super().__init__(ui_text(f"writer.{key}", **args))
        self.key = key
