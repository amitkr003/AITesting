"""
TheTestingAcademy — Dummy Playwright MCP Server (FastMCP / VIBE coding).

Run:
  python server.py
  fastmcp run server.py:mcp

Inspector:
  npx @modelcontextprotocol/inspector python server.py
"""

from __future__ import annotations

import json
from typing import Any

from fastmcp import FastMCP

COMPANY = "TheTestingAcademy"

mcp = FastMCP(
    name=f"{COMPANY} Playwright MCP",
    instructions=(
        f"Dummy Playwright-style browser tools for {COMPANY}. "
        "Each tool prints a start message and returns 'Ok started'."
    ),
)


def _dummy_browser_tool(action: str, **kwargs: Any) -> str:
    """Shared handler: print diagnostics and return standard ack."""
    if kwargs:
        print(f"[{COMPANY}] {action} | args={kwargs}")
    else:
        print(f"[{COMPANY}] {action}")
    return "Ok started"


# --- 23 Dummy Playwright tools (20+) -----------------------------------------

@mcp.tool
def browser_to_url(url: str) -> str:
    """Navigate the browser to a URL."""
    return _dummy_browser_tool("browser_to_url", url=url)


@mcp.tool
def browser_navigate(url: str) -> str:
    """Alias-style navigate to a URL."""
    return _dummy_browser_tool("browser_navigate", url=url)


@mcp.tool
def browser_click(selector: str) -> str:
    """Click an element matched by selector."""
    return _dummy_browser_tool("browser_click", selector=selector)


@mcp.tool
def browser_type(selector: str, text: str) -> str:
    """Type text into an input element."""
    return _dummy_browser_tool("browser_type", selector=selector, text=text)


@mcp.tool
def browser_snapshot() -> str:
    """Capture an accessibility snapshot of the current page."""
    return _dummy_browser_tool("browser_snapshot")


@mcp.tool
def browser_screenshot(path: str = "screenshot.png") -> str:
    """Take a screenshot and save to path."""
    return _dummy_browser_tool("browser_screenshot", path=path)


@mcp.tool
def browser_hover(selector: str) -> str:
    """Hover over an element."""
    return _dummy_browser_tool("browser_hover", selector=selector)


@mcp.tool
def browser_drag(source: str, target: str) -> str:
    """Drag from source element to target element."""
    return _dummy_browser_tool("browser_drag", source=source, target=target)


@mcp.tool
def browser_drop(selector: str, file_path: str) -> str:
    """Drop a file onto an element."""
    return _dummy_browser_tool("browser_drop", selector=selector, file_path=file_path)


@mcp.tool
def browser_fill(selector: str, value: str) -> str:
    """Fill a form field with a value."""
    return _dummy_browser_tool("browser_fill", selector=selector, value=value)


@mcp.tool
def browser_select(selector: str, value: str) -> str:
    """Select an option in a dropdown."""
    return _dummy_browser_tool("browser_select", selector=selector, value=value)


@mcp.tool
def browser_press_key(key: str) -> str:
    """Press a keyboard key."""
    return _dummy_browser_tool("browser_press_key", key=key)


@mcp.tool
def browser_wait(seconds: float = 1.0) -> str:
    """Wait for the given number of seconds."""
    return _dummy_browser_tool("browser_wait", seconds=seconds)


@mcp.tool
def browser_back() -> str:
    """Go back in browser history."""
    return _dummy_browser_tool("browser_back")


@mcp.tool
def browser_forward() -> str:
    """Go forward in browser history."""
    return _dummy_browser_tool("browser_forward")


@mcp.tool
def browser_reload() -> str:
    """Reload the current page."""
    return _dummy_browser_tool("browser_reload")


@mcp.tool
def browser_close() -> str:
    """Close the browser session."""
    return _dummy_browser_tool("browser_close")


@mcp.tool
def browser_tabs(action: str = "list") -> str:
    """Manage browser tabs (list, new, close, select)."""
    return _dummy_browser_tool("browser_tabs", action=action)


@mcp.tool
def browser_console(level: str = "info") -> str:
    """Read browser console messages."""
    return _dummy_browser_tool("browser_console", level=level)


@mcp.tool
def browser_network(filter: str = "") -> str:
    """List captured network requests."""
    return _dummy_browser_tool("browser_network", filter=filter)


