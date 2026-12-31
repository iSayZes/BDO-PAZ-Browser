"""The colour and name of the regions a region map's palette points at, from `regioninfo.bss`."""

from __future__ import annotations

import logging

from _bss.regioninfo.parser import FILE_NAME, parse_regioninfo_records

REGIONINFO = f"gamecommondata/binary/{FILE_NAME}"


def region_colors(data: bytes | None) -> dict[int, int]:
    """Region key -> `0xrrggbb`; empty without the file or when it does not parse."""
    if data is None:
        return {}
    try:
        return {record["region_key"]: int(record["color"], 16) for record in parse_regioninfo_records(data)}
    except ValueError:
        logging.warning("%s could not be parsed for the region map colours", FILE_NAME, exc_info=True)
        return {}
