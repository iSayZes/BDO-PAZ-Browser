from __future__ import annotations

import argparse
import logging
import struct
import sys
import threading
from collections.abc import Collection, Iterable, Iterator, Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import BinaryIO

from .bdo_meta_reader import read_bdo_meta
from bdo_models import MetaFile, PazEntry
from .bdo_paz_reader import parse_paz_files
from .bdo_payload_reader import read_entry_payload


# The decoders in `_bdo_native` and the disk calls run without the GIL. On client
# 3561, 4,000 textures (1.5 GB) take 7.4 s on one thread and 1.5 s on eight.
EXTRACT_WORKERS = 8
# Jobs handed to the workers ahead of the caller, so a whole client (881,438
# files) never sits in the queue at once.
_QUEUED_JOBS = EXTRACT_WORKERS * 8
# Files above this size are read one at a time: eight of the largest (751 MB on
# client 3561) would need several GB of memory together.
_LARGE_FILE_BYTES = 64 * 1024 * 1024
_LARGE_FILE_LOCK = threading.Lock()


class PazFormatError(Exception):
    pass


def configure_logging(verbose: bool) -> None:
    logging.basicConfig(
        level=logging.DEBUG if verbose else logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )


def read_exact(stream: BinaryIO, size: int) -> bytes:
    data: bytes = stream.read(size)
    if len(data) != size:
        raise EOFError(f"Expected {size} bytes but got {len(data)}")
    return data


def read_u32(stream: BinaryIO) -> int:
    return struct.unpack("<I", read_exact(stream, 4))[0]


def read_u64(stream: BinaryIO) -> int:
    return struct.unpack("<Q", read_exact(stream, 8))[0]


