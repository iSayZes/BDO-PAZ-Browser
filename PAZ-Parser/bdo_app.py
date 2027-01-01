from __future__ import annotations

import argparse
import logging
import subprocess
import sys
import threading
from collections.abc import Callable, Sequence
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from bdo_preview import load_plugins, plugin_failures, use_handlers_dir
from updates.handler_packs import active_pack, mark_running_pack_bad

# The core imports `_common` from the handlers folder, so the pack this run
# uses (updates/handler_packs.py) goes on the path before the imports below.
use_handlers_dir(active_pack().folder)

import webview

from api.bdo_api import Api
from api.bdo_config import LEGACY_CONFIG_FILE
from app_dirs import adopt_legacy_config, server_info_file
from app_log import start_file_log
from cli.coverage import run_coverage
from cli.files import run_extract, run_list
from cli.formats import run_formats, run_handler_version, run_handlers
from cli.index import run_index
from cli.mods import RESTORE_ALL, run_repack, run_restore, run_unpack
from cli.records import run_records
from cli.render import run_render
from cli.update import run_check_app_update, run_update_app, update_handlers
from single_instance import WINDOW_TITLE, claim_single_instance
from cli.world_map import DEFAULT_IMAGE_ZOOM, run_map_image, run_map_tiles
from world_map import MAX_ZOOM, MIN_ZOOM
from cli.stdio import close_stdout_quietly, configure_logging, is_closed_pipe, use_utf8_stdio

# Options that only mean something with one command, checked in _check_options.
_RECORDS_ONLY = ("where", "fields")
_FORMAT_OPTIONS = ("json", "csv")


def main() -> None:
    args = parse_args()
    command = _command(args)
    is_gui = command is None and not args.update_handlers
    if is_gui and not claim_single_instance(is_restart=args.after_update):
        print("The app is already open.")
        return
    if is_gui:
        start_file_log()
    else:
        use_utf8_stdio()
        configure_logging()
    adopt_legacy_config(LEGACY_CONFIG_FILE)
    _load_handlers()

    if is_gui:
        _launch_gui(profile=args.profile, after_update=args.after_update)
        return

    try:
        code = _run_command(command, args)
    except OSError as ex:
        if not is_closed_pipe(ex):
            raise
        code = 0
    close_stdout_quietly()
    sys.exit(code)


def parse_args(arguments: Sequence[str] | None = None) -> argparse.Namespace:
    """The options of `arguments`, or of the command line; exits when they don't go together."""
    parser = _build_parser()
    args = parser.parse_args(arguments)
    _check_options(parser, args)
    return args


def _load_handlers() -> None:
    """Register the pack's handlers; an installed pack that fails to load is never picked again."""
    pack = active_pack()
    load_plugins(pack.folder)
    failures = plugin_failures()
    if failures:
        mark_running_pack_bad(pack, "; ".join(f"{name}: {reason}" for name, reason in failures.items()))


