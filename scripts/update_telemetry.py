#!/usr/bin/env python3
"""Fetch live @QuamarAbrar telemetry from GitHub API and render unboxed editorial SVGs."""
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
        "bg": "#0D0D12",
        "ink": "#FAF8F5",
        "ink_muted": "#9A9AA6",
        "hairline": "#25242E",
        "accent": "#C9A84C",
        "secondary": "#E07A5F",
        "bar_muted": "#454354",
    },
    "light": {
        "bg": "#EAE6DF",
        "ink": "#1C1B1A",
        "ink_muted": "#6F6A63",
        "hairline": "#D0C9BE",
        "accent": "#A84B2B",
        "secondary": "#8C6D23",
        "bar_muted": "#B8B1A6",
    },
}

FONT_MONO = "'IBM Plex Mono', 'JetBrains Mono', ui-monospace, monospace"
FONT_SERIF = "'Instrument Serif', 'Cormorant Garamond', Georgia, serif"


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


def render_svg(mode: str, t: dict[str, str], data: dict) -> str:
    top_langs = data["top_langs"]
    total = sum(c for _, c in top_langs) or 1
    bar_colors = [t["accent"], t["secondary"], t["bar_muted"]]
    bar_x = 760
    bar_w = 380
    segments = []
    cur_x = bar_x
    for idx, (_, cnt) in enumerate(top_langs):
        seg_w = max(8, round((cnt / total) * bar_w))
        if idx == len(top_langs) - 1:
            seg_w = max(8, (bar_x + bar_w) - cur_x)
        segments.append(
            f'<rect x="{cur_x}" y="106" width="{seg_w}" height="3" fill="{bar_colors[idx % len(bar_colors)]}"/>'
        )
        cur_x += seg_w

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 156" width="1200" height="156" role="img" aria-label="Live GitHub Telemetry for QuamarAbrar">
  <style>
    .serif {{ font-family: {FONT_SERIF}; font-variant-numeric: tabular-nums; }}
    .mono {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}
    @media (prefers-reduced-motion: reduce) {{
      animate {{ display: none; }}
    }}
  </style>

  <defs>
    <filter id="grain-tel-{mode}" x="0%" y="0%" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="3" stitchTiles="stitch"/>
      <feColorMatrix type="saturate" values="0"/>
    </filter>
  </defs>

  <rect width="1200" height="156" fill="{t['bg']}"/>
  <rect width="1200" height="156" filter="url(#grain-tel-{mode})" opacity="0.035"/>

  <text x="60" y="34" fill="{t['ink_muted']}" font-size="11" letter-spacing="1.6" class="mono">GITHUB TELEMETRY · SYNCED {data['synced_utc']}</text>
  <circle cx="1136" cy="30" r="3" fill="{t['accent']}">
    <animate attributeName="opacity" values="1;0.3;1" dur="2.8s" repeatCount="indefinite"/>
  </circle>

  <text x="60" y="68" fill="{t['ink_muted']}" font-size="11" class="mono">Repositories</text>
  <text x="60" y="114" fill="{t['ink']}" font-size="44" font-style="italic" class="serif">{data['public_repos']:02d}</text>

  <text x="270" y="68" fill="{t['ink_muted']}" font-size="11" class="mono">Followers</text>
  <text x="270" y="114" fill="{t['ink']}" font-size="44" font-style="italic" class="serif">{data['followers']:02d}</text>

  <text x="480" y="68" fill="{t['ink_muted']}" font-size="11" class="mono">Stars</text>
  <text x="480" y="114" fill="{t['accent']}" font-size="44" font-style="italic" class="serif">{data['stars']:02d}</text>

  <text x="760" y="68" fill="{t['ink_muted']}" font-size="11" class="mono">Primary Languages</text>
  <text x="760" y="92" fill="{t['ink']}" font-size="13" class="mono">{data['lang_summary']}</text>
  {''.join(segments)}

  <line x1="60" y1="140" x2="1140" y2="140" stroke="{t['hairline']}" stroke-width="1"/>
</svg>'''


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    data = fetch_telemetry()
    for mode, theme in THEMES.items():
        (ASSETS_DIR / f"telemetry-{mode}.svg").write_text(render_svg(mode, theme, data), encoding="utf-8")
    print(f"Telemetry SVGs updated: repos={data['public_repos']} followers={data['followers']} stars={data['stars']}")


if __name__ == "__main__":
    main()
