"""Verify tool/resource/prompt counts via MCP stdio client."""

import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parents[1]
SERVER = ROOT / "thetestingacademy_mcp" / "server.py"
PYTHON = ROOT / ".venv" / "Scripts" / "python.exe"


async def main() -> None:
    params = StdioServerParameters(
        command=str(PYTHON),
        args=[str(SERVER)],
        cwd=str(ROOT),
    )
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            resources = await session.list_resources()
            prompts = await session.list_prompts()
            print(f"TOOLS={len(tools.tools)}")
            print(f"RESOURCES={len(resources.resources)}")
            print(f"PROMPTS={len(prompts.prompts)}")
            for t in tools.tools:
                print(f"  tool: {t.name}")
            for r in resources.resources:
                print(f"  resource: {r.uri}")
            for p in prompts.prompts:
                print(f"  prompt: {p.name}")


if __name__ == "__main__":
    asyncio.run(main())
