"""Builds the offset companion of a table from the table itself.

Client 3569 dropped the `*offset.dbss` files. The format doc's layout still
finds every row: this walks the table once, notes where each row starts and
ends, and writes the companion as older clients shipped it, so the readers of
both files work unchanged. Rows are in file order, where a shipped
companion often has another one.
"""
from __future__ import annotations

import struct
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass

from .model import sized_by_fields
from .offset_index import Span
from .row_places import NativePlaces, RowGroups, row_places
from .store import CompiledLayouts, layouts_of
from .values import ValueProblem
from .walk_model import Unwalkable, WalkError

_U32 = struct.Struct("<I")
_PABR_MAGIC = b"PABR"
# The empty string table, its offset and a zero.
_PABR_TAIL = struct.Struct("<III")
_COMPANION_SUFFIX = "offset.dbss"

# (table, row start, row end) -> the key the companion lists the row by.
ReadKey = Callable[[bytes, int, int], int]


def _key_at(code: str, at: int = 0) -> ReadKey:
    """A key `at` bytes into the row, or that many before its end when negative."""
    number = struct.Struct(f"<{code}")

    def read(data: bytes, start: int, end: int) -> int:
        return number.unpack_from(data, start + at if at >= 0 else end + at)[0]

    return read


def _title_key(data: bytes, start: int, _end: int) -> int:
    """`title_id`, behind the record's counted `contents_group_hashes`."""
    (count,) = _U32.unpack_from(data, start)
    return _U32.unpack_from(data, start + _U32.size * (1 + count))[0]


def _enchant_key(data: bytes, start: int, _end: int) -> int:
    """`level << 24 | enchant_key`, which the block holds as a u32 and a u8."""
    return _U32.unpack_from(data, start)[0] | data[start + _U32.size] << 24


@dataclass(frozen=True)
class CompanionFormat:
    """How one companion lists the rows of its table."""

    # Number type of the key in a companion row.
    key_code: str
    read_key: ReadKey
    # Bytes from the row start to where the companion points.
    lead: int = 0
    # Magic in front, string table trailer behind.
    is_pabr: bool = False
    # The rows sit one level down, in blocks the companion repeats with a count each.
    is_grouped: bool = False
    # A grouped companion opens with the number of blocks.
    has_group_count: bool = False
    # Reads the block's own key, which goes in front of its count, off its first row.
    read_group_key: ReadKey | None = None


def _bare(code: str, *, at: int = 0, lead: int = 0) -> CompanionFormat:
    return CompanionFormat(code, _key_at(code, at), lead)


def _pabr(code: str, *, at: int = 0, lead: int = 0) -> CompanionFormat:
    return CompanionFormat(code, _key_at(code, at), lead, is_pabr=True)


def _grouped(*, at: int = 0, lead: int = 0, has_group_count: bool = False, read_group_key: ReadKey | None = None) -> CompanionFormat:
    return CompanionFormat(
        "I", _key_at("I", at), lead, is_grouped=True, has_group_count=has_group_count, read_group_key=read_group_key
    )


