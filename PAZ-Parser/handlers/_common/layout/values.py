"""Field values as text and as bytes: what the Edit tab shows and takes back."""
from __future__ import annotations

import math
import struct

from .type_grammar import NUMBER_SIZES

NUMBER_FORMATS = {
    "u8": "B", "i8": "b", "u16": "H", "i16": "h", "u32": "I", "i32": "i", "u64": "Q", "i64": "q",
    "f16": "e", "f32": "f", "f64": "d",
}
FLOATS = frozenset({"f16", "f32", "f64"})
_CHAR_ENCODINGS = {"char": "ascii", "char16": "utf-16-le"}
# The most digits that tell every value of the type apart.
_FLOAT_DIGITS = {"f16": 5, "f32": 9, "f64": 17}


class ValueProblem(Exception):
    """A value that does not fit its field. `key` names the text in `ui/lang/*.json`, section `editor`."""

    def __init__(self, key: str, **args: object) -> None:
        super().__init__(f"{key} {args}" if args else key)
        self.key = key
        self.args_by_name = args


def number_range(type_name: str) -> tuple[int, int] | None:
    """The smallest and largest value of a whole number type, None for a float."""
    if type_name in FLOATS:
        return None
    bits = NUMBER_SIZES[type_name] * 8
    return (0, 2**bits - 1) if type_name.startswith("u") else (-(2 ** (bits - 1)), 2 ** (bits - 1) - 1)


def decode_number(type_name: str, data: bytes) -> int | float:
    return struct.unpack(f"<{NUMBER_FORMATS[type_name]}", data)[0]


def number_text(type_name: str, data: bytes) -> str:
    """The value in the fewest digits that read back as the same bytes."""
    value = decode_number(type_name, data)
    if isinstance(value, int):
        return str(value)
    for digits in range(1, _FLOAT_DIGITS[type_name] + 1):
        text = f"{value:.{digits}g}"
        try:
            if struct.pack(f"<{NUMBER_FORMATS[type_name]}", float(text)) == data:
                return text
        except OverflowError:
            # Near the largest float, fewer digits round up past it.
            continue
    # A NaN with a payload has no text of its own.
    return repr(value)


def encode_number(type_name: str, text: str) -> bytes:
    """The bytes of a typed number: decimal, `0x` hex, or a decimal fraction for a float."""
    text = text.strip()
    limits = number_range(type_name)
    try:
        value: int | float = float(text) if limits is None else int(text, 0)
        if limits is None and not math.isfinite(value):
            raise ValueError(text)
    except ValueError:
        raise ValueProblem("notNumber", value=text) from None
    if limits is not None and not limits[0] <= value <= limits[1]:
        raise ValueProblem("outOfRange", low=f"{limits[0]:,}", high=f"{limits[1]:,}")
    try:
        return struct.pack(f"<{NUMBER_FORMATS[type_name]}", value)
    except OverflowError:
        raise ValueProblem("notNumber", value=text) from None


def decode_string(type_name: str, data: bytes) -> str:
    """The text of a whole `str8`, `str16` or `pstr` value, head included."""
    if type_name == "pstr":
        return data[5:].decode("utf-16-le" if data[0] else "utf-8", errors="replace")
    return data[8:].decode("ascii" if type_name == "str8" else "utf-16-le", errors="replace")


def encode_string(type_name: str, text: str, is_wide: bool = False) -> bytes:
    """`text` with its head. A `pstr` is UTF-16 when it was before (`is_wide`) or when it is not plain ASCII."""
    if type_name == "pstr":
        is_wide = is_wide or not text.isascii()
        raw = text.encode("utf-16-le" if is_wide else "utf-8")
        return struct.pack("<BI", is_wide, len(raw)) + raw
    if type_name == "str8":
        return struct.pack("<Q", len(text)) + _ascii(text)
    raw = text.encode("utf-16-le")
    return struct.pack("<Q", len(raw) // 2) + raw


def decode_chars(type_name: str, data: bytes) -> str:
    """The text of a fixed `char[N]` or `char16[N]` field, without the zeros that fill it."""
    return data.decode(_CHAR_ENCODINGS[type_name], errors="replace").rstrip("\x00")


def encode_chars(type_name: str, text: str, size: int) -> bytes:
    raw = _ascii(text) if type_name == "char" else text.encode("utf-16-le")
    if len(raw) > size:
        raise ValueProblem("tooLong", size=size // (1 if type_name == "char" else 2))
    return raw.ljust(size, b"\x00")


def encode_hex(text: str, size: int) -> bytes:
    """The bytes of a hex text such as `01 FF`, which must fill the field."""
    try:
        data = bytes.fromhex(text)
    except ValueError:
        raise ValueProblem("notHex") from None
    if len(data) != size:
        raise ValueProblem("hexSize", size=size, given=len(data))
    return data


def _ascii(text: str) -> bytes:
    try:
        return text.encode("ascii")
    except UnicodeEncodeError:
        raise ValueProblem("notAscii") from None
