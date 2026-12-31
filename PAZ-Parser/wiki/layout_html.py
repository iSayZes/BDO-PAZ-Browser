"""HTML for the Layout card of a converted doc: structure cards, byte maps and field tables.

The layout on show is picked on the Versions card's timeline; a doc without
Versions rows gets tabs instead. The pill in the card head names the layout.
"""
from __future__ import annotations

from collections.abc import Iterable, Mapping
from html import escape

from .layout_view import FieldView, LayoutView, StructureView
from .markdown_html import LinkMap, render_inline, render_markdown, slug
from .type_html import type_html

_STATE_LABEL = {"known": "Known", "unknown": "Unknown", "ref": "Structure"}
# A longer field shows only the bytes at its ends: `cells` of worldmapgrid.bss has 4,317,184 of them, a 198 MB page.
_MAX_FIELD_CELLS = 1024
# One row of the map at its full width (`--cols` in wiki.css).
_END_CELLS = 32
_EMPTY_CELL = '<span class="muted">-</span>'


def layouts_card(views: tuple[LayoutView, ...], links: LinkMap, pills: Mapping[int, str], has_timeline: bool) -> str:
    """The Layout card; `pills` names each layout and its clients for the head's pill.

    With `has_timeline` the Versions card picks the layout; otherwise a doc with more than one gets tabs.
    """
    heading_ids = _heading_ids(views)
    panels = "".join(_panel(view, index == 0, heading_ids, links) for index, view in enumerate(views))
    tab_bar = ""
    if len(views) > 1 and not has_timeline:
        tabs = "".join(_tab(view, index == 0, pills[view.number]) for index, view in enumerate(views))
        tab_bar = f'<div class="segmented" role="tablist" aria-label="Layout" id="layoutTabs">{tabs}</div>'
    pill = f'<span class="pill accent" id="layoutPill">{escape(pills[views[0].number])}</span>' if views else ""
    return (
        '<section class="card" aria-labelledby="layouts"><div class="card-head">'
        f'<h2 id="layouts">Layout</h2>{pill}{tab_bar}</div><div class="card-body">'
        '<div class="legend-row" aria-hidden="true"><span><i class="dot known"></i>Known</span>'
        '<span><i class="dot unknown"></i>Unknown</span><span><i class="dot ref"></i>Structure, counted in its own table</span>'
        f'<span>Hatched: variable size</span></div><div id="layoutPanels">{panels}</div></div></section>'
    )


def _tab(view: LayoutView, is_current: bool, pill: str) -> str:
    active = ' class="active"' if is_current else ""
    label = "current" if is_current else "older"
    return (
        f'<button type="button" role="tab" id="tab-l{view.number}" aria-controls="panel-l{view.number}" '
        f'data-layout="{view.number}" data-pill="{escape(pill)}"{active}>Layout {view.number}<span class="seg-sub">{label}</span></button>'
    )


def _heading_ids(views: tuple[LayoutView, ...]) -> dict[tuple[int, str], str]:
    """The ids GitHub gives the structure headings, by layout and structure, so `#row-24-bytes` links work.

    A heading that several layouts repeat has its id in the newest one, as on GitHub.
    """
    ids: dict[tuple[int, str], str] = {}
    taken: set[str] = set()
    for view in views:
        for structure in view.structures:
            heading_id = slug(structure.heading)
            if structure.origin == "inherited" or heading_id in taken:
                continue
            taken.add(heading_id)
            ids[(view.number, structure.structure.name)] = heading_id
    return ids


def _panel(view: LayoutView, is_shown: bool, heading_ids: Mapping[tuple[int, str], str], links: LinkMap) -> str:
    intro = f'<div class="layout-intro prose">{render_markdown(view.intro, links)}</div>' if view.intro else ""
    cards = "".join(_structure_card(structure, view.number, heading_ids.get((view.number, structure.structure.name)), links) for structure in view.structures)
    hidden = "" if is_shown else " hidden"
    return (
        f'<div class="layout-panel" role="tabpanel" id="panel-l{view.number}" aria-labelledby="tab-l{view.number}" '
        f'data-layout="{view.number}"{hidden}><span id="layout-{view.number}"></span>{intro}{cards}</div>'
    )


