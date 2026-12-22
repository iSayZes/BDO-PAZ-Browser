"""The state as data (`_attributes`, `_elements`) and the dice text."""
from __future__ import annotations

from .elements import step_elements
from .script import PHASE_END, PHASE_START, PHASE_TICK, parse_script
from .steps import dice_text

_SCRIPT = """<root>
	<state name="Wait" behavior="idle" CallCycleTime="1000" CallCycleTime="500" exit="Wait">
		<start>
			<compute dest="_HP" expr="getHpRate()"/>
		</start>
		<findTarget state="Attack" dice="30" callcount="5" blendTime="0.3" target="aggro">
			<distance cmp="<=" value="450"/>
			<variable name="_HP" cmp="<=" value="70"/>
		</findTarget>
		<end>
			<changeState state="Wait"/>
		</end>
	</state>
</root>
"""


def test_state_attributes_keep_the_file_spelling_and_first_value() -> None:
    (wait,) = parse_script(_SCRIPT).states
    assert dict(wait.all_attrs) == {"name": "Wait", "behavior": "idle", "CallCycleTime": "1000", "exit": "Wait"}


def test_elements_keep_phase_order_and_conditions_as_objects() -> None:
    (wait,) = parse_script(_SCRIPT).states
    compute, find, change = step_elements(wait)

    assert [step["phase"] for step in (compute, find, change)] == [PHASE_START, PHASE_TICK, PHASE_END]
    assert compute["transition"] is None
    assert compute["attributes"] == {"dest": "_HP", "expr": "getHpRate()"}
    assert find["tag"] == "findTarget"
    assert find["transition"] == {
        "state": "Attack", "dice": "30", "call_count": "5", "blend_time": "0.3", "target": "aggro",
    }
    assert find["children"] == [
        {"tag": "distance", "attributes": {"cmp": "<=", "value": "450"}, "children": []},
        {"tag": "variable", "attributes": {"name": "_HP", "cmp": "<=", "value": "70"}, "children": []},
    ]
    assert change["transition"]["dice"] is None


def test_a_numeric_dice_reads_as_a_percent() -> None:
    assert dice_text("30") == "dice 30%"
    assert dice_text("AI_RandomMove") == "dice AI_RandomMove"
