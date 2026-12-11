"""User-Agent del crawler, con il repository come contatto."""

from __future__ import annotations

from ade_mcp import __version__

CONTATTO = "https://github.com/gioggi/ade-mcp"


def user_agent() -> str:
    return f"ade-mcp-crawler/{__version__} (+{CONTATTO})"
