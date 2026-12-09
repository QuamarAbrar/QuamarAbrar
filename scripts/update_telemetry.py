#!/usr/bin/env python3
"""Syncs live GitHub telemetry into unified 60/30/10 90s Desk Edge SVGs."""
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
        desk_top, desk_bot, floor, shadow = "#4A2B16", "#361E0E", "#141820", "#0A0603"
        paper, ink, muted, accent = "#ECE8DF", "#18181A", "#5A5852", "#D9482B"
    else:
        desk_top, desk_bot, floor, shadow = "#8C5936", "#704426", "#C2CCD8", "#2B1406"
        paper, ink, muted, accent = "#F2EFE8", "#18181A", "#5A5852", "#D9482B"

    lang_str = " · ".join(top_langs) if top_langs else "TypeScript · Python"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 154" width="1200" height="154" role="img" aria-label="GitHub Telemetry Desk Edge">
  <style><![CDATA[
    .display {{ font-family: 'Archivo Black', -apple-system, BlinkMacSystemFont, sans-serif; }}
    .mono {{ font-family: ui-monospace, 'SFMono-Regular', 'JetBrains Mono', Menlo, monospace; font-variant-numeric: tabular-nums; }}
    @media (prefers-reduced-motion: reduce) {{ animate, animateTransform {{ display: none; }} }}
  ]]></style>

  <defs>
    <linearGradient id="desk-t-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{desk_top}"/>
      <stop offset="100%" stop-color="{desk_bot}"/>
    </linearGradient>
    <filter id="t-shad-{mode}" x="-15%" y="-15%" width="135%" height="135%">
      <feDropShadow dx="5" dy="8" stdDeviation="5" flood-color="{shadow}" flood-opacity="0.55"/>
    </filter>
    <clipPath id="osc-clip-{mode}">
      <rect width="644" height="92" rx="4"/>
    </clipPath>
  </defs>

  <rect width="1200" height="154" rx="12" fill="{floor}"/>
  <rect width="1200" height="132" rx="12" fill="url(#desk-t-{mode})"/>
  <line x1="0" y1="132" x2="1200" y2="132" stroke="#241207" stroke-width="3"/>

  <!-- Unified Warm-Paper Phosphor Telemetry Plates (Clear Hierarchy, 60/30/10) -->
  <g transform="translate(48, 20)" filter="url(#t-shad-{mode})">
    <rect width="206" height="92" rx="4" fill="{paper}"/>
    <text x="20" y="28" class="mono" font-size="10" fill="{accent}" letter-spacing="1.4">01 // REPOSITORIES</text>
    <text x="20" y="74" class="display" font-weight="900" font-size="40" fill="{ink}">{repos_count:02d}</text>
  </g>

  <g transform="translate(278, 20)" filter="url(#t-shad-{mode})">
    <rect width="206" height="92" rx="4" fill="{paper}"/>
    <text x="20" y="28" class="mono" font-size="10" fill="{accent}" letter-spacing="1.4">02 // FOLLOWERS</text>
    <text x="20" y="74" class="display" font-weight="900" font-size="40" fill="{ink}">{followers:02d}</text>
  </g>

  <g transform="translate(508, 20)" filter="url(#t-shad-{mode})">
    <rect width="644" height="92" rx="4" fill="{paper}"/>
    <!-- Animated Dual Oscilloscope Wave (Clipped to Container) -->
    <g clip-path="url(#osc-clip-{mode})">
      <path d="M0,58 Q70,30 140,58 T280,58 T420,58 T560,58 T700,58" fill="none" stroke="{accent}" stroke-width="1.6" opacity="0.28" stroke-dasharray="120 60">
        <animate attributeName="stroke-dashoffset" values="180;0" dur="2.2s" repeatCount="indefinite"/>
      </path>
    </g>
    <text x="24" y="28" class="mono" font-size="10" fill="{accent}" letter-spacing="1.4">03 // PRIMARY STACK</text>
    <text x="24" y="64" class="display" font-weight="900" font-size="22" fill="{ink}">{lang_str}</text>

    <circle cx="614" cy="24" r="3.5" fill="{accent}">
      <animate attributeName="opacity" values="1;0.2;1" dur="1.2s" repeatCount="indefinite"/>
    </circle>
    <text x="602" y="28" text-anchor="end" class="mono" font-size="10" fill="{muted}">SYNCED {updated_at} UTC</text>
  </g>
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
