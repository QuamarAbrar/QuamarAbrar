#!/usr/bin/env python3
"""Syncs live GitHub telemetry into kinetic 90s Analog Desk Edge SVGs."""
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
        desk_top, desk_bot, floor, shadow = "#5C361D", "#3E2312", "#141820", "#0A0603"
    else:
        desk_top, desk_bot, floor, shadow = "#9A643D", "#7C4E2E", "#C2CCD8", "#2B1406"

    lang_str = " · ".join(top_langs) if top_langs else "TypeScript · Python"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 180" width="1200" height="180" role="img" aria-label="GitHub Telemetry Desk Edge">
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
  </defs>

  <rect width="1200" height="180" rx="12" fill="{floor}"/>
  <rect width="1200" height="154" rx="12" fill="url(#desk-t-{mode})"/>
  <line x1="0" y1="154" x2="1200" y2="154" stroke="#2D1609" stroke-width="3"/>

  <!-- LEFT: Ringing 90s Translucent Purple Phone -->
  <g transform="translate(88, 30)" filter="url(#t-shad-{mode})">
    <path d="M180,82 Q196,96 212,82 T244,82 T276,82" fill="none" stroke="#A78BFA" stroke-width="3.5" stroke-dasharray="20 12">
      <animate attributeName="stroke-dashoffset" values="32;0" dur="1.4s" repeatCount="indefinite"/>
    </path>
    <rect x="20" y="28" width="164" height="84" rx="12" fill="#6D28D9" fill-opacity="0.65" stroke="#C4B5FD" stroke-width="1.5"/>
    <circle cx="62" cy="70" r="18" fill="#FBBF24" opacity="0.6"/>
    <rect x="96" y="48" width="66" height="44" rx="4" fill="#1E1B4B" opacity="0.7"/>
    <!-- Vibrating Handset -->
    <g>
      <animateTransform attributeName="transform" type="rotate" values="0 102 24; -1.8 102 24; 1.8 102 24; 0 102 24" keyTimes="0;0.1;0.2;0.3" dur="3.5s" repeatCount="indefinite"/>
      <rect x="4" y="10" width="196" height="28" rx="14" fill="#7C3AED" fill-opacity="0.88" stroke="#DDD6FE" stroke-width="1.5"/>
    </g>
    <circle cx="166" cy="40" r="4.5" fill="#2CEAA3">
      <animate attributeName="opacity" values="1;0.15;1" dur="1s" repeatCount="indefinite"/>
    </circle>
    <text x="102" y="104" text-anchor="middle" class="mono" font-size="9" fill="#EDE9FE" letter-spacing="1.2">BLR // +91</text>
  </g>

  <!-- CENTER: Fluttering Sticky Notes -->
  <g transform="translate(415, 28)" filter="url(#t-shad-{mode})">
    <g>
      <animateTransform attributeName="transform" type="rotate" values="-3 72 0; -1.2 72 0; -3 72 0" dur="5s" repeatCount="indefinite"/>
      <rect width="144" height="114" fill="#F5E663"/>
      <rect width="144" height="16" fill="#E8D64A"/>
      <text x="14" y="40" class="mono" font-size="10" fill="#5A5218" letter-spacing="1.2">PUBLIC REPOS</text>
      <text x="14" y="84" class="display" font-weight="900" font-size="40" fill="#18181A">{repos_count:02d}</text>
    </g>
  </g>

  <g transform="translate(592, 32)" filter="url(#t-shad-{mode})">
    <g>
      <animateTransform attributeName="transform" type="rotate" values="2.5 72 0; 4 72 0; 2.5 72 0" dur="5.8s" repeatCount="indefinite"/>
      <rect width="144" height="114" fill="#A7F3D0"/>
      <rect width="144" height="16" fill="#6EE7B7"/>
      <text x="14" y="40" class="mono" font-size="10" fill="#065F46" letter-spacing="1.2">FOLLOWERS</text>
      <text x="14" y="84" class="display" font-weight="900" font-size="40" fill="#18181A">{followers:02d}</text>
    </g>
  </g>

  <!-- RIGHT: Active Dual-Wave LCD Oscilloscope + Spectrum Bars -->
  <g transform="translate(796, 26)" filter="url(#t-shad-{mode})">
    <rect width="348" height="116" rx="10" fill="#232A36" stroke="#4D5766" stroke-width="2"/>
    <rect x="16" y="16" width="316" height="84" rx="4" fill="#9BB094" stroke="#18181A" stroke-width="1.5"/>
    <path d="M16,64 Q66,34 116,64 T216,64 T316,64 T416,64" fill="none" stroke="#18181A" stroke-width="1.8" opacity="0.45" stroke-dasharray="100 50">
      <animate attributeName="stroke-dashoffset" values="150;0" dur="1.8s" repeatCount="indefinite"/>
    </path>
    <path d="M16,64 Q66,86 116,64 T216,64 T316,64 T416,64" fill="none" stroke="#D9482B" stroke-width="1.4" opacity="0.45" stroke-dasharray="80 40">
      <animate attributeName="stroke-dashoffset" values="0;120" dur="2.2s" repeatCount="indefinite"/>
    </path>
    <text x="28" y="38" class="mono" font-size="10" fill="#18181A" letter-spacing="1.2">PRIMARY STACK</text>
    <text x="28" y="62" class="mono" font-weight="700" font-size="13.5" fill="#18181A">{lang_str}</text>
    <text x="28" y="86" class="mono" font-size="10" fill="#2D3829">SYNCED // {updated_at} UTC</text>
    <circle cx="312" cy="34" r="3.5" fill="#D9482B">
      <animate attributeName="opacity" values="1;0.15;1" dur="1s" repeatCount="indefinite"/>
    </circle>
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
