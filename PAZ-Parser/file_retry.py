"""Another try at a file that is in use, for the small files the app reads and replaces while it runs."""

from __future__ import annotations

import time
from collections.abc import Callable

# Another program (a virus scanner, a sync tool) can hold a file for a moment.
FILE_TRIES = 5
FILE_RETRY_DELAY_S = 0.05


def retry_while_in_use[T](action: Callable[[], T]) -> T:
    """`action()`, tried again while another program holds the file; raises the last PermissionError."""
    for _ in range(FILE_TRIES - 1):
        try:
            return action()
        except PermissionError:
            time.sleep(FILE_RETRY_DELAY_S)
    return action()
