#!/usr/bin/env python3
"""Fetch live @QuamarAbrar telemetry from GitHub API and render minimalist 1200x76 SVGs."""
import json
import os
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

USERNAME = "QuamarAbrar"
ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "dark": {
        "bg": "#0E0F12",
        "ink": "#F2F0EB",
        "muted": "#8A8D96",
        "hairline": "#1F2128",
        "accent": "#C5A86F",
    },
    "light": {
        "bg": "#F7F6F2",
        "ink": "#181817",
        "muted": "#6E6B64",
        "hairline": "#E2DFD7",
        "accent": "#8C734B",
    },
}

FONT_MONO = "ui-monospace, 'SFMono-Regular', 'JetBrains Mono', Menlo, monospace"


def api_get(url: str) -> object:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "QuamarAbrar-Telemetry-Sync",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_telemetry() -> dict:
    user = api_get(f"https://api.github.com/users/{USERNAME}")
    repos = api_get(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=updated")
    lang_counts = Counter()
    for r in repos:
        if not r.get("fork"):
            lang = r.get("language")
            if lang:
                lang_counts[lang] += 1

    top_langs = lang_counts.most_common(3)
    if not top_langs:
        top_langs = [("TypeScript", 1)]
    lang_summary = " · ".join(name for name, _ in top_langs)
    return {
        "public_repos": user.get("public_repos", 0),
        "followers": user.get("followers", 0),
        "lang_summary": lang_summary,
        "synced_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
    }


def render_svg(t: dict[str, str], data: dict) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 76" width="1200" height="76" role="img" aria-label="Live GitHub Telemetry for QuamarAbrar">
  <style>
    .mono {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}
  </style>

  <rect width="1200" height="76" fill="{t['bg']}"/>
  <line x1="48" y1="8" x2="1152" y2="8" stroke="{t['hairline']}" stroke-width="1"/>

  <text x="48" y="46" fill="{t['muted']}" font-size="11.5" letter-spacing="1.2" class="mono">PUBLIC REPOSITORIES <tspan fill="{t['ink']}">{data['public_repos']:02d}</tspan></text>
  <text x="292" y="46" fill="{t['muted']}" font-size="11.5" letter-spacing="1.2" class="mono">FOLLOWERS <tspan fill="{t['ink']}">{data['followers']:02d}</tspan></text>
  <text x="464" y="46" fill="{t['muted']}" font-size="11.5" letter-spacing="1.2" class="mono">PRIMARY LANGUAGES <tspan fill="{t['ink']}">{data['lang_summary']}</tspan></text>
  <text x="1152" y="46" text-anchor="end" fill="{t['muted']}" font-size="11.5" letter-spacing="1.2" class="mono">LAST SYNC <tspan fill="{t['accent']}">{data['synced_utc']}</tspan></text>

  <line x1="48" y1="68" x2="1152" y2="68" stroke="{t['hairline']}" stroke-width="1"/>
</svg>'''


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    data = fetch_telemetry()
    for mode, theme in THEMES.items():
        (ASSETS_DIR / f"telemetry-{mode}.svg").write_text(render_svg(theme, data), encoding="utf-8")
    print(f"Minimalist telemetry SVGs updated: repos={data['public_repos']} followers={data['followers']}")


if __name__ == "__main__":
    main()