def _run_command(command: Callable[[argparse.Namespace], int] | None, args: argparse.Namespace) -> int:
    """`--update-handlers` first, when given, then the command."""
    if not args.update_handlers:
        return command(args) if command is not None else 0
    code, is_installed = update_handlers()
    if code != 0 or command is None:
        return code
    if is_installed:
        # This process runs the old pack; the command runs again with the new one.
        rest = [arg for arg in sys.argv[1:] if arg != "--update-handlers"]
        sys.stdout.flush()
        return subprocess.call([sys.executable, *rest])
    return command(args)


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="browser",
        description="BDO PAZ Browser, omit a command to open the GUI.",
    )
    parser.add_argument("--paz-folder", metavar="DIR", help="Path to the PAZ folder (default: last used)")

    commands = parser.add_mutually_exclusive_group()
    commands.add_argument("--file", metavar="PATTERN", help="File name or glob pattern to extract, e.g. title.dbss or *title*.dbss")
    commands.add_argument("--list", metavar="PATTERN", help="List matching file paths without extracting, e.g. title*.dbss")
    commands.add_argument("--unpack", metavar="PATTERN", help="Unpack matching files to --dir, for editing and --repack")
    commands.add_argument("--repack", metavar="FOLDER", help="Write what changed in an unpacked folder into the PAZ archives")
    commands.add_argument(
        "--restore", metavar="PATTERN",
        help="Put the original of matching edited files back; 'all' restores the whole PAZ folder",
    )
    commands.add_argument("--formats", action="store_true", help="Show supported file formats and exit")
    commands.add_argument("--handlers", action="store_true", help="List every registered handler key; needs no PAZ folder")
    commands.add_argument(
        "--handler-version", metavar="NAME", nargs="?", const="",
        help="Print the version of the handler that reads NAME (file name or handler key); "
        "without NAME, every handler's; needs no PAZ folder",
    )
    commands.add_argument("--records", metavar="FILE", help="Print the parsed records of one file, e.g. buffsimply.bss")
    commands.add_argument("--render", metavar="FILE", help="Write one parsed page of FILE as standalone HTML to stdout")
    commands.add_argument(
        "--index", metavar="KIND", nargs="?", const="",
        help="Print a lookup index, e.g. character_item; without KIND, list every kind",
    )
    commands.add_argument(
        "--coverage", metavar="PATTERN", nargs="?", const="",
        help="Parse every file that has a parsed view (or those matching PATTERN), then list the ones that fail, "
        "the .bss / .dbss tables without a handler and the empty lookup indexes",
    )
    commands.add_argument(
        "--map-tiles", action="store_true",
        help="Write the Map view's tiles to --dir, every zoom or only --zoom",
    )
    commands.add_argument(
        "--map-image", action="store_true",
        help=f"Write the whole world map as one image to --dir, at --zoom (default {DEFAULT_IMAGE_ZOOM})",
    )
    commands.add_argument("--check-app-update", action="store_true", help="Print this version and the newest release")
    commands.add_argument(
        "--update-app", metavar="ZIP", nargs="?", const="",
        help="Windows exe: install the newest release, or a downloaded release zip, after this command exits",
    )
    parser.add_argument(
        "--update-handlers", action="store_true",
        help="Windows exe: install a newer handler pack first, then run the command; alone, only update",
    )

    parser.add_argument("--output", metavar="DIR", help="Output directory for --file (default: current working directory)")
    parser.add_argument("--dir", metavar="DIR", help="--map-tiles / --map-image / --unpack: output directory (required)")
    parser.add_argument("--dry-run", action="store_true", help="--repack / --restore: build and check the archives, write nothing")
    parser.add_argument("--delete-missing", action="store_true", help="--repack: delete files that are gone from the folder")
    parser.add_argument(
        "--allow-live", action="store_true",
        help="--repack / --restore: write to a live client too; playing on the live servers with edited files can get the account banned",
    )
    parser.add_argument(
        "--zoom", metavar="N", type=_map_zoom,
        help=f"--map-tiles / --map-image: zoom level {MIN_ZOOM} to {MAX_ZOOM}, {MAX_ZOOM} is the radar images' full size",
    )
    parser.add_argument(
        "--where", metavar="EXPR", action="append", default=[],
        help="--records filter: field=value, field=a..b or field*=text; repeat to combine",
    )
    parser.add_argument("--fields", metavar="A,B,C", help="--records: only these fields, in this order")
    parser.add_argument(
        "--sort",
        metavar="FIELD[:desc]",
        help="--records: sort by FIELD as the GUI table does, ascending or with :desc",
    )
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--json", action="store_true", help="--records / --index / --handler-version / --coverage: JSON with full values")
    output.add_argument("--csv", action="store_true", help="--records / --index / --handler-version / --coverage: CSV like the app's export")
    parser.add_argument("--limit", metavar="N", type=_positive_int, help="--records / --index: print at most N rows")
    parser.add_argument("--no-loc", action="store_true", help="--records / --render: do not load LOC text")
    parser.add_argument("--page", metavar="N", type=int, default=1, help="--render: page number, from 1 (default: 1)")
    parser.add_argument("--id", metavar="N", help="--index: one ID, decimal or 0x hex")
    parser.add_argument("--profile", action="store_true", help="Enable backend timing and browser-side JS profiling for the GUI")
    # Passed by the update helper (updates/install.py) when it restarts the GUI.
    parser.add_argument("--after-update", action="store_true", help=argparse.SUPPRESS)
    return parser


def _map_zoom(text: str) -> int:
    value = int(text)
    if not MIN_ZOOM <= value <= MAX_ZOOM:
        raise argparse.ArgumentTypeError(f"must be {MIN_ZOOM} to {MAX_ZOOM}")
    return value


def _positive_int(text: str) -> int:
    value = int(text)
    if value < 1:
        raise argparse.ArgumentTypeError("must be at least 1")
    return value


