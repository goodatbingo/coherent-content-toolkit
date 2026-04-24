#!/usr/bin/env python3
"""Crawler for the Microsoft internal product style guide (SSO-protected).

Uses a persistent Chromium profile so that a manual SSO login (run once with
``--login``) is reused for subsequent crawls.

Typical usage:

    # One-time: opens a visible browser. Sign in with your Microsoft account.
    python crawler/crawl.py --login

    # Crawl (headful by default so MS anti-bot heuristics stay happy):
    python crawler/crawl.py

    # Once you've confirmed it works, run it hidden:
    python crawler/crawl.py --headless

Output lands in ``crawler/output/`` with parallel ``html/`` and ``md/`` trees
plus a ``sitemap.json`` index and a ``visited.json`` resume file.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path
from urllib.parse import urldefrag, urljoin, urlparse

from markdownify import markdownify as html_to_md
from playwright.sync_api import TimeoutError as PlaywrightTimeout
from playwright.sync_api import sync_playwright

DEFAULT_START = "https://learn.microsoft.com/en-us/product-style-guide-msft-internal/welcome/"
DEFAULT_PREFIX = "https://learn.microsoft.com/en-us/product-style-guide-msft-internal/"

HERE = Path(__file__).resolve().parent
USER_DATA_DIR = HERE / ".browser-profile"
OUTPUT_DIR = HERE / "output"

SKIP_EXTENSIONS = {
    ".pdf", ".png", ".jpg", ".jpeg", ".gif", ".svg", ".ico", ".webp",
    ".zip", ".tar", ".gz", ".docx", ".xlsx", ".pptx", ".mp4", ".mp3",
}

# Microsoft's SSO detects Playwright's bundled Chromium ("Chrome for Testing")
# and refuses to load the sign-in form. These options launch the real installed
# Chrome and scrub the most obvious automation markers.
STEALTH_ARGS = [
    "--disable-blink-features=AutomationControlled",
    "--disable-features=IsolateOrigins,site-per-process",
]
STEALTH_IGNORE_DEFAULT_ARGS = ["--enable-automation"]
STEALTH_INIT_SCRIPT = """
Object.defineProperty(navigator, 'webdriver', {get: () => undefined});
"""


def launch_context(p, *, headless: bool, channel: str | None):
    kwargs = dict(
        user_data_dir=str(USER_DATA_DIR),
        headless=headless,
        viewport={"width": 1280, "height": 900},
        args=STEALTH_ARGS,
        ignore_default_args=STEALTH_IGNORE_DEFAULT_ARGS,
    )
    if channel:
        kwargs["channel"] = channel
    ctx = p.chromium.launch_persistent_context(**kwargs)
    ctx.add_init_script(STEALTH_INIT_SCRIPT)
    return ctx


def normalize(url: str) -> str:
    url, _ = urldefrag(url)
    return url.rstrip("/")


def in_scope(url: str, prefix: str) -> bool:
    if not url.startswith(prefix):
        return False
    ext = Path(urlparse(url).path).suffix.lower()
    return ext not in SKIP_EXTENSIONS


def url_to_relpath(url: str, prefix: str) -> Path:
    rel = url[len(prefix):].strip("/") or "_index"
    rel = re.sub(r"[^a-zA-Z0-9/_\-.]", "_", rel)
    return Path(rel)


def extract_main_html(page) -> str:
    for selector in ["main", "[role=main]", "article", "body"]:
        try:
            el = page.query_selector(selector)
            if el:
                html = el.inner_html()
                if html and html.strip():
                    return html
        except Exception:
            continue
    return page.content()


def run_login(start_url: str, channel: str | None) -> None:
    USER_DATA_DIR.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        ctx = launch_context(p, headless=False, channel=channel)
        page = ctx.new_page()
        page.goto(start_url)
        print()
        print("A browser window is open. Complete the Microsoft SSO sign-in.")
        print("Wait until the style guide page renders, then return here and press ENTER.")
        try:
            input()
        except EOFError:
            pass
        ctx.close()
    print(f"Session saved to {USER_DATA_DIR}")


def run_crawl(
    start_url: str,
    prefix: str,
    delay: float,
    max_pages: int,
    headless: bool,
    channel: str | None,
) -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    html_dir = OUTPUT_DIR / "html"
    md_dir = OUTPUT_DIR / "md"
    visited_path = OUTPUT_DIR / "visited.json"
    sitemap_path = OUTPUT_DIR / "sitemap.json"

    visited: set[str] = set()
    if visited_path.exists():
        try:
            visited = set(json.loads(visited_path.read_text()))
        except Exception:
            visited = set()

    sitemap: list[dict] = []
    if sitemap_path.exists():
        try:
            sitemap = json.loads(sitemap_path.read_text())
        except Exception:
            sitemap = []

    queue: list[str] = [normalize(start_url)]
    seen_in_queue: set[str] = set(queue)

    with sync_playwright() as p:
        ctx = launch_context(p, headless=headless, channel=channel)
        page = ctx.new_page()

        saved = 0
        while queue and saved < max_pages:
            url = queue.pop(0)
            if url in visited:
                continue

            try:
                page.goto(url, wait_until="domcontentloaded", timeout=30000)
            except PlaywrightTimeout:
                print(f"  TIMEOUT     {url}")
                visited.add(url)
                continue
            except Exception as e:
                print(f"  ERROR       {url}: {e}")
                visited.add(url)
                continue

            try:
                page.wait_for_load_state("networkidle", timeout=8000)
            except PlaywrightTimeout:
                pass  # MS Learn analytics keeps network busy; content is already there

            final_url = normalize(page.url)
            visited.add(url)
            visited.add(final_url)

            if not in_scope(final_url, prefix):
                print(f"  OUT-OF-SCOPE {final_url}")
                continue

            if "sign in" in (page.title() or "").lower() or "login.microsoftonline" in final_url:
                print("  LOGIN REQUIRED — session has expired. Re-run with --login.")
                break

            title = (page.title() or "").strip()
            body_html = extract_main_html(page)
            try:
                markdown = html_to_md(body_html, heading_style="ATX")
            except Exception as e:
                markdown = f"<!-- markdown conversion failed: {e} -->"

            rel = url_to_relpath(final_url, prefix)
            html_path = (html_dir / rel).with_suffix(".html")
            md_path = (md_dir / rel).with_suffix(".md")
            html_path.parent.mkdir(parents=True, exist_ok=True)
            md_path.parent.mkdir(parents=True, exist_ok=True)
            html_path.write_text(body_html, encoding="utf-8")
            md_path.write_text(
                f"# {title}\n\n> Source: {final_url}\n\n{markdown}\n",
                encoding="utf-8",
            )

            hrefs = page.eval_on_selector_all(
                "a[href]", "els => els.map(e => e.getAttribute('href'))"
            )
            for href in hrefs:
                if not href or href.startswith(("mailto:", "tel:", "javascript:")):
                    continue
                absolute = normalize(urljoin(final_url, href))
                if (
                    in_scope(absolute, prefix)
                    and absolute not in visited
                    and absolute not in seen_in_queue
                ):
                    queue.append(absolute)
                    seen_in_queue.add(absolute)

            sitemap.append({"url": final_url, "title": title, "path": str(rel)})
            saved += 1
            print(f"  OK [{saved:4d}] {final_url}")

            visited_path.write_text(json.dumps(sorted(visited), indent=2))
            sitemap_path.write_text(json.dumps(sitemap, indent=2))

            time.sleep(delay)

        ctx.close()

    print(f"\nFinished. {saved} new pages saved (sitemap total: {len(sitemap)}).")
    print(f"Output: {OUTPUT_DIR}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--login", action="store_true", help="open a browser for a one-time manual SSO login")
    ap.add_argument("--start", default=DEFAULT_START, help="starting URL")
    ap.add_argument("--prefix", default=DEFAULT_PREFIX, help="only crawl URLs beginning with this prefix")
    ap.add_argument("--delay", type=float, default=1.0, help="seconds to wait between requests")
    ap.add_argument("--max-pages", type=int, default=2000, help="stop after this many new pages")
    ap.add_argument("--headless", action="store_true", help="run browser headless during crawl (after login)")
    ap.add_argument(
        "--channel",
        default="chrome",
        help=(
            "browser channel: 'chrome' (real Chrome, default — needed for MS SSO), "
            "'msedge', or '' to use Playwright's bundled Chromium"
        ),
    )
    args = ap.parse_args()
    channel = args.channel or None

    if args.login:
        run_login(args.start, channel=channel)
        return

    if not USER_DATA_DIR.exists():
        print("No saved browser profile. Run with --login first.", file=sys.stderr)
        sys.exit(1)

    run_crawl(
        start_url=args.start,
        prefix=args.prefix,
        delay=args.delay,
        max_pages=args.max_pages,
        headless=args.headless,
        channel=channel,
    )


if __name__ == "__main__":
    main()