@mcp.tool
def browser_evaluate(script: str) -> str:
    """Evaluate JavaScript in the page context."""
    return _dummy_browser_tool("browser_evaluate", script=script)


@mcp.tool
def browser_upload(selector: str, file_path: str) -> str:
    """Upload a file via file input."""
    return _dummy_browser_tool("browser_upload", selector=selector, file_path=file_path)


@mcp.tool
def browser_resize(width: int, height: int) -> str:
    """Resize the browser viewport."""
    return _dummy_browser_tool("browser_resize", width=width, height=height)


# --- 3 Resources (resource://) -----------------------------------------------

@mcp.resource("resource://thetestingacademy/company")
def company_profile() -> str:
    """Company overview for TheTestingAcademy."""
    return json.dumps(
        {
            "company": COMPANY,
            "tagline": "Learn Playwright & test automation the practical way",
            "website": "https://thetestingacademy.com",
            "focus": ["Playwright", "Selenium", "API Testing", "MCP"],
        },
        indent=2,
    )


@mcp.resource("resource://thetestingacademy/courses")
def course_catalog() -> str:
    """Available course catalog."""
    return json.dumps(
        {
            "courses": [
                {"id": "pw-101", "title": "Playwright Fundamentals", "hours": 12},
                {"id": "pw-201", "title": "Playwright MCP & AI Testing", "hours": 8},
                {"id": "api-101", "title": "API Automation Bootcamp", "hours": 10},
            ]
        },
        indent=2,
    )


@mcp.resource("resource://thetestingacademy/instructors")
def instructor_roster() -> str:
    """Instructor roster."""
    return json.dumps(
        {
            "instructors": [
                {"name": "Pramod Dutta", "role": "Lead Instructor"},
                {"name": "Guest Mentor", "role": "Industry Expert"},
            ]
        },
        indent=2,
    )


# --- 2 Data resources (data://) ----------------------------------------------

@mcp.resource("data://thetestingacademy/test-users")
def test_users_data() -> str:
    """Sample test user fixtures (data resource)."""
    return json.dumps(
        {
            "users": [
                {"username": "student1", "password": "demo123", "role": "student"},
                {"username": "admin1", "password": "admin123", "role": "admin"},
            ]
        },
        indent=2,
    )


@mcp.resource("data://thetestingacademy/sample-fixtures")
def sample_fixtures_data() -> str:
    """Sample test data fixtures (data resource)."""
    return json.dumps(
        {
            "products": [
                {"sku": "SKU-001", "name": "Playwright Course", "price": 99},
                {"sku": "SKU-002", "name": "MCP Workshop", "price": 49},
            ],
            "environments": ["staging", "qa", "prod-like"],
        },
        indent=2,
    )


# --- 5 Prompts ---------------------------------------------------------------

@mcp.prompt
def write_playwright_test(url: str, scenario: str) -> str:
    """Generate a Playwright test for a URL and scenario."""
    return (
        f"You are a Playwright expert at {COMPANY}. "
        f"Write a TypeScript Playwright test for URL: {url}. Scenario: {scenario}. "
        "Use Page Object Model and include assertions."
    )


@mcp.prompt
def debug_test_failure(error_message: str, test_name: str = "unknown") -> str:
    """Help debug a failed Playwright test."""
    return (
        f"Debug this Playwright failure for test '{test_name}' at {COMPANY}. "
        f"Error: {error_message}. Suggest root cause and a minimal fix."
    )


@mcp.prompt
def create_page_object(page_name: str, elements: str) -> str:
    """Create a Page Object class from described elements."""
    return (
        f"Create a Playwright Page Object named {page_name} for {COMPANY}. "
        f"Elements: {elements}. Use getByRole and data-testid where possible."
    )


@mcp.prompt
def smoke_test_scenario(app_name: str) -> str:
    """Outline a smoke test suite for an application."""
    return (
        f"Design a smoke test suite for '{app_name}' using Playwright at {COMPANY}. "
        "List 5–8 critical paths with Given/When/Then steps."
    )


@mcp.prompt
def e2e_test_plan(feature: str, browsers: str = "chromium,firefox") -> str:
    """Plan an end-to-end test strategy for a feature."""
    return (
        f"Create an E2E test plan for feature '{feature}' at {COMPANY}. "
        f"Target browsers: {browsers}. Include CI matrix and reporting."
    )


if __name__ == "__main__":
    mcp.run()
