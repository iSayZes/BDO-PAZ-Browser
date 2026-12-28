"""How the writer stores a file: the inverse of `read_entry_payload`.

`.dbss` files go in as they are. Every other file gets the 9-byte header of a
payload that is not compressed (flag 0x6E, stored length, original length),
zero padding to 8 bytes and ICE. Both are what the official packer writes for
files it does not compress. An empty file has no payload at all, as the 171
empty files of client 3561.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from paz.bdo_payload_reader import ice_encrypt_bytes, is_encrypted_path

_HEADER = struct.Struct("<BII")
_HEADER_ONLY_FLAG = 0x6E


@dataclass(frozen=True)
class Payload:
    """A file as an archive stores it, and its size when read back."""

    stored: bytes
    original_size: int


def encode_payload(internal_path: str, data: bytes) -> Payload:
    if not data or not is_encrypted_path(internal_path):
        return Payload(data, len(data))
    header = _HEADER.pack(_HEADER_ONLY_FLAG, len(data) + _HEADER.size, len(data))
    return Payload(ice_encrypt_bytes(header + data), len(data))