def _structure_card(view: StructureView, layout: int, heading_id: str | None, links: LinkMap) -> str:
    size = view.heading[len(view.structure.name):].strip()
    size_html = f' <span class="struct-size">{escape(size)}</span>' if size else ""
    id_html = f' id="{heading_id}"' if heading_id else ""
    head = (
        f'<div class="struct-head"><h3{id_html}>{render_inline(view.structure.name, links)}{size_html}</h3>'
        f'<span class="struct-cov">{_coverage(view)}</span></div>'
    )
    desc = f'<div class="struct-desc prose">{render_markdown(view.desc, links)}</div>' if view.desc else ""
    extra = f'<div class="struct-extra prose">{render_markdown(view.extra, links)}</div>' if view.extra else ""
    readout = '<div class="readout" aria-live="polite">Point at a byte or a row to see its field.</div>'
    body = desc + readout + _byte_map(view.fields, layout) + _field_table(view.fields, layout, links) + extra
    return f'<article class="struct" id="{structure_id(layout, view.structure.name)}" data-struct>{head}{body}</article>'


def structure_id(layout: int, name: str) -> str:
    return f"l{layout}-{slug(name)}"


def _coverage(view: StructureView) -> str:
    parts = [
        f'<span><i class="dot known"></i>{view.known} B known</span>',
        f'<span><i class="dot unknown"></i>{view.unknown} B unknown</span>',
    ]
    if view.variable:
        parts.append(f"<span>+ {escape(', '.join(field.field.name for field in view.variable))}</span>")
    return "".join(parts)


def _byte_map(fields: tuple[FieldView, ...], layout: int) -> str:
    """One cell per byte while offsets are absolute; a variable field, and the middle of a very long one, is one wide cell."""
    cells: list[str] = []
    is_absolute = True
    position = 0
    for index, view in enumerate(fields):
        if view.size is None:
            is_absolute = False
            label = f"{escape(view.field.name)} · {_type_cell(view.field.type_text)}"
            if view.ref:
                cells.append(f'<a class="b var {view.state} start end" data-f="{index}" href="#{structure_id(layout, view.ref)}">{label}</a>')
            else:
                cells.append(f'<span class="b var {view.state} start end" data-f="{index}">{label}</span>')
            continue
        for k in _shown_bytes(view.size):
            if k is None:
                hidden = view.size - 2 * _END_CELLS
                cells.append(f'<span class="b var {view.state}" data-f="{index}">… {hidden:,} bytes …</span>')
                continue
            edges = (" start" if k == 0 else "") + (" end" if k == view.size - 1 else "")
            text = f"{position + k:02X}" if is_absolute else ""
            cells.append(f'<span class="b {view.state}{edges}" data-f="{index}">{text}</span>')
        position += view.size
    return f'<div class="bytemap" aria-hidden="true">{"".join(cells)}</div>'


def _shown_bytes(size: int) -> Iterable[int | None]:
    """The bytes of a field that get a cell; None stands for those left out of a very long one."""
    if size <= _MAX_FIELD_CELLS:
        return range(size)
    return (*range(_END_CELLS), None, *range(size - _END_CELLS, size))


def _field_table(fields: tuple[FieldView, ...], layout: int, links: LinkMap) -> str:
    extra_headers = [header for header, _ in fields[0].field.extra] if fields else []
    head = "<tr><th>Offset</th><th>Type</th><th>Field</th>"
    head += "".join(f"<th>{render_inline(header, links)}</th>" for header in extra_headers) + "<th>Notes</th></tr>"
    rows = "".join(_field_row(index, view, layout, links) for index, view in enumerate(fields))
    return f'<div class="table-wrap"><table class="data-table"><thead>{head}</thead><tbody>{rows}</tbody></table></div>'


def _field_row(index: int, view: FieldView, layout: int, links: LinkMap) -> str:
    field = view.field
    type_cell = _type_cell(field.type_text)
    if view.ref:
        type_cell = f'<a href="#{structure_id(layout, view.ref)}">{type_cell}</a>'
    extra = "".join(f"<td>{render_inline(cell, links) if cell else _EMPTY_CELL}</td>" for _, cell in field.extra)
    return (
        f'<tr data-f="{index}"><td class="mono muted">{escape(field.offset.strip("`"))}</td><td class="mono">{type_cell}</td>'
        f'<td><span class="field-name" title="{_STATE_LABEL[view.state]}"><i class="dot {view.state}"></i>{escape(field.name)}</span></td>'
        f'{extra}<td class="notes">{render_inline(field.notes, links)}</td></tr>'
    )


def _type_cell(type_text: str) -> str:
    """A Type cell as colored tokens, or as plain text when it is not in the type grammar."""
    return type_html(type_text) or escape(type_text)
