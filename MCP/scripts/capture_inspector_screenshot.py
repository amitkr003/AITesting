"""Capture MCP Inspector UI with tools/resources/prompts listed."""

import re
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

DOCS = Path(__file__).resolve().parents[1] / "docs"
MCP_URL = "http://127.0.0.1:8765/mcp"


def _inspector_url() -> str:
    return sys.argv[1] if len(sys.argv) > 1 else "http://localhost:6274"


def _connect(page) -> None:
    page.get_by_role("combobox").first.click()
    time.sleep(0.5)
    page.get_by_role("option", name="Streamable HTTP").click()
    time.sleep(1)
    page.get_by_placeholder("URL", exact=False).first.fill(MCP_URL)
    page.get_by_role("button", name="Connect").click()
    page.wait_for_selector("text=Connected", timeout=90_000)
    time.sleep(5)


def _tab(page, name: str) -> None:
    page.locator("button", has_text=re.compile(rf"^{re.escape(name)}$")).first.click()
    time.sleep(1.5)


def main() -> None:
    DOCS.mkdir(parents=True, exist_ok=True)
    url = _inspector_url()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1440, "height": 1000})
        page.goto(url, wait_until="networkidle", timeout=120_000)
        time.sleep(2)
        _connect(page)

        _tab(page, "Tools")
        page.get_by_role("button", name="List Tools").click()
        time.sleep(5)
        page.screenshot(path=str(DOCS / "inspector-tools.png"), full_page=True)

        _tab(page, "Resources")
        page.get_by_role("button", name="List Resources").click()
        time.sleep(4)
        page.screenshot(path=str(DOCS / "inspector-resources.png"), full_page=True)

        _tab(page, "Prompts")
        page.get_by_role("button", name="List Prompts").click()
        time.sleep(4)
        page.screenshot(path=str(DOCS / "inspector-prompts.png"), full_page=True)

        page.screenshot(path=str(DOCS / "mcp-inspector-screenshot.png"), full_page=True)
        browser.close()

    print(f"Screenshots saved under: {DOCS}")


if __name__ == "__main__":
    main()
