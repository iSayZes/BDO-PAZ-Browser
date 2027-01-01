"""Read a compiled Lua 5.1 script (docs/file-formats/lua/luascript_luac.md).

A 12-byte header, then the main function: its code, its constants and its
nested functions, each stored the same way. The client scripts keep their
debug info, so local and upvalue names are there too.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass
from typing import TypeVar

from _common.record_reader import RecordReader

# Magic, version 5.1, official format, little-endian, 4-byte int, 8-byte size_t,
# 4-byte instructions, 8-byte floating point numbers.
HEADER = b"\x1bLua" + bytes((0x51, 0, 1, 4, 8, 4, 8, 0))

_NIL, _BOOLEAN, _NUMBER, _STRING = 0, 1, 3, 4
_U8 = struct.Struct("<B")
_U32 = struct.Struct("<I")
_U64 = struct.Struct("<Q")
_F64 = struct.Struct("<d")
_LINES = struct.Struct("<ii")
_FLAGS = struct.Struct("<4B")
# The stock compiler stops at 200 nested levels (LUAI_MAXCCALLS).
_MAX_DEPTH = 200

Constant = None | bool | float | str
_Item = TypeVar("_Item")


@dataclass(frozen=True)
class Local:
    name: str
    start_pc: int
    end_pc: int


@dataclass(frozen=True)
class Function:
    source: str
    line_defined: int
    last_line_defined: int
    upvalue_count: int
    param_count: int
    is_vararg: bool
    code: tuple[int, ...]
    constants: tuple[Constant, ...]
    functions: tuple[Function, ...]
    locals: tuple[Local, ...]
    upvalue_names: tuple[str, ...]


def parse_luac(data: bytes, name: str = "script") -> Function:
    """The main function. Raises ValueError when the bytes are not Lua 5.1 or do not end with it."""
    if data[: len(HEADER)] != HEADER:
        raise ValueError(f"{name} does not start with the Lua 5.1 header {HEADER.hex(' ')}")
    reader = RecordReader(data, len(HEADER), len(data), name)
    main = _function(reader, 0)
    if reader.remaining():
        raise ValueError(f"{name} main function ends at 0x{reader.pos:X}, the file at 0x{len(data):X}")
    return main


def _function(reader: RecordReader, depth: int) -> Function:
    if depth > _MAX_DEPTH:
        raise ValueError(f"functions nest deeper than {_MAX_DEPTH} at 0x{reader.pos:X}")
    source = _string(reader)
    line_defined, last_line_defined = reader.unpack(_LINES)
    upvalue_count, param_count, vararg, _max_stack_size = reader.unpack(_FLAGS)
    code = reader.unpack(struct.Struct(f"<{_count(reader, 4)}I"))
    constants = _items(reader, _constant)
    functions = _items(reader, lambda nested: _function(nested, depth + 1))
    reader.unpack(struct.Struct(f"<{_count(reader, 4)}i"))  # line of each instruction
    return Function(
        source=source,
        line_defined=line_defined,
        last_line_defined=last_line_defined,
        upvalue_count=upvalue_count,
        param_count=param_count,
        is_vararg=bool(vararg),
        code=tuple(code),
        constants=constants,
        functions=functions,
        locals=_items(reader, _local),
        upvalue_names=_items(reader, _string),
    )


def _items(reader: RecordReader, read: Callable[[RecordReader], _Item]) -> tuple[_Item, ...]:
    return tuple([read(reader) for _ in range(_count(reader, 1))])


def _count(reader: RecordReader, item_size: int) -> int:
    (count,) = reader.unpack(_U32)
    if count * item_size > reader.remaining():
        raise ValueError(f"count {count:,} at 0x{reader.pos - _U32.size:X} runs past the end")
    return count


def _constant(reader: RecordReader) -> Constant:
    (kind,) = reader.unpack(_U8)
    if kind == _NIL:
        return None
    if kind == _BOOLEAN:
        return bool(reader.unpack(_U8)[0])
    if kind == _NUMBER:
        return float(reader.unpack(_F64)[0])
    if kind == _STRING:
        return _string(reader)
    raise ValueError(f"unknown constant type {kind} at 0x{reader.pos - _U8.size:X}")


def _local(reader: RecordReader) -> Local:
    name = _string(reader)
    start_pc, end_pc = reader.unpack(_LINES)
    return Local(name, start_pc, end_pc)


def _string(reader: RecordReader) -> str:
    """A u64 length that counts the closing 0 byte, then the bytes; length 0 is no string."""
    (size,) = reader.unpack(_U64)
    if size > reader.remaining():
        raise ValueError(f"string length {size:,} at 0x{reader.pos - _U64.size:X} runs past the end")
    raw = bytes(reader.unpack(struct.Struct(f"<{size}s"))[0])
    return raw[:-1].decode("utf-8", errors="replace")
