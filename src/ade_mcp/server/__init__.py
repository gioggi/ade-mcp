"""App FastAPI con il server MCP montato su /mcp."""

from ade_mcp.server.web import crea_app

__all__ = ["crea_app"]
