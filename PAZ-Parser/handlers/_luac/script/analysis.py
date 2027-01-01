"""What each function of a script uses, read from its bytecode without decompiling it.

The registers are followed in code order: a global, a field of a named table,
a constant or a new table keeps its value until the register is written again.
Code that a jump lands on can be reached with other values, so everything held
is forgotten there. A field two branches set to different constants keeps the last.
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field

from ..chunk import Constant, Function

(
    _MOVE, _LOADK, _LOADBOOL, _LOADNIL, _GETUPVAL, _GETGLOBAL, _GETTABLE, _SETGLOBAL, _SETUPVAL, _SETTABLE,
    _NEWTABLE, _SELF, _ADD, _SUB, _MUL, _DIV, _MOD, _POW, _UNM, _NOT, _LEN, _CONCAT, _JMP, _EQ, _LT, _LE,
    _TEST, _TESTSET, _CALL, _TAILCALL, _RETURN, _FORLOOP, _FORPREP, _TFORLOOP, _SETLIST, _CLOSE, _CLOSURE, _VARARG,
) = range(38)
_ARITHMETIC = {
    _ADD: lambda a, b: a + b,
    _SUB: lambda a, b: a - b,
    _MUL: lambda a, b: a * b,
}
_COMPARES = (_EQ, _LT, _LE)
_JUMPS = (_JMP, _FORLOOP, _FORPREP)
# Instructions that write no register A.
_NO_TARGET = (_SETGLOBAL, _SETUPVAL, _SETTABLE, _JMP, *_COMPARES, _TEST, _RETURN, _SETLIST, _CLOSE)
# A register-or-constant operand from this value on is a constant.
_FIRST_CONSTANT = 256
_JUMP_BIAS = 131071

MAIN_NAME = "main"
LOC_KEY_PREFIX = "LUA_"
ENUM_TABLE = "CppEnums"


@dataclass(frozen=True)
class Value:
    """A constant some register holds."""

    constant: Constant


@dataclass(frozen=True)
class Path:
    """A global, or a field reached from one: `CppEnums.ServantType`."""

    name: str


@dataclass(eq=False)
class Table:
    """A table the function builds; `name` is set once it is stored somewhere."""

    name: str = ""
    values: dict[str, Constant] = field(default_factory=dict)
    # Functions and tables stored in it before it has a name; they take theirs from it.
    children: dict[str, Table | Closure] = field(default_factory=dict)


@dataclass(frozen=True)
class Closure:
    index: int


_Held = Value | Path | Table | Closure


@dataclass(frozen=True)
class FunctionUse:
    """One function: its name and what its own code uses, each list in order of first use."""

    name: str
    function: Function
    calls: tuple[str, ...]
    methods: tuple[str, ...]
    enums: tuple[str, ...]
    loc_keys: tuple[str, ...]
    strings: tuple[str, ...]
    numbers: tuple[float, ...]
    # Constants stored in the fields of named tables, by table name.
    tables: dict[str, dict[str, Constant]]


def function_uses(main: Function) -> Iterator[FunctionUse]:
    """`main` and every nested function, each before the ones inside it."""
    yield from _uses(main, MAIN_NAME)


def _uses(function: Function, name: str) -> Iterator[FunctionUse]:
    tracer = _Tracer(function)
    tracer.run()
    yield tracer.result(name)
    for index, nested in enumerate(function.functions):
        own_name = tracer.closure_names.get(index) or f"{name}/{nested.line_defined}"
        yield from _uses(nested, own_name)


def _unique(values: Iterable) -> tuple:
    return tuple(dict.fromkeys(values))


class _Tracer:
    """Walks the code of one function once."""

    def __init__(self, function: Function) -> None:
        self._function = function
        self._held: dict[int, _Held] = {}
        # Constants this function stored under a dotted name, so `Defines.e100Percent` reads back as its number.
        self._stored: dict[str, Constant] = {}
        self._tables: dict[str, dict[str, Constant]] = {}
        self._calls: list[str] = []
        self._methods: list[str] = []
        self._paths: list[str] = []
        self._strings: list[str] = []
        self._numbers: list[float] = []
        self.closure_names: dict[int, str] = {}

    def result(self, name: str) -> FunctionUse:
        loc_keys = [text for text in self._strings if text.startswith(LOC_KEY_PREFIX)]
        return FunctionUse(
            name=name,
            function=self._function,
            calls=_unique(self._calls),
            methods=_unique(self._methods),
            enums=_leaves(path for path in self._paths if path.startswith(f"{ENUM_TABLE}.")),
            loc_keys=_unique(loc_keys),
            strings=_unique(text for text in self._strings if not text.startswith(LOC_KEY_PREFIX)),
            numbers=_unique(self._numbers),
            tables=self._tables,
        )

    def run(self) -> None:
        code = self._function.code
        targets = _jump_targets(code)
        skip_until = 0
        for pc, instruction in enumerate(code):
            if pc < skip_until:
                continue
            if pc in targets:
                self._held.clear()
                self._stored.clear()
            opcode = instruction & 63
            if opcode == _CLOSURE:
                # One pseudo instruction per upvalue follows; it names what the closure captures.
                index = instruction >> 14
                skip_until = pc + 1 + self._function.functions[index].upvalue_count
                self._closure(instruction >> 6 & 255, index, skip_until)
            elif opcode == _SETLIST and not instruction >> 14 & 511:
                skip_until = pc + 2  # the next word is the list's start, not an instruction
                self._literals(opcode, instruction)
            else:
                self._literals(opcode, instruction)
                self._step(opcode, instruction)

    def _closure(self, target: int, index: int, next_pc: int) -> None:
        self._held[target] = Closure(index)
        local = self._local_name(target, next_pc)
        if local:
            self.closure_names[index] = local

    def _local_name(self, register: int, pc: int) -> str:
        """The local variable in `register` at `pc`: locals take the registers in the order they are declared."""
        live = [local.name for local in self._function.locals if local.start_pc <= pc < local.end_pc]
        return live[register] if register < len(live) else ""

    def _literals(self, opcode: int, instruction: int) -> None:
        """Notes the constants an instruction uses as values; global, field and method names are not values."""
        b, c = instruction >> 23 & 511, instruction >> 14 & 511
        operands: tuple[int, ...] = ()
        if opcode == _LOADK:
            operands = ((instruction >> 14) + _FIRST_CONSTANT,)
        elif opcode == _SETTABLE:
            operands = (c,)
        elif opcode in _COMPARES or _ADD <= opcode <= _POW:
            operands = (b, c)
        for operand in operands:
            if operand < _FIRST_CONSTANT:
                continue
            constant = self._function.constants[operand - _FIRST_CONSTANT]
            if isinstance(constant, str):
                self._strings.append(constant)
            elif isinstance(constant, float):
                self._numbers.append(constant)

    def _operand(self, operand: int) -> _Held | None:
        if operand >= _FIRST_CONSTANT:
            return Value(self._function.constants[operand - _FIRST_CONSTANT])
        return self._held.get(operand)

    def _constant_name(self, index: int) -> str:
        name = self._function.constants[index]
        return name if isinstance(name, str) else str(name)

    def _step(self, opcode: int, instruction: int) -> None:
        a, b, c = instruction >> 6 & 255, instruction >> 23 & 511, instruction >> 14 & 511
        if opcode == _SETGLOBAL:
            self._store(self._constant_name(instruction >> 14), self._held.get(a))
        elif opcode == _SETUPVAL:
            names = self._function.upvalue_names
            self._name(self._held.get(a), names[b] if b < len(names) else "")
        elif opcode == _SETTABLE:
            self._set_field(self._held.get(a), self._operand(b), self._operand(c))
        elif opcode in (_CALL, _TAILCALL):
            called = self._held.get(a)
            if isinstance(called, Path):
                self._calls.append(called.name)
            self._forget_from(a)
        elif opcode == _SELF:
            method = self._operand(c)
            if isinstance(method, Value):
                self._methods.append(str(method.constant))
            self._held.pop(a, None)
            self._held.pop(a + 1, None)
        elif opcode in (_LOADNIL, _VARARG, _TFORLOOP):
            self._forget_from(a)
        elif opcode in (_FORLOOP, _FORPREP):
            self._forget_from(a)
        elif opcode not in _NO_TARGET:
            self._assign(a, self._result(opcode, instruction, b, c))

    def _result(self, opcode: int, instruction: int, b: int, c: int) -> _Held | None:
        """What an instruction that writes register A leaves there, when it is known."""
        if opcode == _MOVE:
            return self._held.get(b)
        if opcode == _LOADK:
            return Value(self._function.constants[instruction >> 14])
        if opcode == _LOADBOOL:
            return Value(bool(b))
        if opcode == _NEWTABLE:
            return Table()
        if opcode == _GETGLOBAL:
            return self._read(self._constant_name(instruction >> 14))
        if opcode == _GETTABLE:
            return self._field(self._held.get(b), self._operand(c))
        if opcode in _ARITHMETIC:
            return _computed(opcode, self._operand(b), self._operand(c))
        if opcode == _UNM:
            held = self._held.get(b)
            return Value(-held.constant) if isinstance(held, Value) and isinstance(held.constant, float) else None
        return None

    def _assign(self, register: int, held: _Held | None) -> None:
        if held is None:
            self._held.pop(register, None)
        else:
            self._held[register] = held

    def _forget_from(self, first: int) -> None:
        self._held = {register: held for register, held in self._held.items() if register < first}

    def _read(self, name: str) -> _Held:
        if name in self._stored:
            return Value(self._stored[name])
        return Path(name)

    def _field(self, owner: _Held | None, key: _Held | None) -> _Held | None:
        owner_name = owner.name if isinstance(owner, (Path, Table)) else ""
        if not owner_name or not isinstance(key, Value) or not isinstance(key.constant, str):
            return None
        name = f"{owner_name}.{key.constant}"
        self._paths.append(name)
        return self._read(name)

    def _set_field(self, owner: _Held | None, key: _Held | None, held: _Held | None) -> None:
        if not isinstance(owner, (Path, Table)) or not isinstance(key, Value):
            return
        key_text = key_name(key.constant)
        if isinstance(held, Value):
            values = owner.values if isinstance(owner, Table) else self._tables.setdefault(owner.name, {})
            values[key_text] = held.constant
        if owner.name:
            self._store(f"{owner.name}.{key_text}", held)
        elif isinstance(owner, Table) and isinstance(held, (Closure, Table)):
            owner.children[key_text] = held
            if isinstance(held, Closure):
                self._name(held, key_text)

    def _store(self, name: str, held: _Held | None) -> None:
        if isinstance(held, Value):
            self._stored[name] = held.constant
        else:
            self._stored.pop(name, None)
        self._name(held, name)

    def _name(self, held: _Held | None, name: str) -> None:
        if isinstance(held, Closure):
            self.closure_names[held.index] = name
        elif isinstance(held, Table) and name and not held.name:
            held.name = name
            self._tables[name] = held.values
            self._stored.update({f"{name}.{key}": value for key, value in held.values.items()})
            for key, child in held.children.items():
                self._name(child, f"{name}.{key}")


def _jump_targets(code: tuple[int, ...]) -> frozenset[int]:
    targets: set[int] = set()
    for pc, instruction in enumerate(code):
        opcode = instruction & 63
        if opcode in _JUMPS:
            targets.add(pc + 1 + (instruction >> 14) - _JUMP_BIAS)
        elif opcode == _LOADBOOL and instruction >> 14 & 511:
            targets.add(pc + 2)
    return frozenset(targets)


def _computed(opcode: int, left: _Held | None, right: _Held | None) -> _Held | None:
    if not isinstance(left, Value) or not isinstance(right, Value):
        return None
    if not isinstance(left.constant, float) or not isinstance(right.constant, float):
        return None
    return Value(_ARITHMETIC[opcode](left.constant, right.constant))


def _leaves(paths: Iterable[str]) -> tuple[str, ...]:
    """`paths` without those another one goes on from: `CppEnums.ServantType` before `CppEnums.ServantType.Type_Ship`."""
    unique = _unique(paths)
    parents = {path.rsplit(".", 1)[0] for path in unique}
    return tuple(path for path in unique if path not in parents)


def key_name(constant: Constant) -> str:
    """A table key or value as text: whole numbers without `.0`."""
    if isinstance(constant, bool):
        return "true" if constant else "false"
    if constant is None:
        return "nil"
    return constant if isinstance(constant, str) else f"{constant:.14g}"
