"""Reading the named values of a field from a table of its doc (`format_docs/enum_fields.py`)."""
from __future__ import annotations

from pathlib import Path

import pytest

from format_docs.enum_fields import EnumField, compiled_enums, value_names

DOC = """# Doc

## Kinds

| Value | Name | Value | Name |
| ----- | ---- | ----- | ---- |
| `0` | `eKind_None` | 10 | [`eKind_Late`](#late) |
| 1 | `eKind_First` | 11 | none |
| 2 to 4 | `eKind_Range` | 12 | (`_Count`) |

## Counts

| Value | Rows |
| ----- | ---- |
| 0 | 12 |
"""


def test_side_by_side_columns_give_names_without_the_enum_prefix() -> None:
    assert value_names(DOC, "Kinds", "Name") == {"0": "None", "1": "First", "10": "Late"}


def test_a_table_without_the_column_gives_no_names() -> None:
    assert value_names(DOC, "Counts", "Name") == {}
    assert value_names(DOC, "Gone", "Name") == {}


def test_a_renamed_heading_stops_the_compile(tmp_path: Path) -> None:
    folder = tmp_path / "file-formats" / "bss"
    folder.mkdir(parents=True)
    (folder / "kind_bss.md").write_text(DOC, encoding="utf-8")

    with pytest.raises(ValueError, match="Gone"):
        compiled_enums(tmp_path, [EnumField("kind.bss", "kind", "kind_bss", "Gone", "Name")])
