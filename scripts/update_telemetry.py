#!/usr/bin/env python3
"""Fetch live @QuamarAbrar telemetry from GitHub API and render Midnight Luxe / Atelier SVGs."""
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
        "card": "#14141C",
        "ink": "#FAF8F5",
        "ink_muted": "#9A9AA6",
        "border": "#2A2834",
        "accent": "#C9A84C",
        "secondary": "#E07A5F",
        "bar_muted": "#454354",
    },
    "light": {
        "card": "#F4F1EB",
        "ink": "#1C1B1A",
        "ink_muted": "#6F6A63",
        "border": "#D6D0C6",
        "accent": "#A84B2B",
        "secondary": "#9E7B2F",
        "bar_muted": "#B8B1A6",
    },
}

FONT_MONO = "'IBM Plex Mono', 'JetBrains Mono', ui-monospace, monospace"
FONT_SANS = "'Plus Jakarta Sans', 'Manrope', 'Neue Haas Grotesk', system-ui, -apple-system, sans-serif"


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
    total_stars = 0
    for r in repos:
        if not r.get("fork"):
            total_stars += r.get("stargazers_count", 0)
            lang = r.get("language")
            if lang:
                lang_counts[lang] += 1

    top_langs = lang_counts.most_common(3)
    if not top_langs:
        top_langs = [("TypeScript", 1)]
    total_lang_repos = sum(c for _, c in top_langs)
    lang_summary = " · ".join(
        f"{name} {round((cnt / total_lang_repos) * 100)}%" for name, cnt in top_langs
    )
    return {
        "public_repos": user.get("public_repos", 0),
        "followers": user.get("followers", 0),
        "stars": total_stars,
        "top_langs": top_langs,
        "lang_summary": lang_summary,
        "synced_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
    }


def render_svg(t: dict[str, str], data: dict) -> str:
    top_langs = data["top_langs"]
    total = sum(c for _, c in top_langs) or 1
    bar_colors = [t["accent"], t["secondary"], t["bar_muted"]]
    bar_x = 830
    bar_w = 330
    segments = []
    cur_x = bar_x
    for idx, (_, cnt) in enumerate(top_langs):
        seg_w = max(8, round((cnt / total) * bar_w))
        if idx == len(top_langs) - 1:
            seg_w = max(8, (bar_x + bar_w) - cur_x)
        segments.append(
            f'<rect x="{cur_x}" y="114" width="{seg_w}" height="7" rx="3.5" fill="{bar_colors[idx % len(bar_colors)]}"/>'
        )
        cur_x += seg_w

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 164" width="1200" height="164" role="img" aria-label="Live GitHub Telemetry for QuamarAbrar">
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}
    @media (prefers-reduced-motion: reduce) {{
      animate {{ display: none; }}
    }}
  </style>

  <rect width="1200" height="164" rx="18" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>

  <!-- Header Strip -->
  <circle cx="36" cy="34" r="3.5" fill="{t['accent']}">
    <animate attributeName="opacity" values="1;0.35;1" dur="2.6s" repeatCount="indefinite"/>
  </circle>
  <text x="50" y="38" fill="{t['ink_muted']}" font-size="10.5" letter-spacing="1.6" class="mono">LIVE TELEMETRY · GITHUB</text>
  <text x="1164" y="38" text-anchor="end" fill="{t['ink_muted']}" font-size="10.5" class="mono">Synced {data['synced_utc']}</text>
  <line x1="28" y1="54" x2="1172" y2="54" stroke="{t['border']}" stroke-width="1"/>

  <!-- 4 Metric Columns -->
  <line x1="260" y1="68" x2="260" y2="142" stroke="{t['border']}" stroke-width="1"/>
  <line x1="510" y1="68" x2="510" y2="142" stroke="{t['border']}" stroke-width="1"/>
  <line x1="760" y1="68" x2="760" y2="142" stroke="{t['border']}" stroke-width="1"/>

  <text x="34" y="82" fill="{t['ink_muted']}" font-size="10.5" letter-spacing="1.2" class="mono">PUBLIC REPOS</text>
  <text x="34" y="126" fill="{t['ink']}" font-size="34" font-weight="800" class="sans">{data['public_repos']:02d}</text>

  <text x="294" y="82" fill="{t['ink_muted']}" font-size="10.5" letter-spacing="1.2" class="mono">FOLLOWERS</text>
  <text x="294" y="126" fill="{t['ink']}" font-size="34" font-weight="800" class="sans">{data['followers']:02d}</text>

  <text x="544" y="82" fill="{t['ink_muted']}" font-size="10.5" letter-spacing="1.2" class="mono">TOTAL STARS</text>
  <text x="544" y="126" fill="{t['accent']}" font-size="34" font-weight="800" class="sans">{data['stars']:02d}</text>

  <text x="830" y="82" fill="{t['ink_muted']}" font-size="10.5" letter-spacing="1.2" class="mono">TOP LANGUAGES</text>
  <text x="830" y="103" fill="{t['ink']}" font-size="12" class="mono">{data['lang_summary']}</text>
  {''.join(segments)}
</svg>'''


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    data = fetch_telemetry()
    for mode, theme in THEMES.items():
        (ASSETS_DIR / f"telemetry-{mode}.svg").write_text(render_svg(theme, data), encoding="utf-8")
    print(f"Telemetry SVGs updated: repos={data['public_repos']} followers={data['followers']} stars={data['stars']}")


if __name__ == "__main__":
    main()
