#!/usr/bin/env python3
"""Syncs live GitHub telemetry into kinetic 90s Analog CRT SVG strips."""
import json
import os
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

USERNAME = os.getenv("GITHUB_USERNAME", "QuamarAbrar")
TOKEN = os.getenv("GITHUB_TOKEN", "")


def fetch_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "QuamarAbrar-Analog-Telemetry"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def render_telemetry(mode: str, repos_count: int, followers: int, top_langs: list[str], updated_at: str) -> str:
    if mode == "dark":
        wall, bezel, border, screen, ink, muted, accent = "#191F28", "#CFC8B8", "#9B9384", "#ECE8DF", "#18181A", "#5A5852", "#D9482B"
    else:
        wall, bezel, border, screen, ink, muted, accent = "#DCE1E8", "#DDD7C8", "#A79F90", "#F2EFE8", "#18181A", "#5A5852", "#D9482B"

    lang_str = " · ".join(top_langs) if top_langs else "TypeScript · Python"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 104" width="1200" height="104" role="img" aria-label="GitHub Telemetry">
  <style><![CDATA[
    .mono {{ font-family: ui-monospace, 'SFMono-Regular', 'JetBrains Mono', Menlo, monospace; font-variant-numeric: tabular-nums; }}
    @media (prefers-reduced-motion: reduce) {{ animate {{ display: none; }} }}
  ]]></style>
  <rect width="1200" height="104" rx="12" fill="{wall}"/>
  <rect x="24" y="12" width="1152" height="80" rx="6" fill="{bezel}" stroke="{border}" stroke-width="2"/>
  <rect x="34" y="20" width="1132" height="64" rx="4" fill="{screen}" stroke="{border}" stroke-width="1"/>

  <!-- Sweeping Sync Scanner Line -->
  <line x1="34" y1="22" x2="180" y2="22" stroke="{accent}" stroke-width="2">
    <animate attributeName="x1" values="34;1020;34" dur="6s" repeatCount="indefinite"/>
    <animate attributeName="x2" values="180;1166;180" dur="6s" repeatCount="indefinite"/>
  </line>

  <text x="58" y="44" class="mono" font-size="10" fill="{muted}" letter-spacing="1.4">REPOSITORIES</text>
  <text x="58" y="68" class="mono" font-weight="700" font-size="16" fill="{ink}">{repos_count:02d}</text>

  <text x="260" y="44" class="mono" font-size="10" fill="{muted}" letter-spacing="1.4">FOLLOWERS</text>
  <text x="260" y="68" class="mono" font-weight="700" font-size="16" fill="{ink}">{followers:02d}</text>

  <text x="450" y="44" class="mono" font-size="10" fill="{muted}" letter-spacing="1.4">PRIMARY STACK</text>
  <text x="450" y="68" class="mono" font-weight="700" font-size="14" fill="{accent}">{lang_str}</text>

  <circle cx="1056" cy="40" r="3" fill="{accent}">
    <animate attributeName="opacity" values="1;0.25;1" dur="1.8s" repeatCount="indefinite"/>
  </circle>
  <text x="1142" y="44" text-anchor="end" class="mono" font-size="10" fill="{muted}" letter-spacing="1.4">SYNCED UTC</text>
  <text x="1142" y="68" text-anchor="end" class="mono" font-size="13" fill="{ink}">{updated_at}</text>
</svg>"""


def main() -> None:
    user = fetch_json(f"https://api.github.com/users/{USERNAME}")
    repos = fetch_json(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=updated")
    lang_counts = {}
    for r in repos:
        if not r.get("fork") and r.get("language"):
            lang_counts[r["language"]] = lang_counts.get(r["language"], 0) + 1
    top_langs = [k for k, _ in sorted(lang_counts.items(), key=lambda x: -x[1])[:3]]
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")

    Path("assets").mkdir(exist_ok=True)
    for m in ("dark", "light"):
        Path(f"assets/telemetry-{m}.svg").write_text(
            render_telemetry(m, user.get("public_repos", 0), user.get("followers", 0), top_langs, now),
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
