"""Private handler package for the XML tables with a parsed view; every other `.xml` opens as text."""
from __future__ import annotations

from bdo_preview import register_handler

from .regionclientdata.handler import RegionClientDataHandler
from .regionclientdata.parser import FILE_NAMES


def register_xml_handlers() -> None:
    handler = RegionClientDataHandler()
    for file_name in FILE_NAMES:
        register_handler(file_name, handler)
