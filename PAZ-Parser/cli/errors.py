"""Failures a command prints in one line."""
from __future__ import annotations

from collections.abc import Sequence

# Error texts are cut to this many characters.
_MAX_ERROR_LENGTH = 300
# A handler that catches its own parse error returns one record with this
# field, the text of its error page (`ERROR_FIELD` in `_common/row_table.py`;
# the core may not import that module, see `handler_api.py`).
ERROR_FIELD = "_error"


class CliError(Exception):
    """A user-facing command failure; the message is printed without a traceback."""


def caught_parse_error(records: Sequence[dict]) -> str | None:
    """The error a handler returned in place of its records, on one line; None for a parsed file."""
    if records and ERROR_FIELD in records[0]:
        return _one_line(str(records[0][ERROR_FIELD]))
    return None


def describe_error(ex: BaseException) -> str:
    """`Type: message` on one line, cut to `_MAX_ERROR_LENGTH`."""
    return _one_line(f"{type(ex).__name__}: {ex}")


def _one_line(text: str) -> str:
    """`text` on one line, cut to `_MAX_ERROR_LENGTH`."""
    text = " ".join(text.split())
    return text if len(text) <= _MAX_ERROR_LENGTH else text[: _MAX_ERROR_LENGTH - 1] + "…"
