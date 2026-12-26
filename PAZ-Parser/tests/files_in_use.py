"""File reads that fail as they do while another program holds the file."""
from __future__ import annotations

from pathlib import Path

import pytest

import file_retry


def refuse_reads(monkeypatch: pytest.MonkeyPatch, times: int) -> None:
    """The next `times` `Path.read_text()` calls raise PermissionError, and retries don't wait."""
    read_text = Path.read_text
    left = times

    def refused(self: Path, *args, **kwargs) -> str:
        nonlocal left
        if left > 0:
            left -= 1
            raise PermissionError(13, "Permission denied")
        return read_text(self, *args, **kwargs)

    monkeypatch.setattr(file_retry, "FILE_RETRY_DELAY_S", 0)
    monkeypatch.setattr(Path, "read_text", refused)
