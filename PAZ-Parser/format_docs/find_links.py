"""Finds the fields that hold a key of another table and writes `handlers/_layouts/links.json`.

    python -m format_docs.find_links [folder]    # from PAZ-Parser, after pytest filled tests/fixtures

A field gets a link when its name fits one of `_NAMES` and at least
`_MIN_SHARE` of its values in the client's files are keys of that table. Two
u16 side by side whose names fit `_PAIR` are linked together, as one quest ID.
"""
from __future__ import annotations

import json
import re
import sys
from collections.abc import Iterator, Mapping, Sequence
from concurrent.futures import ProcessPoolExecutor
from functools import partial
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if __name__ == "__main__":
    sys.path[:0] = [str(ROOT), str(ROOT / "handlers")]

from _common.layout.links import PAIR_SIGN, TARGETS, pair_key  # noqa: E402
from _common.layout.row_edit import value_text  # noqa: E402
from _common.layout.row_key import find_row_key, read_keys  # noqa: E402
from _common.layout.store import LAYOUTS_DIR, LINKS_FILE, layouts_of  # noqa: E402
from _common.layout.table_file import TableFile, open_table  # noqa: E402
from _common.layout.tree import Node, leaves  # noqa: E402
from _common.layout.values import ValueProblem  # noqa: E402

FIXTURES = ROOT / "tests" / "fixtures"
_NAMES: Mapping[str, re.Pattern[str]] = {
    "item": re.compile(r"(^|_)item(_enchant)?_(key|id)s?$|(^|_)items$|^result_material_id$|^(starter|class)_weapons$|^member_ids?$"),
    "character": re.compile(r"(^|_)(character|npc|pet|monster|room|house)_(key|id)s?$|^(manager|representative)_id$|^install_object_key$"),
    "skill": re.compile(r"(^|_)skill(_fusion|_learn_check)?_keys?(_\d+|_from|_to)?$|^(level_1|first_rank|next_rank)_keys?$"),
    "buff": re.compile(r"(^|_)buff_ids?$"),
    "knowledge": re.compile(r"^card_id$|(^|_)knowledge_key$"),
    "theme": re.compile(r"^theme_id$|^group_[abc]_id$|^parent_id$|^child_ids$"),
    "node": re.compile(r"(^|_)(node|waypoint)_(key|id)s?$"),
    "region": re.compile(r"(^|_)region_keys?$"),
    "title": re.compile(r"^title_(id|key)s?$"),
    "challenge": re.compile(r"^challenge_key$"),
    "exchange": re.compile(r"^exchange(_item)?_keys?$"),
    "quest": re.compile(r"(^|_)quests?$|(^|_)quest_(no|keys?)$|^packed_quest_ids?(_echo)?$|^page_quest_ids$"),
}
# The first field of a pair; the second is the same prefix and `quest_id`.
_PAIR = re.compile(r"^(?P<prefix>(?:.*_)?)quest_(?:chain_id|group)$")
_COPY = re.compile(r"_dup\d*$")
_MIN_SHARE = 0.97
_MIN_VALUES = 3
# A packed quest ID is one of about 20,000 keys in the whole u32 range, so one value is no chance hit.
_MIN_QUEST_VALUES = 1
_SAMPLE_ROWS = 400
_NO_KEY = frozenset({"0", "-1", "65535", "4294967295"})


def kind_by_name(field: str) -> str | None:
    """The target a field's name speaks of, or None."""
    if PAIR_SIGN in field:
        return "quest"
    return next((kind for kind, name in _NAMES.items() if name.search(_COPY.sub("", field))), None)


