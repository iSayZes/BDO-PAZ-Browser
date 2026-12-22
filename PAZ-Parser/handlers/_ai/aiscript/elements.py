"""The children of a state as data, for `--json` and other tools.

Where `steps.py` builds display text, these dicts keep the script as written:
every attribute name and value as in the file (first value of a repeated
name), conditions and the children of actions as nested elements, in file
order. Transitions also carry their own attributes under fixed names, looked
up without case, since files spell them `callCount` or `callcount`.
"""
from __future__ import annotations

from _ai.xml_tree import XmlNode
from .script import AiState, is_transition

# Transition attribute -> its key in `transition`, the attribute looked up without case.
_TRANSITION_ATTRS = {
    "state": "state",
    "dice": "dice",
    "callcount": "call_count",
    "blendtime": "blend_time",
    "target": "target",
}


def element_dict(node: XmlNode) -> dict:
    """`{"tag": "distance", "attributes": {"cmp": "<=", "value": "450"}, "children": []}`."""
    return {
        "tag": node.tag,
        "attributes": dict(node.attrs),
        "children": [element_dict(child) for child in node.children],
    }


def _transition_dict(node: XmlNode) -> dict:
    """The transition attributes under fixed names, None when the element has none."""
    return {
        key: node.attr(name) if node.has_attr(name) else None
        for name, key in _TRANSITION_ATTRS.items()
    }


def step_elements(state: AiState) -> list[dict]:
    """Each child of the state with its phase (`start`, `tick`, `end`).

    A transition (a child with a `state` attribute) gets a `transition` dict;
    its `children` are its conditions. An action has `transition` None.
    """
    return [
        {
            "phase": phase,
            **element_dict(node),
            "transition": _transition_dict(node) if is_transition(node) else None,
        }
        for phase, node in state.steps
    ]
