"""`ParsedFile`: a file its handler cannot read ends `--records` and `--render` with one line."""
from __future__ import annotations

import argparse

import pytest

import cli.records
import cli.render
from bdo_models import PazEntry
from bdo_preview import PreviewHandler
from cli.errors import ERROR_FIELD, CliError
from cli.parsed_file import ParsedFile

_PATH = "gamecommondata/binary/table.bss"


class _Handler(PreviewHandler):
    def __init__(self, result: list[dict] | Exception) -> None:
        self._result = result

    def get_records(self, data: bytes, entry: PazEntry, companions: dict[str, bytes]) -> list[dict]:
        if isinstance(self._result, Exception):
            raise self._result
        return self._result

    def render_records_page(self, records: list[dict], page: int, page_size: int) -> str:
        return f"{len(records)} rows"


def _parsed(result: list[dict] | Exception) -> ParsedFile:
    entry = PazEntry(
        archive_name="pad00001.paz", internal_path=_PATH, offset=0,
        compressed_size=1, uncompressed_size=1, compression_type=0, encryption_type=0,
    )
    return ParsedFile(entry, _Handler(result), b"payload", {})


_UNREADABLE = [
    pytest.param(ValueError("fits no known layout\n(Layout 1: cut)"), "ValueError: fits no known layout (Layout 1: cut)", id="raised"),
    pytest.param([{ERROR_FIELD: "table.bss could not be parsed: cut"}], "table.bss could not be parsed: cut", id="error record"),
]


@pytest.mark.parametrize(("result", "message"), _UNREADABLE)
def test_an_unreadable_file_is_a_cli_error_that_names_it(result: list[dict] | Exception, message: str) -> None:
    for read in (ParsedFile.records, ParsedFile.record_count):
        with pytest.raises(CliError) as caught:
            read(_parsed(result))
        assert _PATH in str(caught.value) and str(caught.value).endswith(message)


def test_a_file_that_parses_gives_its_records_count_and_page() -> None:
    parsed = _parsed([{"id": 1}])

    assert (parsed.records(), parsed.record_count(), parsed.page_html(0, 500)) == ([{"id": 1}], 1, "1 rows")


@pytest.mark.parametrize(("result", "message"), _UNREADABLE)
@pytest.mark.parametrize("command", ["records", "render"])
def test_the_commands_print_the_error_and_no_data(
    command: str,
    result: list[dict] | Exception,
    message: str,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    module = {"records": cli.records, "render": cli.render}[command]
    monkeypatch.setattr(cli.records, "resolve_paz_root", lambda folder: folder)
    monkeypatch.setattr(module, "open_session", lambda *args, **kwargs: None)
    monkeypatch.setattr(module, "load_parsed_file", lambda api, name: _parsed(result))
    args = argparse.Namespace(
        records="table.bss", render="table.bss", page=1, paz_folder="Paz", no_loc=True,
        where=[], fields=None, sort=None, limit=None, json=False, csv=False,
    )

    code = {"records": cli.records.run_records, "render": cli.render.run_render}[command](args)

    out, err = capsys.readouterr()
    assert code == 1
    assert out == ""
    assert message in err and "Traceback" not in err
