# TheTestingAcademy MCP Server

**Company:** TheTestingAcademy  
**Stack:** [FastMCP](https://gofastmcp.com/) (VIBE coding — build MCP servers in Python with decorators)

## What's included

| Type | Count | Details |
|------|-------|---------|
| **Tools** | 23 | Dummy Playwright-style `browser_*` tools — each `print()`s and returns `"Ok started"` |
| **Resources** | 3 | `resource://thetestingacademy/*` |
| **Data** | 2 | `data://thetestingacademy/*` |
| **Prompts** | 5 | Test authoring & planning templates |

## Setup

```powershell
cd "c:\Users\Amit Kumar Das\AITesting\MCP"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run the server (stdio)

```powershell
python thetestingacademy_mcp\server.py
```

## MCP Inspector

**Recommended (Windows):** use HTTP transport to avoid path/backslash issues.

**Terminal 1 — MCP server:**
```powershell
.\.venv\Scripts\python thetestingacademy_mcp\run_http.py
```

**Terminal 2 — Inspector:**
```powershell
$env:HOST="0.0.0.0"
$env:DANGEROUSLY_OMIT_AUTH="true"
npx @modelcontextprotocol/inspector
```

> If you see **"Error Connecting to MCP Inspector Proxy"**, the proxy is likely bound to IPv6 only. Setting `HOST=0.0.0.0` fixes it on Windows.

In Inspector UI:
1. Transport Type → **Streamable HTTP**
2. URL → `http://127.0.0.1:8765/mcp`
3. Click **Connect**
4. Open **Tools** → **List Tools** (23 tools)
5. Open **Resources** → **List Resources** (3 resources + 2 data)
6. Open **Prompts** → **List Prompts** (5 prompts)

Or run: `.\scripts\run_inspector.ps1`

Screenshots: `docs/inspector-tools.png`, `docs/inspector-resources.png`, `docs/inspector-prompts.png`

## Cursor config

Already wired in `.cursor/mcp.json` as `thetestingacademy`.

## VIBE coding prompt (for AI)

> Create a FastMCP server for **TheTestingAcademy** with 20+ dummy Playwright tools named `browser_*`. Each tool should `print()` the action and return `"Ok started"`. Add 3 `resource://` resources, 2 `data://` data resources, and 5 `@mcp.prompt` templates for Playwright testing.
