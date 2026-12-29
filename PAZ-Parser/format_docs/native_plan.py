"""A layout as the plan `_bdo_native.walk_layout` runs (`PAZ-Parser/native/src/layout_plan.rs`).

A field's value goes into a numbered slot of its structure, and only when a
count, a condition, a sum or an offset pair reads it. The Rust walk passes
over the rest without decoding it.
"""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass

from _common.layout.model import Structure
from _common.layout.type_grammar import NUMBER_SIZES, Condition, Count, TypeSpec
from _common.layout.walk_model import Unwalkable
from _common.layout.walker import StructurePlan, StructureRow, literal, plan_structure, sum_key, unquoted

Literal = int | float | str
_SIZE = "size"
_ARRAY_COUNTS = ("fixed", "field", "sum", "end", "until")
_STRING_COUNTS = ("fixed", "field", "sum")


@dataclass(frozen=True, slots=True)
class PlanCount:
    """`value` is a number for a fixed count, a peek offset for a while count, else a slot."""

    kind: str
    value: int | None = None
    is_tied: bool = False
    tied: int | None = None
    stop: Literal | None = None
    stop_type: str | None = None


@dataclass(frozen=True, slots=True)
class PlanRow:
    """One field. `type_name` is its number, string or unit type, or `structure`."""

    id: int
    type_name: str
    element: int | None
    slot: int | None
    constant: int | None
    count: PlanCount | None
    inner: int | None
    is_inner_slot: bool
    condition: tuple[tuple[tuple[int | None, str, Literal], ...], ...]
    back: int


@dataclass(frozen=True, slots=True)
class PlanStructure:
    """A structure. `size_kind` is open, fixed, external (`size` is the offset file's index) or missing."""

    size_kind: str
    size: int
    slots: int
    size_slot: int
    trailer: int
    offset_slots: tuple[int, ...]
    size_slots: tuple[int, ...]
    summed: tuple[tuple[int, int], ...]
    sum_slots: tuple[int | None, ...]
    forward: tuple[PlanRow, ...]
    from_end: tuple[PlanRow, ...]


@dataclass(frozen=True)
class LayoutPlan:
    """The structures `top` reaches, itself first, and what their row IDs and indexes stand for."""

    structures: tuple[PlanStructure, ...]
    names: tuple[str, ...]
    # Row ID -> (structure, field).
    row_keys: tuple[tuple[str, str], ...]


def plan_layout(top: Structure, structures: Mapping[str, Structure], external_files: Sequence[str]) -> LayoutPlan:
    """The plan of a walk from `top`; raises `Unwalkable` for a form only the Python walk reports."""
    reached = _reached(top, structures)
    plans = [plan_structure(structure) for structure in reached]
    indexes = {structure.name: index for index, structure in enumerate(reached)}
    summed = tuple(sorted({name for plan in plans for name in plan.summed}))
    row_keys: list[tuple[str, str]] = []
    planned: list[PlanStructure] = []
    for structure, plan in zip(reached, plans, strict=True):
        slots = _slots(plan, summed)
        first_id = len(row_keys)
        rows = tuple(
            _row(row, first_id + number, slots, indexes, plans) for number, row in enumerate((*plan.forward, *plan.from_end))
        )
        row_keys.extend(row.cover_key for row in (*plan.forward, *plan.from_end))
        size_kind, size = _size(structure, external_files)
        planned.append(PlanStructure(
            size_kind, size, len(slots), slots[_SIZE], plan.trailer,
            tuple(slots[name] for name in plan.offset_names) if plan.notes_sizes else (),
            tuple(slots[name] for name in plan.size_names) if plan.notes_sizes else (),
            tuple((summed.index(name), slots[sum_key(name)]) for name in sorted(plan.summed)),
            tuple(slots.get(name) for name in summed),
            rows[: len(plan.forward)], rows[len(plan.forward) :],
        ))
    return LayoutPlan(tuple(planned), tuple(structure.name for structure in reached), tuple(row_keys))


def _reached(top: Structure, structures: Mapping[str, Structure]) -> tuple[Structure, ...]:
    """`top`, then every structure its fields name, directly or through another one."""
    reached = {top.name: top}
    queue = [top]
    while queue:
        for row in plan_structure(queue.pop(0)).rows:
            element = structures.get(row.spec.name) if row.spec.is_structure else None
            if element is not None and element.name not in reached:
                reached[element.name] = element
                queue.append(element)
    return tuple(reached.values())