def _command(args: argparse.Namespace) -> Callable[[argparse.Namespace], int] | None:
    if args.file:
        return run_extract
    if args.list:
        return run_list
    if args.unpack:
        return run_unpack
    if args.repack:
        return run_repack
    if args.restore:
        return run_restore
    if args.formats:
        return run_formats
    if args.handlers:
        return run_handlers
    if args.handler_version is not None:
        return run_handler_version
    if args.records:
        return run_records
    if args.render:
        return run_render
    if args.index is not None:
        return run_index
    if args.coverage is not None:
        return run_coverage
    if args.map_tiles:
        return run_map_tiles
    if args.map_image:
        return run_map_image
    if args.check_app_update:
        return run_check_app_update
    if args.update_app is not None:
        return run_update_app
    return None


def _check_options(parser: argparse.ArgumentParser, args: argparse.Namespace) -> None:
    """Reject options given without the command they belong to."""
    is_records = bool(args.records)
    is_index = args.index is not None
    if not is_records:
        for name in _RECORDS_ONLY:
            if getattr(args, name):
                parser.error(f"--{name} needs --records")
    if not (is_records or is_index or args.handler_version is not None or args.coverage is not None):
        for name in _FORMAT_OPTIONS:
            if getattr(args, name):
                parser.error(f"--{name} needs --records, --index, --handler-version or --coverage")
    if args.limit is not None and not (is_records or is_index):
        parser.error("--limit needs --records or --index")
    if args.no_loc and not (is_records or args.render):
        parser.error("--no-loc needs --records or --render")
    if args.page != 1 and not args.render:
        parser.error("--page needs --render")
    if args.id is not None and not is_index:
        parser.error("--id needs --index")
    if args.id is not None and not args.index:
        parser.error("--id needs an index kind, e.g. --index character_item --id 40024")
    if args.output and not args.file:
        parser.error("--output needs --file")
    is_map = args.map_tiles or args.map_image
    if (is_map or args.unpack) and not args.dir:
        parser.error("--map-tiles, --map-image and --unpack need --dir")
    if args.dir is not None and not (is_map or args.unpack):
        parser.error("--dir needs --map-tiles, --map-image or --unpack")
    if args.zoom is not None and not is_map:
        parser.error("--zoom needs --map-tiles or --map-image")
    if args.delete_missing and not args.repack:
        parser.error("--delete-missing needs --repack")
    if args.allow_live and not (args.repack or args.restore):
        parser.error("--allow-live needs --repack or --restore")
    if args.dry_run and not (args.repack or (args.restore and args.restore != RESTORE_ALL)):
        parser.error("--dry-run needs --repack, or --restore with a pattern other than 'all'")


def _set_app_user_model_id() -> None:
    import ctypes
    app_id = "bdo.paz.browser"
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(app_id)

# The window and taskbar icon; from source the process is python.exe, whose
# icon pywebview would use otherwise.
_WINDOW_ICON = Path(__file__).parent / "ui" / "favicon.ico"


# How long the window stays on top after an update restart.
_AFTER_UPDATE_ON_TOP_SECONDS = 1.5


def _bring_to_front(window: webview.Window) -> None:
    """Raise the window above the others for a moment.

    The update helper starts the new version from a hidden console, and
    Windows keeps a window started that way behind the one in front.
    """
    window.on_top = True
    threading.Timer(_AFTER_UPDATE_ON_TOP_SECONDS, setattr, (window, "on_top", False)).start()


def _launch_gui(profile: bool = False, after_update: bool = False) -> None:
    from bdo_server import LocalServer

    _set_app_user_model_id()
    url = str(Path(__file__).parent / "ui" / "index.html")
    if profile:
        url += "?profile=1"

    server = LocalServer()
    server.start()
    api = Api(profile=profile, server=server)
    server.set_reader(api)
    server.set_pin_store(api.map_pins)
    info_file = server_info_file()
    try:
        server.write_info(info_file)
    except OSError:
        # Not fatal: only programs that call the map API need it.
        logging.warning("Could not write %s", info_file, exc_info=True)
    window = webview.create_window(
        title=WINDOW_TITLE,
        url=url,
        js_api=api,
        # Opens maximized; width and height are the size it restores down to.
        width=1280,
        height=800,
        maximized=True,
        min_size=(900, 560),
        background_color="#121316",  # --color-bg in ui/css/00-reset-root.css
    )
    if window is not None:
        api.set_window(window)
        if after_update:
            window.events.shown += lambda: _bring_to_front(window)
    try:
        webview.start(debug=profile, icon=str(_WINDOW_ICON))
    finally:
        server.remove_info(info_file)
        server.stop()


if __name__ == "__main__":
    main()
