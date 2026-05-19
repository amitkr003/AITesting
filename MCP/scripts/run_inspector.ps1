# Start TheTestingAcademy MCP (HTTP) + MCP Inspector
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
Set-Location $Root

$env:HOST = "0.0.0.0"  # Fix: proxy must listen on IPv4 (127.0.0.1), not only [::1]
$env:DANGEROUSLY_OMIT_AUTH = "true"
$env:MCP_AUTO_OPEN_ENABLED = "false"

Write-Host "Starting HTTP MCP server on http://127.0.0.1:8765/mcp ..."
Start-Process -FilePath "$Root\.venv\Scripts\python.exe" -ArgumentList "thetestingacademy_mcp\run_http.py" -WindowStyle Minimized

Start-Sleep -Seconds 4
Write-Host "Starting MCP Inspector at http://localhost:6274"
Write-Host "In Inspector: Transport = Streamable HTTP, URL = http://127.0.0.1:8765/mcp, then Connect"
npx -y @modelcontextprotocol/inspector