def find_links(folder: Path, jobs: int = 8) -> dict[str, dict[str, str]]:
    """File name -> field -> target kind, for every table in `folder`."""
    names = sorted((path for path in folder.iterdir() if path.suffix in (".bss", ".dbss")), key=lambda path: -path.stat().st_size)
    with ProcessPoolExecutor(jobs) as pool:
        kinds = list(TARGETS)
        keys = dict(zip(kinds, pool.map(partial(_target_keys, folder), kinds)))
        found = pool.map(partial(_named_values, folder), [path.name for path in names])
        links = {
            path.name.lower(): {
                field: kind for field, values in sorted(fields.items())
                if (kind := kind_by_name(field)) is not None and _are_keys(values, keys[kind], _MIN_QUEST_VALUES if kind == "quest" else _MIN_VALUES)
            }
            for path, fields in zip(names, found)
        }
    return {file: fields for file, fields in sorted(links.items()) if fields}


def _are_keys(values: set[str], keys: frozenset[str], min_values: int) -> bool:
    return len(values) >= min_values and len(values & keys) >= _MIN_SHARE * len(values)


def _open(folder: Path, name: str) -> TableFile | None:
    layouts = layouts_of(name)

    def read(file: str) -> bytes | None:
        path = folder / file
        return path.read_bytes() if path.is_file() else None

    try:
        return open_table(name, layouts, None, read) if layouts is not None else None
    except ValueProblem:
        return None


def _target_keys(folder: Path, kind: str) -> frozenset[str]:
    table = _open(folder, TARGETS[kind].file)
    if table is None:
        return frozenset()
    section = table.row_sections[0].name
    key = find_row_key(table, section)
    return frozenset(str(values[0]) for values in read_keys(table, section, key)) if key is not None else frozenset()


def _named_values(folder: Path, name: str) -> dict[str, set[str]]:
    """The values of the fields of `name` that may be links, but for its rows' own key."""
    table = _open(folder, name)
    found: dict[str, set[str]] = {}
    for section in table.row_sections if table is not None else ():
        assert table is not None
        kind = next((target.kind for target in TARGETS.values() if target.file == name.lower()), None)
        key = find_row_key(table, section.name) if kind is not None else None
        own = {path for paths in key.parts for path in paths} if key is not None else set()
        fmt = table.row_format(section.name)
        for row in range(0, len(section.spans), max(1, len(section.spans) // _SAMPLE_ROWS)):
            data = table.row_bytes(section.name, row)
            nodes = dict(leaves(fmt.read(data)))
            for pair, value in _pairs(nodes, data):
                found.setdefault(pair, set()).add(value)
            for path, node in nodes.items():
                field = next((part for part in reversed(path) if not part.isdigit()), "")
                if path in own or node.is_derived or node.is_text_ref or node.type_name not in ("u16", "u32", "i32"):
                    continue
                if kind_by_name(field) is not None and (value := value_text(node, data)) not in _NO_KEY:
                    found.setdefault(field, set()).add(value)
    return found


def _pairs(nodes: Mapping[tuple[str, ...], Node], data: bytes) -> Iterator[tuple[str, str]]:
    """The pairs of a row that name a quest: (`first+second`, packed quest ID)."""
    for path, node in nodes.items():
        match = _PAIR.match(path[-1])
        if match is None or node.type_name != "u16":
            continue
        name = f"{match['prefix']}quest_id"
        second = nodes.get((*path[:-1], name))
        if second is None or second.type_name != "u16" or second.start != node.end:
            continue
        chain, quest = int(value_text(node, data)), int(value_text(second, data))
        if chain and quest:
            yield f"{path[-1]}{PAIR_SIGN}{name}", str(pair_key(chain, quest))


def main(argv: Sequence[str]) -> int:
    links = find_links(Path(argv[0]) if argv else FIXTURES)
    lines = [f"  {json.dumps(file)}: {json.dumps(fields)}" for file, fields in links.items()]
    (LAYOUTS_DIR / LINKS_FILE).write_text("{\n" + ",\n".join(lines) + "\n}\n", encoding="utf-8", newline="\n")
    print(f"find_links: {sum(map(len, links.values()))} fields in {len(links)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
