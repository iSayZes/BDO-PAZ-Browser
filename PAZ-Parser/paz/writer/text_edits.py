"""Edited texts of the LOC files, which lie in `ads/` next to the PAZ folder.

`_paz_mod/text/<LOC file>.json` lists the changed texts and
`_paz_mod/original_text/<LOC file>` is the untouched file. A write builds the
new file from that original and the whole list, and its moves join the ones of
the archives in a single swap.
"""

from __future__ import annotations

import json
import shutil
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from pathlib import Path

from .errors import WriterError
from .loc_file import LocKey, edit_stream, pack_stream, read_stream
from .mod_folder import Digest, ModFolder
from .splice import write_flushed
from .swap import Move

LOC_FOLDER = "ads"
_FORMAT = 1
_KEY_PARTS = 5
_SPACE_MARGIN = 64 * 1024 * 1024


@dataclass(frozen=True)
class SavedText:
    text: str
    # The text the client came with, None when it had none for the key.
    original: str | None


@dataclass(frozen=True)
class TextEdits:
    """The changed texts of one LOC file, and the digest of the file that holds them."""

    written: Digest
    texts: Mapping[LocKey, SavedText]

    def to_json(self) -> str:
        rows = [[*key, saved.text, saved.original] for key, saved in sorted(self.texts.items())]
        return json.dumps({"format": _FORMAT, "written": vars(self.written), "texts": rows}, ensure_ascii=True, indent=1)


def is_loc_file(name: str) -> bool:
    """True for the name an edited LOC file has in the list of edits; an archive path has a folder."""
    return "/" not in name and name.lower().endswith(".loc")


def loc_files(paz: Path) -> Path:
    return paz.parent / LOC_FOLDER


def read_text_edits(folder: Path) -> dict[str, TextEdits]:
    """LOC file name -> its edits, from the JSON files in `folder`. Raises WriterError when one is unreadable."""
    if not folder.is_dir():
        return {}
    return {path.name.removesuffix(".json"): _read(path) for path in sorted(folder.glob("*.loc.json"))}


def _read(path: Path) -> TextEdits:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if data["format"] != _FORMAT:
            raise ValueError(f"text format {data['format']}")
        texts = {_key(row[:_KEY_PARTS]): SavedText(*row[_KEY_PARTS:]) for row in data["texts"]}
        return TextEdits(Digest(**data["written"]), texts)
    except (ValueError, KeyError, TypeError) as ex:
        raise WriterError("badState", path=path) from ex


def _key(parts: list[int]) -> LocKey:
    str_type, id1, id2, id3, id4 = parts
    return str_type, id1, id2, id3, id4


