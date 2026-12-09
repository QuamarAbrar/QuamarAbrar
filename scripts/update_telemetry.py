#!/usr/bin/env python3
"""Fetch live @QuamarAbrar telemetry from GitHub API and render dual-theme SVGs."""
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
        "bg": "#0C0D12",
        "surface": "#13151D",
        "ink": "#FAF8F5",
        "ink_muted": "#9A9AA6",
        "hairline": "#252836",
        "vermilion": "#FF4D2D",
        "champagne": "#D4AF37",
        "bar_muted": "#4A4E63",
    },
    "light": {
        "bg": "#F5F3EE",
        "surface": "#ECE8E0",
        "ink": "#1A1918",
        "ink_muted": "#66615A",
        "hairline": "#D3CEC4",
        "vermilion": "#D9381E",
        "champagne": "#B08922",
        "bar_muted": "#A9A398",
    },
}

FONT_MONO = "'JetBrains Mono', 'IBM Plex Mono', 'SFMono-Regular', ui-monospace, monospace"
FONT_SANS = "'Archivo Black', 'Syne', 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif"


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


def corner_brackets(x: int, y: int, w: int, h: int, color: str, size: int = 7) -> str:
    x2, y2 = x + w, y + h
    return (
        f'<path d="M{x},{y+size} V{y} H{x+size} '
        f'M{x2-size},{y} H{x2} V{y+size} '
        f'M{x},{y2-size} V{y2} H{x+size} '
        f'M{x2-size},{y2} H{x2} V{y2-size}" '
        f'fill="none" stroke="{color}" stroke-width="1.2"/>'
    )


def render_svg(t: dict[str, str], data: dict) -> str:
    top_langs = data["top_langs"]
    total = sum(c for _, c in top_langs) or 1
    bar_colors = [t["vermilion"], t["champagne"], t["bar_muted"]]
    bar_x = 840
    bar_w = 310
    segments = []
    cur_x = bar_x
    for idx, (_, cnt) in enumerate(top_langs):
        seg_w = max(8, round((cnt / total) * bar_w))
        if idx == len(top_langs) - 1:
            seg_w = max(8, (bar_x + bar_w) - cur_x)
        segments.append(
            f'<rect x="{cur_x}" y="114" width="{seg_w}" height="8" fill="{bar_colors[idx % len(bar_colors)]}"/>'
        )
        cur_x += seg_w

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 172" width="1200" height="172" role="img" aria-label="Live GitHub Telemetry for QuamarAbrar">
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}
    @media (prefers-reduced-motion: reduce) {{
      animate {{ display: none; }}
    }}
  </style>

  <rect width="1200" height="172" fill="{t['bg']}"/>
  <rect x="20" y="14" width="1160" height="144" fill="{t['surface']}" stroke="{t['hairline']}" stroke-width="1"/>
  {corner_brackets(20, 14, 1160, 144, t['champagne'], 10)}

  <!-- Header Strip -->
  <circle cx="48" cy="40" r="3.5" fill="{t['vermilion']}">
    <animate attributeName="opacity" values="1;0.3;1" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <text x="62" y="44" fill="{t['ink_muted']}" font-size="10.5" letter-spacing="1.5" class="mono">LIVE_TELEMETRY // GITHUB_API_SYNC</text>
  <text x="1150" y="44" text-anchor="end" fill="{t['ink_muted']}" font-size="10.5" class="mono">LAST_SYNC // {data['synced_utc']}</text>
  <line x1="36" y1="58" x2="1164" y2="58" stroke="{t['hairline']}" stroke-width="1"/>

  <!-- 4 Metric Cells -->
  <line x1="270" y1="58" x2="270" y2="158" stroke="{t['hairline']}" stroke-width="1"/>
  <line x1="520" y1="58" x2="520" y2="158" stroke="{t['hairline']}" stroke-width="1"/>
  <line x1="770" y1="58" x2="770" y2="158" stroke="{t['hairline']}" stroke-width="1"/>

  <text x="44" y="84" fill="{t['ink_muted']}" font-size="10" letter-spacing="1.4" class="mono">01 // PUBLIC_REPOS</text>
  <text x="44" y="128" fill="{t['ink']}" font-size="34" font-weight="900" class="sans">{data['public_repos']:02d}</text>

  <text x="294" y="84" fill="{t['ink_muted']}" font-size="10" letter-spacing="1.4" class="mono">02 // FOLLOWERS</text>
  <text x="294" y="128" fill="{t['ink']}" font-size="34" font-weight="900" class="sans">{data['followers']:02d}</text>

  <text x="544" y="84" fill="{t['ink_muted']}" font-size="10" letter-spacing="1.4" class="mono">03 // TOTAL_STARS</text>
  <text x="544" y="128" fill="{t['champagne']}" font-size="34" font-weight="900" class="sans">{data['stars']:02d}</text>

  <text x="840" y="84" fill="{t['ink_muted']}" font-size="10" letter-spacing="1.4" class="mono">04 // TOP_LANGUAGES</text>
  <text x="840" y="104" fill="{t['ink']}" font-size="11.5" class="mono">{data['lang_summary']}</text>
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
