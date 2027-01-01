"""The region of a client: `[SERVICE] TYPE` of the `service.ini` next to the PAZ folder."""
from __future__ import annotations

from pathlib import Path

import pytest

from cli.client_region import client_region
from paz.service_ini import SERVICE_FILE, parse_service_ini, service_type


@pytest.mark.parametrize(
    ("text", "region"),
    [
        pytest.param("[SERVICE]\r\nTYPE=NA\r\nRES=_EN_\r\n\r\n[NA]\r\nTYPE=other\r\n", "NA", id="na"),
        pytest.param("[SERVICE]\nTYPE = RU\n[RU]\nisRussiaSelf=1\n", "RU", id="ru-with-spaces"),
        pytest.param("[NA]\nTYPE=NA\n", None, id="type-in-another-section"),
        pytest.param("[SERVICE]\nTYPE=\n", None, id="empty-type"),
        pytest.param("", None, id="empty-file"),
    ],
)
def test_the_region_is_the_type_of_the_service_section(text: str, region: str | None) -> None:
    assert service_type(parse_service_ini(text)) == region


def test_the_file_is_read_next_to_the_paz_folder(tmp_path: Path) -> None:
    (tmp_path / SERVICE_FILE).write_text("[SERVICE]\nTYPE=RU\n", encoding="utf-8-sig")

    assert client_region(tmp_path / "Paz") == "RU"


def test_a_client_without_the_file_has_no_region(tmp_path: Path) -> None:
    assert client_region(tmp_path / "Paz") is None
