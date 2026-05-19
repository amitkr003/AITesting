"""Run TheTestingAcademy MCP over HTTP for MCP Inspector (avoids Windows path bugs)."""

from server import mcp

if __name__ == "__main__":
    mcp.run(transport="http", host="127.0.0.1", port=8765)
