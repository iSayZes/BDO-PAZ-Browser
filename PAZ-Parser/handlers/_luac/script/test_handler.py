from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from _luac.chunk import HEADER, parse_luac
from _luac.script.analysis import FunctionUse, function_uses
from tests.framework import HandlerCase, HandlerResult, SchemaTest, TargetTest, case_id, run_case

_ENUM_SCRIPT = "global_define_cpp_enum.luac"

CASE = HandlerCase(
    handler_name=".luac",
    data_file=_ENUM_SCRIPT,
    companion_files={},
    loc_file=None,
    uses_loc=False,
    loc_fields=[],
    internal_path=f"luacscript/x64/include/{_ENUM_SCRIPT}",
    tests=[
        SchemaTest(required_keys=["name", "kind", "line_start", "line_end", "parameters", "calls", "methods", "enums",
                                  "loc_keys", "loc_texts", "strings", "numbers", "values"]),
        TargetTest(col="name", value="main", expected={"kind": "function"}),
        TargetTest(col="name", value="CppEnums.ContentsEventType", expected={"kind": "table"}),
    ],
)


@pytest.fixture(scope="module")
def script_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_luac(spec: Any, script_result: HandlerResult) -> None:
    script_result.check(spec)


def test_enum_values_and_computed_constants_are_read(script_result: HandlerResult) -> None:
    tables = {r["name"]: r["values"] for r in script_result.records if r["kind"] == "table"}
    assert "ContentsType_Housing = 0" in tables["CppEnums.ContentsEventType"]
    # Written as `CppDefine.e1Percent * 100` in the script.
    assert "e100Percent = 1000000" in tables["CppDefine"]


_MOVE, _LOADK, _GETGLOBAL, _GETTABLE, _SETGLOBAL, _SETTABLE, _NEWTABLE = 0, 1, 5, 6, 7, 9, 10
_SELF, _JMP, _CALL, _RETURN, _CLOSURE = 11, 22, 28, 30, 36
_K = 256
_JUMP_BIAS = 131071


def _abc(opcode: int, a: int, b: int = 0, c: int = 0) -> int:
    return opcode | a << 6 | c << 14 | b << 23


def _abx(opcode: int, a: int, bx: int) -> int:
    return opcode | a << 6 | bx << 14


def _text(text: str) -> bytes:
    raw = text.encode() + b"\0" if text else b""
    return struct.pack("<Q", len(raw)) + raw


def _constant(value: float | str) -> bytes:
    return b"\x04" + _text(value) if isinstance(value, str) else struct.pack("<Bd", 3, value)


def _function(
    code: list[int], constants: list[float | str], functions: tuple[bytes, ...] = (), line: int = 0,
    params: tuple[str, ...] = (), locals_: tuple[tuple[str, int, int], ...] = (),
) -> bytes:
    names = (*((name, 0, len(code)) for name in params), *locals_)
    return b"".join((
        _text(""), struct.pack("<ii4B", line, line, 0, len(params), 0, 9),
        struct.pack(f"<I{len(code)}I", len(code), *code),
        struct.pack("<I", len(constants)), *map(_constant, constants),
        struct.pack("<I", len(functions)), *functions,
        struct.pack("<II", 0, len(names)), *(_text(name) + struct.pack("<ii", start, end) for name, start, end in names),
        struct.pack("<I", 0),
    ))


def _uses(function: bytes) -> dict[str, FunctionUse]:
    return {use.name: use for use in function_uses(parse_luac(HEADER + function))}


def test_a_function_lists_its_calls_methods_enums_and_text_keys() -> None:
    # ToClient_Get(CppEnums.Kind.Ship, "LUA_KEY", "plain"):Show()
    body = _function(
        [
            _abx(_GETGLOBAL, 1, 0), _abx(_GETGLOBAL, 2, 1), _abc(_GETTABLE, 2, 2, _K + 2), _abc(_GETTABLE, 2, 2, _K + 3),
            _abx(_LOADK, 3, 4), _abx(_LOADK, 4, 5), _abc(_CALL, 1, 4, 2), _abc(_SELF, 1, 1, _K + 6), _abc(_CALL, 1, 2, 1),
            _abc(_RETURN, 0, 1),
        ],
        ["ToClient_Get", "CppEnums", "Kind", "Ship", "LUA_KEY", "plain", "Show"], line=5, params=("index",),
    )
    main = _function([_abx(_CLOSURE, 0, 0), _abx(_SETGLOBAL, 0, 0), _abc(_RETURN, 0, 1)], ["Open"], (body,))

    use = _uses(main)["Open"]

    assert (use.calls, use.methods, use.enums) == (("ToClient_Get",), ("Show",), ("CppEnums.Kind.Ship",))
    assert (use.loc_keys, use.strings) == (("LUA_KEY",), ("plain",))
    assert [local.name for local in use.function.locals] == ["index"]


def test_functions_are_named_after_their_field_or_local_and_else_after_their_line() -> None:
    inner = [_function([_abc(_RETURN, 0, 1)], [], line=line) for line in (3, 6, 9)]
    main = _function(
        [
            # Panel = { open = function() end }
            _abc(_NEWTABLE, 0), _abx(_CLOSURE, 1, 0), _abc(_SETTABLE, 0, _K, 1), _abx(_SETGLOBAL, 0, 1),
            # local function close() end
            _abx(_CLOSURE, 0, 1),
            # (function() end)()
            _abx(_CLOSURE, 1, 2), _abc(_CALL, 1, 1, 1), _abc(_RETURN, 0, 1),
        ],
        ["open", "Panel"], tuple(inner), locals_=(("close", 5, 8),),
    )

    assert list(_uses(main)) == ["main", "Panel.open", "close", "main/9"]


def test_a_value_does_not_survive_a_jump_target() -> None:
    # One branch loads 1 into the register, the other 2, then Panel.kind takes whichever it was.
    main = _function(
        [
            _abc(_NEWTABLE, 0), _abx(_SETGLOBAL, 0, 0), _abx(_LOADK, 1, 1), _abx(_JMP, 0, _JUMP_BIAS + 1),
            _abx(_LOADK, 1, 2), _abx(_GETGLOBAL, 0, 0), _abc(_SETTABLE, 0, _K + 3, 1), _abc(_RETURN, 0, 1),
        ],
        ["Panel", 1.0, 2.0, "kind"],
    )

    assert _uses(main)["main"].tables == {"Panel": {}}


@pytest.mark.parametrize(("data", "message"), [
    (b"\x1bLua\x52" + bytes(20), "Lua 5.1 header"),
    (HEADER + _function([], []) + b"\0", "main function ends at"),
    (HEADER + _function([], [])[:-6], "runs past"),
])
def test_other_bytes_raise(data: bytes, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        parse_luac(data)
