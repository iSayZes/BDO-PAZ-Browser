"""Private handler package for `.luac` client scripts."""
from __future__ import annotations

from bdo_preview import register_handler

from .script.handler import LuaScriptHandler


def register_luac_handlers() -> None:
    register_handler(".luac", LuaScriptHandler())
