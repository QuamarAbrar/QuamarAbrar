#!/usr/bin/env python3
"""Syncs live GitHub telemetry into kinetic 3D CRT oscilloscope SVG strips."""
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
        wall, bezel, border, screen, ink, muted, accent = "#151B24", "#D5CEBE", "#9B9384", "#ECE8DF", "#18181A", "#5A5852", "#D9482B"
    else:
        wall, bezel, border, screen, ink, muted, accent = "#C2CCD8", "#E0DACB", "#A79F90", "#F2EFE8", "#18181A", "#5A5852", "#D9482B"

    lang_str = " · ".join(top_langs) if top_langs else "TypeScript · Python"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 116" width="1200" height="116" role="img" aria-label="GitHub Telemetry">
  <style><![CDATA[
    .mono {{ font-family: ui-monospace, 'SFMono-Regular', 'JetBrains Mono', Menlo, monospace; font-variant-numeric: tabular-nums; }}
    @media (prefers-reduced-motion: reduce) {{ animate, animateTransform {{ display: none; }} }}
  ]]></style>
  <rect width="1200" height="116" rx="12" fill="{wall}"/>
  <rect x="30" y="18" width="1144" height="84" rx="6" fill="#9E9686"/>
  <rect x="24" y="12" width="1144" height="84" rx="6" fill="{bezel}" stroke="{border}" stroke-width="2"/>
  <rect x="34" y="20" width="1124" height="68" rx="4" fill="{screen}" stroke="{border}" stroke-width="1"/>

  <!-- Animated Oscilloscope Wave -->
  <path d="M34,64 Q110,36 186,64 T338,64 T490,64 T642,64 T794,64 T946,64 T1098,64 T1250,64" fill="none" stroke="{accent}" stroke-width="1.5" opacity="0.22" stroke-dasharray="160 80">
    <animate attributeName="stroke-dashoffset" values="240;0" dur="3s" repeatCount="indefinite"/>
  </path>

  <!-- Sweeping Sync Bar -->
  <line x1="34" y1="22" x2="220" y2="22" stroke="{accent}" stroke-width="2.2">
    <animate attributeName="x1" values="34;970;34" dur="5s" repeatCount="indefinite"/>
    <animate attributeName="x2" values="220;1156;220" dur="5s" repeatCount="indefinite"/>
  </line>

  <text x="58" y="46" class="mono" font-size="10" fill="{muted}" letter-spacing="1.4">REPOSITORIES</text>
  <text x="58" y="72" class="mono" font-weight="700" font-size="17" fill="{ink}">{repos_count:02d}</text>

  <text x="250" y="46" class="mono" font-size="10" fill="{muted}" letter-spacing="1.4">FOLLOWERS</text>
  <text x="250" y="72" class="mono" font-weight="700" font-size="17" fill="{ink}">{followers:02d}</text>

  <text x="440" y="46" class="mono" font-size="10" fill="{muted}" letter-spacing="1.4">PRIMARY STACK</text>
  <text x="440" y="72" class="mono" font-weight="700" font-size="14" fill="{accent}">{lang_str}</text>

  <circle cx="1048" cy="42" r="3.5" fill="{accent}">
    <animate attributeName="opacity" values="1;0.2;1" dur="1.4s" repeatCount="indefinite"/>
  </circle>
  <text x="1136" y="46" text-anchor="end" class="mono" font-size="10" fill="{muted}" letter-spacing="1.4">SYNCED UTC</text>
  <text x="1136" y="72" text-anchor="end" class="mono" font-size="13" fill="{ink}">{updated_at}</text>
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