def _slots(plan: StructurePlan, summed: Sequence[str]) -> dict[str, int]:
    """The slot of each value a walk of the structure reads back, `size` and its running totals included."""
    wanted = {_SIZE, *summed}
    for row in plan.rows:
        wanted.update(_read_names(row.spec))
    if plan.notes_sizes:
        wanted.update((*plan.offset_names, *plan.size_names))
    held = dict.fromkeys((*(row.field.name for row in plan.rows), _SIZE))
    names = [name for name in held if name in wanted]
    return {name: slot for slot, name in enumerate((*names, *(sum_key(name) for name in sorted(plan.summed))))}


def _read_names(spec: TypeSpec) -> tuple[str, ...]:
    """The values of the enclosing structure a count or condition reads."""
    names: list[str] = []
    if spec.count is not None and spec.count.kind in ("field", "until"):
        names.append(str(spec.count.value))
    if spec.count is not None and spec.count.equals is not None:
        names.append(spec.count.equals)
    if isinstance(spec.inner, str):
        names.append(spec.inner)
    if spec.condition is not None:
        names.extend(spec.condition.fields)
    return tuple(names)


def _size(structure: Structure, external_files: Sequence[str]) -> tuple[str, int]:
    spec = structure.size
    if spec is None:
        return "open", 0
    if spec.external:
        return ("external", external_files.index(spec.external)) if spec.external in external_files else ("missing", 0)
    if spec.is_variable or spec.fixed is None:
        return "open", 0
    return "fixed", spec.fixed


def _row(
    row: StructureRow, row_id: int, slots: Mapping[str, int], indexes: Mapping[str, int], plans: Sequence[StructurePlan]
) -> PlanRow:
    spec = row.spec
    element = indexes.get(spec.name) if spec.is_structure else None
    is_kept = spec.count is None or spec.name in ("char", "char16")
    return PlanRow(
        row_id,
        "structure" if spec.is_structure else spec.name,
        element,
        slots.get(row.field.name) if is_kept and not spec.is_structure else None,
        spec.constant,
        _count(row, slots, None if element is None else plans[element]),
        slots.get(spec.inner) if isinstance(spec.inner, str) else spec.inner,
        isinstance(spec.inner, str),
        _condition(spec.condition, slots),
        row.offset.value if row.is_from_end else 0,
    )


def _count(row: StructureRow, slots: Mapping[str, int], element: StructurePlan | None) -> PlanCount | None:
    count = row.spec.count
    if count is None:
        if not row.spec.is_structure and row.unit and row.number is None:
            raise Unwalkable(f"`{row.field.name}` is a {row.spec.name} without a count")
        return None
    planned = _while_count(row, count, element) if count.kind == "while" else _plain_count(count, slots)
    if not row.spec.is_structure and planned.kind not in (_ARRAY_COUNTS if row.unit else _STRING_COUNTS):
        raise Unwalkable(f"`{row.field.name}` has a count a walk cannot follow")
    return planned


def _plain_count(count: Count, slots: Mapping[str, int]) -> PlanCount:
    if count.kind == "fixed":
        return PlanCount("fixed", int(count.value))
    if count.kind == "sum":
        return PlanCount("sum", slots[sum_key(str(count.value))])
    if count.kind == "rest" or (count.kind == "until" and count.value == "end"):
        return PlanCount("end")
    if count.kind == "until":
        return PlanCount("until", slots.get(str(count.value)))
    if count.kind == "field":
        tied = None if count.equals is None else slots.get(count.equals)
        return PlanCount("field", slots.get(str(count.value)), count.equals is not None, tied)
    raise Unwalkable(f"a `{count.kind}` count cannot be followed")


def _while_count(row: StructureRow, count: Count, element: StructurePlan | None) -> PlanCount:
    peek = None if element is None else next((r for r in element.rows if r.field.name == str(count.value)), None)
    if (
        peek is None or peek.offset.anchor is not None or peek.spec.name not in NUMBER_SIZES
        or peek.spec.count is not None or peek.spec.condition is not None or count.stop is None
    ):
        raise Unwalkable(f"`{row.field.name}` stops at a field that is not a number at a fixed offset")
    return PlanCount("while", peek.offset.value, stop=literal(count.stop), stop_type=peek.spec.name)


def _condition(condition: Condition | None, slots: Mapping[str, int]) -> tuple[tuple[tuple[int | None, str, Literal], ...], ...]:
    if condition is None:
        return ()
    return tuple(
        tuple(
            (slots.get(clause.field), clause.op, unquoted(clause.value) if "^" in clause.op else literal(clause.value))
            for clause in group
        )
        for group in condition.groups
    )
