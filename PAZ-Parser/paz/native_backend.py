"""The compiled `_bdo_native` functions, None when the module is not installed.

`PAZ-Parser/native/` builds it (`pip install ./PAZ-Parser/native`, needs
Rust). `bdo_decompress.py`, `bdo_ice.py`, `bdo_checksum.py` and
`writer/splice.py` use these when they are set and their Python versions
otherwise; the Python versions are the reference. A module built before a
function was added lacks it, so the newer ones are looked up by name.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence

try:
    # The stub is PAZ-Parser/native/_bdo_native.pyi; there is no .py source.
    import _bdo_native  # pyright: ignore[reportMissingModuleSource]
except ImportError:
    _bdo_native = None

# (data, input_start, input_end, decompressed_length) -> decompressed bytes.
NativeUnpack = Callable[[bytes, int, int, int], bytes]
# (data, subkeys, sbox bytes) -> data run through the ICE rounds.
NativeIceCrypt = Callable[[bytes, Sequence[tuple[int, int, int]], bytes], bytes]
# (data) -> the Pearl Abyss checksum.
NativeChecksum = Callable[[bytes], int]
# (source path, target path, head, parts) -> (checksum, size) of the archive written.
NativeSplice = Callable[[str, str, bytes, Sequence[bytes | tuple[int, int]]], tuple[int, int]]

UNPACK: NativeUnpack | None = _bdo_native.unpack if _bdo_native is not None else None
ICE_CRYPT: NativeIceCrypt | None = _bdo_native.ice_crypt if _bdo_native is not None else None
PA_CHECKSUM: NativeChecksum | None = getattr(_bdo_native, "pa_checksum", None)
SPLICE_ARCHIVE: NativeSplice | None = getattr(_bdo_native, "splice_archive", None)
# Which decoders run, for the benchmark fingerprint: "native" or "python".
NAME: str = "native" if _bdo_native is not None else "python"