class TextWrite:
    """The LOC part of a write. `None` for a text puts the original back."""

    def __init__(self, mod: ModFolder, changes: Mapping[str, Mapping[LocKey, str | None]], restore: Iterable[str]) -> None:
        self._mod = mod
        saved = read_text_edits(mod.text)
        dropped = {name for name in restore if name in saved}
        # LOC file name -> its new content, None to put the original back.
        self._contents: dict[str, bytes | None] = {}
        self._edits: dict[str, TextEdits] = {}
        self._saved = saved
        for name in sorted(dropped | changes.keys()):
            before = {key: text.text for key, text in saved[name].texts.items()} if name in saved else {}
            wanted = {} if name in dropped else dict(before)
            wanted.update((key, text) for key, text in changes.get(name, {}).items() if text is not None)
            for key, text in changes.get(name, {}).items():
                if text is None:
                    wanted.pop(key, None)
            if wanted != before:
                self._plan(name, wanted)

    @property
    def written(self) -> tuple[str, ...]:
        return tuple(name for name, content in self._contents.items() if content is not None)

    @property
    def restored(self) -> tuple[str, ...]:
        return tuple(name for name, content in self._contents.items() if content is None)

    def _plan(self, name: str, wanted: Mapping[LocKey, str]) -> None:
        current = self._current(name)
        is_first = name not in self._saved
        if not is_first and Digest.of(current) != self._saved[name].written:
            raise WriterError("clientChanged")
        original = current if is_first else (self._mod.original_text / name).read_bytes()
        stream = read_stream(original)
        _, originals = edit_stream(stream, wanted)
        texts = {key: SavedText(text, originals[key]) for key, text in wanted.items() if text != originals[key]}
        if not texts:
            if not is_first:
                self._contents[name] = None
            return
        edited, _ = edit_stream(stream, {key: saved.text for key, saved in texts.items()})
        content = pack_stream(edited)
        if read_stream(content) != edited:
            raise WriterError("verifyFailed", what=name)
        self._contents[name] = content
        self._edits[name] = TextEdits(Digest.of(content), texts)

    def _current(self, name: str) -> bytes:
        try:
            return (loc_files(self._mod.paz) / name).read_bytes()
        except FileNotFoundError as ex:
            raise WriterError("noSuchFile", path=f"{LOC_FOLDER}/{name}") from ex

    def stage(self) -> list[Move]:
        """Write the new files to `staging/`; returns the moves that put them in place."""
        contents = {name: data for name, data in self._contents.items() if data is not None}
        needed = sum(map(len, contents.values())) + _SPACE_MARGIN
        free = shutil.disk_usage(self._mod.paz).free
        if free < needed:
            megabyte = 1024 * 1024
            raise WriterError("diskFull", needed=f"{needed // megabyte:,}", free=f"{free // megabyte:,}")
        folder = self._mod.staging / "text"
        moves: list[Move] = []
        for name, data in contents.items():
            folder.mkdir(parents=True, exist_ok=True)
            write_flushed(folder / name, data)
            if (folder / name).read_bytes() != data:
                raise WriterError("verifyFailed", what=name)
            write_flushed(folder / f"{name}.json", self._edits[name].to_json().encode("utf-8"))
            is_first = name not in self._saved
            aside = self._mod.original_text if is_first else self._mod.trash / "text"
            moves.append(Move(_client_path(name), _inside(self._mod, folder / name), _inside(self._mod, aside / name)))
            json_aside = None if is_first else _inside(self._mod, self._mod.trash / "text" / f"{name}.json")
            moves.append(Move(
                _inside(self._mod, self._mod.text / f"{name}.json"), _inside(self._mod, folder / f"{name}.json"), json_aside,
            ))
        for name in self.restored:
            moves += restore_moves(self._mod, name, is_current=True, json_folder=self._mod.trash / "text")
        return moves


def restore_moves(mod: ModFolder, name: str, *, is_current: bool, json_folder: Path) -> list[Move]:
    """Put the original of a LOC file back and its list of edits into `json_folder`.

    Without `is_current` a client update replaced the file: it stays, and the outdated original goes.
    """
    saved, trash = _inside(mod, mod.original_text / name), _inside(mod, mod.trash / "text" / name)
    listed = f"{name}.json"
    return [
        Move(_client_path(name), saved, trash) if is_current else Move(saved, None, trash),
        Move(_inside(mod, mod.text / listed), None, _inside(mod, json_folder / listed)),
    ]


def restore_all_moves(mod: ModFolder, json_folder: Path) -> tuple[list[Move], list[str]]:
    """The moves that undo every text edit, and the LOC files they put back or give up."""
    moves: list[Move] = []
    edits = read_text_edits(mod.text)
    for name, edit in edits.items():
        path = loc_files(mod.paz) / name
        is_current = path.is_file() and Digest.of(path.read_bytes()) == edit.written
        moves += restore_moves(mod, name, is_current=is_current, json_folder=json_folder)
    return moves, list(edits)


def _client_path(name: str) -> str:
    """The LOC file as a move spells it, from the PAZ folder."""
    return f"../{LOC_FOLDER}/{name}"


def _inside(mod: ModFolder, path: Path) -> str:
    return path.relative_to(mod.paz).as_posix()
