"""`browser.py --unpack`, `--repack` and `--restore`: change files in the PAZ archives of a client."""
from __future__ import annotations

import argparse
import sys
from collections.abc import Iterable
from pathlib import Path

from api.bdo_api import Api
from api.bdo_api_helpers import path_matcher
from paz.writer import ApplyReport, Changes, WriterError, apply_changes, edited_files, restore_all
from paz.writer.live_guard import newest_client
from paz.writer.unpack import note_repacked, plan_repack, unpack_files
from updates.handler_packs import active_pack

from .errors import CliError
from .files import match_entries
from .session import open_session, resolve_paz_root
from .stdio import error, progress

# The pattern of `--restore` that puts the whole client back.
RESTORE_ALL = "all"
_PROGRESS_EVERY = 500


def run_unpack(args: argparse.Namespace) -> int:
    try:
        api = _open(args)
        matches = match_entries(api.entries, args.unpack)
        if not matches:
            raise CliError(f"no files found matching '{args.unpack}'.")
        paz, client = _loaded(api)
        counts = unpack_files(paz, client, matches, Path(args.dir), _report_progress)
    except (CliError, WriterError) as ex:
        error(str(ex))
        return 1
    print(f"{counts.unpacked:,} unpacked, {counts.skipped:,} already there, {counts.failed:,} failed.")
    return 1 if counts.failed else 0


def run_repack(args: argparse.Namespace) -> int:
    folder = Path(args.repack)
    try:
        api = _open(args)
        paz, client = _loaded(api)
        plan = plan_repack(folder, client, api.client_file)
        for path in plan.ignored:
            print(f"  ignored  {path} (not in a folder)", file=sys.stderr)
        for path in plan.conflicts:
            print(f"  warning  {path} changed in the client since it was unpacked", file=sys.stderr)
        if plan.missing and not args.delete_missing:
            print(f"  {len(plan.missing):,} unpacked files are gone from the folder; --delete-missing deletes them", file=sys.stderr)
        report = apply_changes(
            paz, plan.changes(args.delete_missing),
            newest_client=newest_client(active_pack().folder), allow_live=args.allow_live, dry_run=args.dry_run,
        )
        if not args.dry_run:
            note_repacked(folder, plan, args.delete_missing)
    except (CliError, WriterError) as ex:
        error(str(ex))
        return 1
    _print_report(report)
    return 0


def run_restore(args: argparse.Namespace) -> int:
    """`--restore all` puts every original back; any other pattern the edited files it matches."""
    try:
        paz = resolve_paz_root(args.paz_folder)
        newest = newest_client(active_pack().folder)
        if args.restore == RESTORE_ALL:
            report = restore_all(paz, newest_client=newest, allow_live=args.allow_live)
        else:
            report = apply_changes(
                paz, Changes(restore=frozenset(_matching(edited_files(paz), args.restore))),
                newest_client=newest, allow_live=args.allow_live, dry_run=args.dry_run,
            )
    except (CliError, WriterError) as ex:
        error(str(ex))
        return 1
    _print_report(report)
    return 0


def _matching(paths: Iterable[str], pattern: str) -> list[str]:
    is_hit = path_matcher(pattern)
    matches = [path for path in paths if is_hit(path)]
    if not matches:
        raise CliError(f"no edited files match '{pattern}'.")
    return matches


def _open(args: argparse.Namespace) -> Api:
    return open_session(args.paz_folder, load_loc=False, load_indexes=False)


def _loaded(api: Api) -> tuple[Path, int]:
    assert api.paz_root is not None and api.meta_version is not None  # set by open_session
    return api.paz_root, api.meta_version


def _report_progress(done: int, total: int) -> bool:
    if done % _PROGRESS_EVERY == 0:
        progress(f"{done:,} of {total:,} files")
    return True


def _print_report(report: ApplyReport) -> None:
    if report.is_empty:
        print("Nothing to change.")
        return
    for verb, paths in (
        ("changed", report.written), ("added", report.added), ("deleted", report.deleted), ("restored", report.restored),
    ):
        for path in paths:
            print(f"  {verb:<8} {path}")
    outcome = "would be written (dry run)" if report.is_dry_run else "written"
    print(f"{len(report.archives):,} archives {outcome}: {', '.join(report.archives)}")