# By table stem, as client 3561 shipped them: every companion a handler or a lookup index reads,
# but for two. `instancedungeonskillstatic.dbss` has no rows, and `cashitemmarketsetting.dbss`
# reads the same without its companion.
FORMATS: Mapping[str, CompanionFormat] = {
    "actionexp": _grouped(lead=4),
    "actionverificationindex": _bare("I", at=1, lead=1),
    "base_dialog": _pabr("Q"),
    "buff": _pabr("I"),
    "cashproduct": _bare("I"),
    "characterfunction": _pabr("I", lead=4),
    "characterobject": _pabr("I"),
    "characterstatic": _pabr("I", lead=4),
    "detail_dialog": _pabr("Q", lead=8),
    "dialogtext": _bare("I", lead=4),
    "dyeingpalette": _bare("B", lead=1),
    "employeeloyalismitem": _bare("I", at=1),
    "employeename": _bare("I"),
    "employeespawninfo": _bare("I"),
    "employeespawnposition": _bare("I"),
    "enchantstaticstatus": CompanionFormat("I", _enchant_key, is_pabr=True),
    "fairyequipskillaquire": _bare("H", lead=2),
    "fitnesslevel": _grouped(at=1),
    "growthpasscategory": _bare("I", lead=4),
    "guildskillexperience": _bare("H"),
    "itemenchant": _pabr("I"),
    "itemenchantbackend": _pabr("I", at=-6),
    "itemimprovement": _bare("I", lead=4),
    "itemimprovementsource": _bare("I", lead=4),
    "itemsubgroup": _pabr("I"),
    "journalquest": _grouped(at=4, has_group_count=True, read_group_key=_key_at("I")),
    "knowledgelearning": _grouped(lead=4, has_group_count=True),
    "lifeexp": _grouped(at=1, has_group_count=True),
    "maid": _bare("I", lead=4),
    "maincategory": _bare("H"),
    "mentalcard": _pabr("I"),
    "mentaltheme": _bare("H", lead=2),
    "monstergroup": _bare("H", lead=2),
    "npcgift": _bare("I", lead=4),
    "npcgiftdata": _bare("I", lead=4),
    "pcgrowth": _bare("B", lead=1),
    "pet": _bare("I", lead=4),
    "petaction": _bare("I"),
    "petequipskillaquire": _bare("H", lead=2),
    "petexp": _bare("H", lead=2),
    "petgrade": _bare("I", lead=4),
    "petskill": _bare("H", lead=2),
    "plantzone": _bare("I"),
    "productexperience": _bare("H"),
    "servantexperience": _bare("Q"),
    "skill": _pabr("I", lead=4),
    "skillexperience": _bare("H"),
    "skillsimply": _bare("I"),
    "skilltype": _pabr("I", lead=4),
    "title": CompanionFormat("I", _title_key),
    "titlebufflist": _bare("I"),
    "zodiacsignorder": _bare("H", lead=2),
}


def table_of_companion(name: str) -> str | None:
    """`x.dbss` for the `xoffset.dbss` this module can build, else None."""
    name = name.lower()
    if not name.endswith(_COMPANION_SUFFIX):
        return None
    stem = name.removesuffix(_COMPANION_SUFFIX)
    return f"{stem}.dbss" if stem in FORMATS else None


def build_companion(table: str, data: bytes, client: int | None, native: NativePlaces | None = None) -> bytes:
    """The offset companion of `table` (`x.dbss`), which holds `data`, with `native` doing the walk when given.

    Raises ValueProblem when no documented layout reads the table to its end.
    """
    companion = FORMATS[table.removesuffix(".dbss")]
    compiled = layouts_of(table)
    if compiled is None:
        raise ValueProblem("noLayout", name=table)
    groups = _row_groups(table, data, compiled, client, 2 if companion.is_grouped else 1, native)
    return _grouped_bytes(companion, data, groups) if companion.is_grouped else _flat_bytes(companion, data, groups[0])


def _row_groups(table: str, data: bytes, compiled: CompiledLayouts, client: int | None, depth: int, native: NativePlaces | None) -> RowGroups:
    problem: Exception | None = None
    for order in compiled.order(client):
        structures = {name: sized_by_fields(structure) for name, structure in compiled.structures(order).items()}
        try:
            return row_places(data, structures, depth, native)
        except (WalkError, Unwalkable, KeyError, struct.error) as ex:
            problem = problem or ex
    raise ValueProblem("noLayout", name=table) from problem


def _rows(companion: CompanionFormat, data: bytes, spans: Sequence[Span]) -> bytes:
    row = struct.Struct(f"<{companion.key_code}II")
    lead = companion.lead
    return b"".join(row.pack(companion.read_key(data, start, end), start + lead, end - start - lead) for start, end in spans)


def _flat_bytes(companion: CompanionFormat, data: bytes, spans: Sequence[Span]) -> bytes:
    body = _U32.pack(len(spans)) + _rows(companion, data, spans)
    if not companion.is_pabr:
        return body
    body = _PABR_MAGIC + body
    return body + _PABR_TAIL.pack(0, len(body), 0)


def _grouped_bytes(companion: CompanionFormat, data: bytes, groups: Sequence[Sequence[Span]]) -> bytes:
    parts = [_U32.pack(len(groups))] if companion.has_group_count else []
    for spans in groups:
        if companion.read_group_key is not None:
            parts.append(_U32.pack(companion.read_group_key(data, *spans[0]) if spans else 0))
        parts.append(_U32.pack(len(spans)))
        parts.append(_rows(companion, data, spans))
    return b"".join(parts)
