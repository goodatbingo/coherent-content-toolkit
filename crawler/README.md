# SSO Crawler — Microsoft internal product style guide

A small Playwright-based crawler that mirrors the internal Microsoft style
guide at <https://learn.microsoft.com/en-us/product-style-guide-msft-internal/>
while keeping you signed in through Microsoft SSO.

The crawler uses a **persistent Chromium profile**: you sign in once through a
real browser window, the session sticks to disk, and subsequent runs reuse it.

## Setup

```bash
cd crawler
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

The crawler launches your **real installed Chrome** by default (Microsoft SSO
blocks Playwright's bundled "Chrome for Testing"), so you need Google Chrome
installed on the machine. If you don't have it:

- macOS: <https://www.google.com/chrome/> or `brew install --cask google-chrome`
- or pass `--channel msedge` to use Microsoft Edge instead
- or pass `--channel ''` to fall back to Playwright's bundled Chromium (may be blocked by SSO)

## 1. One-time login

```bash
python crawl.py --login
```

A Chromium window opens at the style guide's welcome page. Complete the
Microsoft SSO flow (including MFA). When the page renders, return to the
terminal and press **Enter**. The session is saved to `.browser-profile/`.

## 2. Crawl

```bash
python crawl.py                 # headful — recommended first run
python crawl.py --headless      # hide the browser once you've confirmed it works
```

Useful flags:

| Flag | Default | Purpose |
| --- | --- | --- |
| `--start URL` | welcome page | starting URL for the BFS |
| `--prefix URL` | style-guide root | stays inside this URL prefix |
| `--delay SECONDS` | `1.0` | wait between page loads (be polite) |
| `--max-pages N` | `2000` | stop after N new pages |
| `--headless` | off | run without a visible browser |
| `--channel NAME` | `chrome` | browser to launch (`chrome`, `msedge`, or `''` for bundled Chromium) |

The crawler is resumable — `output/visited.json` and `output/sitemap.json` are
updated after each page, so re-running skips what's already been fetched.

## Output layout

```
crawler/output/
  html/<path>.html   # extracted <main> content (raw HTML)
  md/<path>.md       # same content converted to Markdown, with source URL
  sitemap.json       # list of {url, title, path}
  visited.json       # resume marker
```

## Notes

- If you see `LOGIN REQUIRED — session has expired`, the saved session has
  lapsed. Re-run with `--login` to refresh it.
- The `.browser-profile/` directory contains your SSO cookies — it is
  `.gitignore`d and should never be committed.
- Default scope is strictly the style-guide URL prefix; external links are
  discarded.
