"""`regionclientdata*.xml`: the NPCs the client places itself, per region.

    <RegionInfo Key="4">
        <SpawnInfo key="30159" dialogIndex="0" position="{x,y,z}" isUseCustomSpawnTimeData="False"
            spawnStartHourFromSpawn="-1" spawnEndHourFromSpawn="-1"/>

The regions follow each other with no root element, so a strict XML parser
stops after the first. Full description in
docs/file-formats/other/regionclientdata_xml.md.
"""

from __future__ import annotations

import re

# The part of the name after `regionclientdata`: none, or the code of the service that reads the copy.
_SERVICE_CODES = (
    "asia", "ch", "cs", "dv", "en", "gt", "id", "jp", "kr", "lv", "na", "ps", "ru", "sa", "th", "tr", "tw", "xb",
)
FILE_NAMES = ("regionclientdata.xml", *(f"regionclientdata_{code}_.xml" for code in _SERVICE_CODES))

_ELEMENT = re.compile(rb"<(RegionInfo|SpawnInfo)\b([^>]*)>")
_ATTRIBUTE = re.compile(rb'(\w+)="([^"]*)"')
_NO_HOUR = -1


def parse_regionclientdata(data: bytes) -> list[dict]:
    """One record per spawn, in file order. Raises ValueError on a file without regions or a spawn that lacks a value."""
    records: list[dict] = []
    region_key: int | None = None
    for match in _ELEMENT.finditer(data):
        attributes = {name.lower(): value for name, value in _ATTRIBUTE.findall(match[2])}
        try:
            if match[1] == b"RegionInfo":
                region_key = int(attributes[b"key"])
            else:
                records.append(_spawn(region_key, attributes))
        except (KeyError, ValueError) as ex:
            raise ValueError(f"{match[1].decode()} at 0x{match.start():X} has no usable value: {ex}") from ex
    if region_key is None:
        raise ValueError("it has no RegionInfo element")
    return records


def _spawn(region_key: int | None, attributes: dict[bytes, bytes]) -> dict:
    if region_key is None:
        raise ValueError("it stands before the first RegionInfo")
    x, y, z = (float(part) for part in attributes[b"position"].strip(b"{}").split(b","))
    return {
        "region_key": region_key,
        "character_id": int(attributes[b"key"]),
        "dialog_index": int(attributes[b"dialogindex"]),
        "x": x,
        "y": y,
        "z": z,
        "has_spawn_hours": attributes[b"isusecustomspawntimedata"].lower() == b"true",
        "spawn_start_hour": _hour(attributes[b"spawnstarthourfromspawn"]),
        "spawn_end_hour": _hour(attributes[b"spawnendhourfromspawn"]),
        "is_hardcore_npc": attributes.get(b"hardcorenpc", b"").lower() == b"true",
    }


def _hour(value: bytes) -> int | None:
    hour = int(value)
    return None if hour == _NO_HOUR else hour