def ensure_directory(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def sanitize_relative_path(path_value: str) -> Path:
    candidate: Path = Path(path_value.replace("\\", "/"))
    if candidate.is_absolute():
        raise ValueError(f"Absolute internal path is not allowed: {path_value}")

    normalized_parts: list[str] = []
    for part in candidate.parts:
        if part in ("", "."):
            continue
        if part == "..":
            raise ValueError(f"Parent traversal is not allowed: {path_value}")
        normalized_parts.append(part)

    if not normalized_parts:
        raise ValueError(f"Empty internal path is not allowed: {path_value}")

    return Path(*normalized_parts)


def find_single_meta_file(paz_root: Path) -> Path:
    meta_files: list[Path] = sorted(paz_root.glob("*.meta"))

    if len(meta_files) == 0:
        raise FileNotFoundError(f"No .meta file found in folder: {paz_root}")

    if len(meta_files) > 1:
        file_list: str = "\n".join(str(path) for path in meta_files[:20])
        raise ValueError(
            "Expected exactly one .meta file in the target folder, "
            f"but found {len(meta_files)}.\n"
            f"Folder: {paz_root}\n"
            f"Matches:\n{file_list}"
        )

    return meta_files[0]



def parse_meta_file(meta_path: Path) -> list[PazEntry]:
    """Every entry of the archives the meta file lists, next to it."""
    paz_root: Path = meta_path.parent
    meta: MetaFile = read_bdo_meta(meta_path)
    return parse_paz_files([paz_root / f"pad{table.paz_file_id:05d}.paz" for table in meta.paz_files])


def reparse_archives(meta_path: Path, entries: Sequence[PazEntry], changed: Collection[str]) -> list[PazEntry]:
    """`parse_meta_file()` after a write: only the archives in `changed` are read, `entries` has the rest.

    `changed` holds archive file names in lower case.
    """
    known: dict[str, list[PazEntry]] = {}
    for entry in entries:
        known.setdefault(entry.archive_name.lower(), []).append(entry)
    result: list[PazEntry] = []
    for table in read_bdo_meta(meta_path).paz_files:
        name = f"pad{table.paz_file_id:05d}.paz"
        if name in changed or name not in known:
            result.extend(parse_paz_files([meta_path.parent / name]))
        else:
            result.extend(known[name])
    return result


def trim_payload_padding(payload: bytes, entry: PazEntry) -> bytes:
    """Return exactly `entry.uncompressed_size` bytes of payload.

    Some small entries decompress to slightly more than the recorded size, with
    the surplus being zero padding from the compressed block. That padding is
    not part of the file, so it is trimmed. A short payload, or surplus holding
    non-zero data, still means the entry did not decode correctly.
    """
    expected: int = entry.uncompressed_size
    actual: int = len(payload)

    if actual == expected:
        return payload

    if actual < expected:
        raise PazFormatError(
            f"Size mismatch for {entry.internal_path}: "
            f"expected {expected}, got {actual}"
        )

    surplus: bytes = payload[expected:]
    if any(surplus):
        raise PazFormatError(
            f"Size mismatch for {entry.internal_path}: "
            f"expected {expected}, got {actual} with non-zero trailing data"
        )

    return payload[:expected]


def extract_entry(
    paz_root: Path,
    output_root: Path,
    entry: PazEntry,
    overwrite: bool,
    flat: bool = False,
) -> str:
    """Return 'extracted' or 'skipped'."""
    archive_path: Path = paz_root / entry.archive_name
    if not archive_path.exists():
        raise FileNotFoundError(f"Archive not found: {archive_path}")

    if flat:
        filename = Path(entry.internal_path.replace("\\", "/")).name
        output_path = output_root / filename
    else:
        relative_output_path: Path = sanitize_relative_path(entry.internal_path)
        output_path = output_root / relative_output_path

    if output_path.exists() and not overwrite:
        return "skipped"

    ensure_directory(output_path.parent)

    if entry.uncompressed_size > _LARGE_FILE_BYTES:
        with _LARGE_FILE_LOCK:
            _write_payload(archive_path, entry, output_path)
    else:
        _write_payload(archive_path, entry, output_path)
    return "extracted"


def _write_payload(archive_path: Path, entry: PazEntry, output_path: Path) -> None:
    payload: bytes = read_entry_payload(archive_path=archive_path, entry=entry)
    output_path.write_bytes(trim_payload_padding(payload, entry))


@dataclass(frozen=True)
class ExtractOutcome:
    """What became of one entry: `result` as `extract_entry` returns it, or the `error` it raised."""

    entry: PazEntry
    result: str | None
    error: Exception | None = None


def extract_each(
    paz_root: Path,
    output_root: Path,
    entries: Iterable[PazEntry],
    *,
    overwrite: bool,
    flat: bool = False,
) -> Iterator[ExtractOutcome]:
    """Extract `entries` on `EXTRACT_WORKERS` threads and yield the outcome of each.

    Entries that write the same output file run one after another in their
    given order, so the first one wins without `overwrite` and the last one
    with it. They are yielded together, at the place of the first.
    """

    def run(job: list[PazEntry]) -> list[ExtractOutcome]:
        return [_extract_outcome(paz_root, output_root, entry, overwrite, flat) for entry in job]

    with ThreadPoolExecutor(EXTRACT_WORKERS, thread_name_prefix="extract") as pool:
        for outcomes in pool.map(run, _jobs_by_output(entries, flat), buffersize=_QUEUED_JOBS):
            yield from outcomes


def _jobs_by_output(entries: Iterable[PazEntry], flat: bool) -> list[list[PazEntry]]:
    """`entries` grouped by the file they write, ignoring case as Windows does."""
    jobs: dict[str, list[PazEntry]] = {}
    for entry in entries:
        path = entry.internal_path.replace("\\", "/").lower()
        jobs.setdefault(path.rpartition("/")[2] if flat else path, []).append(entry)
    return list(jobs.values())


def _extract_outcome(
    paz_root: Path, output_root: Path, entry: PazEntry, overwrite: bool, flat: bool
) -> ExtractOutcome:
    try:
        return ExtractOutcome(entry, extract_entry(paz_root, output_root, entry, overwrite, flat))
    except Exception as ex:
        return ExtractOutcome(entry, None, ex)


def _normalize_ext(raw: str) -> str:
    ext: str = raw.strip().lower()
    return ext if ext.startswith(".") else "." + ext


# ── Tree generation ──────────────────────────────────────────────────────────

def _build_tree(paths: list[str]) -> dict:
    root: dict = {}
    for path in paths:
        parts = Path(path.replace("\\", "/")).parts
        node = root
        for part in parts[:-1]:
            if part not in node or not isinstance(node[part], dict):
                node[part] = {}
            node = node[part]
        filename = parts[-1]
        if filename not in node:
            node[filename] = None
    return root


def _render_tree_lines(node: dict, continuation: str, lines: list[str]) -> None:
    items = sorted(node.items(), key=lambda x: (isinstance(x[1], dict), x[0].lower()))
    files = [(k, v) for k, v in items if v is None]
    dirs = [(k, v) for k, v in items if isinstance(v, dict)]

    for fname, _ in files:
        lines.append(f"{continuation}│   {fname}")

    for i, (dname, dnode) in enumerate(dirs):
        is_last = i == len(dirs) - 1
        lines.append(continuation + "│")
        connector = "└───" if is_last else "├───"
        lines.append(f"{continuation}{connector}{dname}")
        child_cont = continuation + ("    " if is_last else "│   ")
        _render_tree_lines(dnode, child_cont, lines)


def generate_tree_markdown(entries: list[PazEntry], root_name: str) -> str:
    paths = [e.internal_path for e in entries]
    tree = _build_tree(paths)

    lines: list[str] = [root_name]
    _render_tree_lines(tree, "", lines)

    tree_text = "\n".join(lines)
    return f"# PAZ File Tree\n\n```\n{tree_text}\n```\n\n*{len(paths):,} files total*\n"


def write_tree(
    paz_root: Path,
    meta_path: Path,
    output_file: Path,
    path_filter: str | None,
    type_filter: list[str] | None,
    exclude_type: list[str] | None,
) -> None:
    entries: list[PazEntry] = parse_meta_file(meta_path)

    if path_filter:
        normalized_filter = path_filter.lower()
        entries = [e for e in entries if normalized_filter in Path(e.internal_path).name.lower()]

    if type_filter:
        flat_exts: list[str] = [tok for t in type_filter for tok in t.split()]
        allowed_exts: set[str] = {_normalize_ext(t) for t in flat_exts}
        entries = [e for e in entries if Path(e.internal_path).suffix.lower() in allowed_exts]

    if exclude_type:
        flat_exts = [tok for t in exclude_type for tok in t.split()]
        blocked_exts: set[str] = {_normalize_ext(t) for t in flat_exts}
        entries = [e for e in entries if Path(e.internal_path).suffix.lower() not in blocked_exts]

    logging.info("Building tree for %d entries…", len(entries))
    markdown = generate_tree_markdown(entries, paz_root.name)

    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text(markdown, encoding="utf-8")
    logging.info("Tree written to: %s", output_file)


def extract_all(
    paz_root: Path,
    meta_path: Path,
    output_root: Path,
    overwrite: bool,
    path_filter: str | None,
    type_filter: list[str] | None,
) -> None:
    entries: list[PazEntry] = parse_meta_file(meta_path)

    if path_filter:
        normalized_filter: str = path_filter.lower()
        entries = [
            entry
            for entry in entries
            if normalized_filter in entry.internal_path.lower()
        ]

    if type_filter:
        # Support both --type .dds .png  and  --type ".dds .png"
        flat_exts: list[str] = [tok for t in type_filter for tok in t.split()]
        allowed_exts: set[str] = {_normalize_ext(t) for t in flat_exts}
        entries = [
            entry
            for entry in entries
            if Path(entry.internal_path).suffix.lower() in allowed_exts
        ]

    logging.info("Using meta file: %s", meta_path)
    counts: ExtractCounts = extract_entries(paz_root, output_root, entries, overwrite)
    logging.info(
        "Done, extracted: %d  skipped: %d  failed: %d  total: %d",
        counts.extracted, counts.skipped, counts.failed, len(entries),
    )


@dataclass(frozen=True)
class ExtractCounts:
    extracted: int
    skipped: int
    failed: int


def extract_entries(
    paz_root: Path,
    output_root: Path,
    entries: list[PazEntry],
    overwrite: bool,
) -> ExtractCounts:
    """Extract `entries` (`extract_each`); a failed entry is logged and counted, not raised."""
    total: int = len(entries)
    logging.info("Entries to process: %d", total)

    extracted: int = 0
    skipped: int = 0
    failed: int = 0

    for i, outcome in enumerate(extract_each(paz_root, output_root, entries, overwrite=overwrite), start=1):
        path = outcome.entry.internal_path
        if outcome.error is not None:
            failed += 1
            logging.error("[%d/%d] FAILED %s: %s", i, total, path, outcome.error)
        elif outcome.result == "skipped":
            skipped += 1
            logging.debug("[%d/%d] Skipped (exists): %s", i, total, path)
        else:
            extracted += 1
            logging.info("[%d/%d] Extracted: %s", i, total, path)

    return ExtractCounts(extracted=extracted, skipped=skipped, failed=failed)


def build_parser() -> argparse.ArgumentParser:
    parser: argparse.ArgumentParser = argparse.ArgumentParser(
        description="Custom BDO PAZ extractor skeleton."
    )
    parser.add_argument(
        "--paz-root",
        type=Path,
        default=None,
        help="Folder containing BDO .paz files and exactly one .meta file.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Output folder.",
    )
    parser.add_argument(
        "--filter",
        type=str,
        default=None,
        help="Optional case-insensitive substring filter on internal paths.",
    )
    parser.add_argument(
        "--type",
        type=str,
        nargs="+",
        default=None,
        metavar="EXT",
        help="Only extract files with these extensions, e.g. --type .dds .png (case-insensitive).",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite existing files.",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable debug logging.",
    )
    parser.add_argument(
        "--exclude-type",
        type=str,
        nargs="+",
        default=None,
        metavar="EXT",
        help="Exclude files with these extensions, e.g. --exclude-type .dds .png (case-insensitive).",
    )
    parser.add_argument(
        "--tree",
        action="store_true",
        help="Generate a markdown file tree instead of extracting files.",
    )
    parser.add_argument(
        "--tree-file",
        type=Path,
        default=None,
        metavar="FILE",
        help="Output path for the markdown tree (default: <paz-root>/paz_tree.md). Implies --tree.",
    )
    return parser


def main() -> int:
    parser: argparse.ArgumentParser = build_parser()
    args: argparse.Namespace = parser.parse_args()

    configure_logging(args.verbose)

    paz_root: Path = args.paz_root
    output_root: Path = args.output

    if not paz_root.exists() or not paz_root.is_dir():
        logging.error("PAZ root does not exist: %s", paz_root)
        return 1

    try:
        meta_path: Path = find_single_meta_file(paz_root)
    except Exception as ex:
        logging.error(str(ex))
        return 1

    tree_mode: bool = args.tree or args.tree_file is not None

    if tree_mode:
        tree_output: Path = args.tree_file or (paz_root / "paz_tree.md")
        try:
            write_tree(
                paz_root=paz_root,
                meta_path=meta_path,
                output_file=tree_output,
                path_filter=args.filter,
                type_filter=args.type,
                exclude_type=args.exclude_type,
            )
        except Exception as ex:
            logging.exception("Fatal error: %s", ex)
            return 3
        return 0

    ensure_directory(output_root)

    try:
        extract_all(
            paz_root=paz_root,
            meta_path=meta_path,
            output_root=output_root,
            overwrite=args.overwrite,
            path_filter=args.filter,
            type_filter=args.type,
        )
    except NotImplementedError as ex:
        logging.error(str(ex))
        return 2
    except Exception as ex:
        logging.exception("Fatal error: %s", ex)
        return 3

    return 0


if __name__ == "__main__":
    sys.exit(main())