from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from functools import cache
from pathlib import Path
from typing import TYPE_CHECKING

import pytest

from app_dirs import CONFIG_NAME, config_file

from .models import HandlerCase

if TYPE_CHECKING:
    from api.bdo_api import Api


PAZ_PARSER_DIR = Path(__file__).parents[1].resolve()
REPO_ROOT = PAZ_PARSER_DIR.parent
FIXTURES_DIR = Path(
    os.environ.get("PAZ_PARSER_FIXTURES_DIR", PAZ_PARSER_DIR / "tests" / "fixtures")
).resolve()


# Files client 3569 no longer ships, next to the offset companions.
_DROPPED_FILES = frozenset(("cashproductcachedata.bss", "cashproductcategorytagorder.dbss"))
_COMPANION_SUFFIX = "offset.dbss"


class FixtureFetchError(Exception):
    """A fixture could not be extracted from the client or copied from the game folder."""


class FixtureDroppedError(FixtureFetchError):
    """Client 3569 and later no longer ship the file."""


def ensure_fixtures(case: HandlerCase) -> dict[str, Path]:
    fixture_paths = resolve_fixture_paths(case)
    fetch_missing(list(fixture_paths))

    missing = [name for name, path in fixture_paths.items() if not path.exists()]
    if missing:
        pytest.fail(f"fixtures unavailable after fetch: {', '.join(missing)}")

    return fixture_paths


def load_binary_fixture(name: str) -> bytes:
    """A `gamecommondata/binary` fixture, for a parser test without a handler."""
    case = HandlerCase(
        handler_name=name,
        data_file=name,
        companion_files={},
        loc_file=None,
        uses_loc=False,
        loc_fields=[],
        internal_path=f"gamecommondata/binary/{name}",
        tests=[],
    )
    return ensure_fixtures(case)[name].read_bytes()


def resolve_fixture_paths(case: HandlerCase) -> dict[str, Path]:
    paths: dict[str, Path] = {str(case.data_file): FIXTURES_DIR / case.data_file}
    for relative_path in case.companion_files.values():
        paths[str(relative_path)] = FIXTURES_DIR / relative_path
    if case.loc_file is not None:
        paths[str(case.loc_file)] = FIXTURES_DIR / case.loc_file
    return paths


def fetch_missing(fixture_names: list[str]) -> None:
    """Fetch the fixtures that aren't cached yet.

    Skips the calling test when no client is installed, as in CI, and fails
    it when the installed client can't supply them.
    """
    missing = [name for name in fixture_names if not (FIXTURES_DIR / name).exists()]
    if not missing:
        return
    if installed_paz_folder() is None:
        pytest.skip(f"no client installed to fetch {', '.join(missing)}")
    try:
        fetch_fixtures(missing, keep_existing=True)
    except FixtureDroppedError as ex:
        pytest.skip(str(ex))
    except FixtureFetchError as ex:
        pytest.fail(str(ex))


def fetch_fixtures(fixture_names: list[str], *, keep_existing: bool = False) -> None:
    """Fetch into a staging folder, then replace, so a failed fetch keeps the old copy.

    `browser.py --file` never overwrites an existing file, so a refresh cannot
    extract straight into the fixtures folder. With `keep_existing` a fixture
    that another test process fetched in the meantime stays: that process may
    have it open, and Windows does not replace an open file.
    """
    FIXTURES_DIR.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=FIXTURES_DIR, prefix=".fetch-") as staging:
        staging_dir = Path(staging)
        for fixture_name in fixture_names:
            target = FIXTURES_DIR / fixture_name
            if keep_existing and target.exists():
                continue
            try:
                _fetch_fixture(fixture_name, staging_dir)
            except FixtureDroppedError:
                if keep_existing:
                    raise
                # A refresh: the copy of an older client would be tested against the new tables.
                target.unlink(missing_ok=True)
                continue
            _move_fixture(staging_dir / fixture_name, target, keep_existing)


def _move_fixture(source: Path, target: Path, keep_existing: bool) -> None:
    try:
        os.replace(source, target)
    except PermissionError:
        if not (keep_existing and target.exists()):
            raise


def _fetch_fixture(fixture_name: str, output_dir: Path) -> None:
    command = [
        sys.executable,
        str(REPO_ROOT / "browser.py"),
        "--file",
        fixture_name,
        "--output",
        str(output_dir),
    ]
    result = subprocess.run(
        command,
        cwd=REPO_ROOT,
        # The CLI writes UTF-8 whatever the console code page.
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        check=False,
    )
    if result.returncode == 0 and (output_dir / fixture_name).exists():
        return
    if copy_external_fixture(fixture_name, output_dir) or _write_renamed_table(fixture_name, output_dir):
        return

    if _is_dropped(fixture_name):
        raise FixtureDroppedError(f"the installed client no longer ships {fixture_name}")

    details = "\n".join(part for part in (result.stdout, result.stderr) if part)
    raise FixtureFetchError(
        f"could not fetch fixture {fixture_name!r} via browser.py --file. "
        f"Check PAZ folder config or pass --paz-folder manually once.\n{details}"
    )


def _write_renamed_table(fixture_name: str, output_dir: Path) -> bool:
    """Write `x.dbss` from the `x.bss` of client 3569 or later, and `xoffset.dbss` as built from it."""
    api = _installed_client()
    data = api.table_file(f"gamecommondata/binary/{fixture_name}") if api is not None else None
    if data is None:
        return False
    (output_dir / fixture_name).write_bytes(data)
    return True


def _is_dropped(fixture_name: str) -> bool:
    return _installed_client() is not None and (fixture_name in _DROPPED_FILES or fixture_name.endswith(_COMPANION_SUFFIX))


@cache
def _installed_client() -> Api | None:
    """The installed client, when it ships its tables under new names."""
    from cli.session import open_session
    from paz.table_rename import are_tables_renamed

    paz_folder = installed_paz_folder()
    if paz_folder is None:
        return None
    api = open_session(str(paz_folder), load_loc=False, load_indexes=False)
    return api if are_tables_renamed() else None


def copy_external_fixture(fixture_name: str, output_dir: Path) -> bool:
    source = find_external_fixture(fixture_name)
    if source is None:
        return False

    shutil.copy2(source, output_dir / fixture_name)
    return True


def configured_paz_folder() -> Path | None:
    """The PAZ folder last opened in the GUI, from `paz_config.json` in the Data Folder.

    Before the app first ran with the Data Folder, the config still sits in
    `PAZ-Parser/`; it is read there, not moved, since moving is the app's job.
    """
    config_path = config_file()
    if not config_path.is_file():
        config_path = PAZ_PARSER_DIR / CONFIG_NAME
    try:
        last_folder = json.loads(config_path.read_text()).get("last_folder", "")
    except (OSError, ValueError):
        return None

    return Path(last_folder) if last_folder else None


def installed_paz_folder() -> Path | None:
    """The configured PAZ folder while it exists; None without a client, as in CI."""
    paz_folder = configured_paz_folder()
    return paz_folder if paz_folder is not None and paz_folder.is_dir() else None


def find_external_fixture(fixture_name: str) -> Path | None:
    paz_folder = configured_paz_folder()
    if paz_folder is None:
        return None

    game_root = paz_folder.parent
    candidates = [
        game_root / fixture_name,
        game_root / "ads" / fixture_name,
        paz_folder / fixture_name,
    ]

    for candidate in candidates:
        if candidate.exists():
            return candidate

    return None
