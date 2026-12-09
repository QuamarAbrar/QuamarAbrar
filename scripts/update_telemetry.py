#!/usr/bin/env python3
"""Syncs live GitHub telemetry directly into the Psychoactive connect-dark/light SVGs."""
import json
import os
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

USERNAME = os.getenv("GITHUB_USERNAME", "QuamarAbrar")
TOKEN = os.getenv("GITHUB_TOKEN", "")


def fetch_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "QuamarAbrar-Psychoactive-Telemetry"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def halftone_qa(dot_color: str) -> str:
    dots = []
    cx, cy = 310, 194
    for gx in range(-105, 110, 9):
        for gy in range(-105, 110, 9):
            r2 = gx * gx + gy * gy
            in_outer = 48**2 <= r2 <= 102**2
            in_notch = (gx > 10 and gy < -10 and (gx - gy) > 25)
            in_core = (abs(gx) < 22 and -28 < gy < 28 and (abs(gx) > 8 or abs(gy + 4) < 6))
            if (in_outer and not in_notch) or in_core:
                dots.append(f'<circle cx="{cx + gx}" cy="{cy + gy}" r="2.1" fill="{dot_color}" opacity="0.78"/>')
    return "\n  ".join(dots)


def render_connect(mode: str, repos_count: int, followers: int, top_langs: list[str], updated_at: str) -> str:
    if mode == "dark":
        bg, mist, border, b_op = "#070A0F", "#13384F", "#DCEEFF", "0.16"
        ink, muted, dot_c = "#EDF4FA", "#7C93A6", "#9FB6C8"
        pill_bg, pill_ink, accent = "#EDF4FA", "#070A0F", "#22D3EE"
        scan, scan_op = "#DCEEFF", "0.04"
    else:
        bg, mist, border, b_op = "#EEF3F7", "#BAE6FD", "#0E1722", "0.14"
        ink, muted, dot_c = "#0E1722", "#4A5E70", "#364B5E"
        pill_bg, pill_ink, accent = "#0E1722", "#EEF3F7", "#0284C7"
        scan, scan_op = "#0E1722", "0.03"

    lang_str = " · ".join(top_langs) if top_langs else "TypeScript · Python · CSS"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 420" width="1200" height="420" role="img" aria-label="Connect with Quamar Abrar">
  <style><![CDATA[
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Plus Jakarta Sans', 'Inter', 'Helvetica Neue', sans-serif; }}
    .mono {{ font-family: ui-monospace, 'SFMono-Regular', 'JetBrains Mono', Menlo, monospace; font-variant-numeric: tabular-nums; }}
  ]]></style>

  <defs>
    <radialGradient id="c-mist-{mode}" cx="82%" cy="48%" r="48%">
      <stop offset="0%" stop-color="{mist}" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="{bg}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="c-scan-{mode}" width="4" height="4" patternUnits="userSpaceOnUse">
      <line x1="0" y1="0" x2="4" y2="0" stroke="{scan}" stroke-width="0.6" opacity="{scan_op}"/>
    </pattern>
  </defs>

  <rect width="1200" height="420" rx="14" fill="{bg}"/>
  <rect width="1200" height="420" rx="14" fill="url(#c-mist-{mode})"/>
  <rect width="1200" height="420" rx="14" fill="url(#c-scan-{mode})"/>
  <rect x="1" y="1" width="1198" height="418" rx="13" fill="none" stroke="{border}" stroke-opacity="{b_op}" stroke-width="1"/>

  <!-- Left: Orbital Ring & Halftone Dot-Matrix QA Emblem -->
  <circle cx="310" cy="194" r="146" fill="none" stroke="{border}" stroke-opacity="0.16" stroke-width="1"/>
  <g>
    <animateTransform attributeName="transform" type="rotate" from="0 310 194" to="360 310 194" dur="30s" repeatCount="indefinite"/>
    <circle cx="413" cy="91" r="2.5" fill="{ink}" opacity="0.8"/>
    <circle cx="207" cy="297" r="2.5" fill="{ink}" opacity="0.55"/>
  </g>
  {halftone_qa(dot_c)}

  <!-- Right: Conversational Prompt & Action Pills -->
  <text x="580" y="114" class="sans" font-weight="400" font-size="24" letter-spacing="-0.4" fill="{muted}">Hey, I'm Quamar. I design systems</text>
  <text x="580" y="144" class="sans" font-weight="400" font-size="24" letter-spacing="-0.4" fill="{muted}">that feel calm and inevitable.</text>

  <line x1="580" y1="174" x2="644" y2="174" stroke="{border}" stroke-opacity="0.28" stroke-width="1"/>
  <circle cx="580" cy="174" r="2.5" fill="{ink}" opacity="0.85"/>
  <circle cx="612" cy="174" r="2.5" fill="{ink}" opacity="0.45"/>
  <circle cx="644" cy="174" r="2.5" fill="{ink}" opacity="0.45"/>

  <text x="580" y="220" class="sans" font-weight="400" font-size="25" letter-spacing="-0.5" fill="{ink}">What are we building</text>
  <text x="580" y="250" class="sans" font-weight="400" font-size="25" letter-spacing="-0.5" fill="{ink}">together?</text>

  <rect x="580" y="282" width="136" height="36" rx="18" fill="{pill_bg}"/>
  <text x="648" y="304" text-anchor="middle" class="mono" font-size="10.5" font-weight="bold" fill="{pill_ink}" letter-spacing="1.1">QUAMARABRAR.XYZ</text>

  <rect x="728" y="282" width="122" height="36" rx="18" fill="{pill_bg}"/>
  <text x="789" y="304" text-anchor="middle" class="mono" font-size="10.5" font-weight="bold" fill="{pill_ink}" letter-spacing="1.1">LIREONS.COM</text>

  <rect x="862" y="282" width="108" height="36" rx="18" fill="none" stroke="{border}" stroke-opacity="0.32" stroke-width="1"/>
  <text x="916" y="304" text-anchor="middle" class="mono" font-size="10.5" fill="{ink}" letter-spacing="1.1">LINKEDIN</text>

  <!-- Integrated Subtle Footer Telemetry -->
  <line x1="48" y1="364" x2="1152" y2="364" stroke="{border}" stroke-opacity="0.14" stroke-width="1"/>
  <text x="48" y="394" class="mono" font-size="10.5" fill="{muted}" letter-spacing="1.2">REPOS <tspan fill="{ink}">{repos_count:02d}</tspan>  ·  FOLLOWERS <tspan fill="{ink}">{followers:02d}</tspan>  ·  STACK <tspan fill="{accent}">{lang_str}</tspan></text>
  <text x="1152" y="394" text-anchor="end" class="mono" font-size="10.5" fill="{muted}" letter-spacing="1.2">SYNCED <tspan fill="{ink}">{updated_at} UTC</tspan></text>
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
        Path(f"assets/connect-{m}.svg").write_text(
            render_connect(m, user.get("public_repos", 0), user.get("followers", 0), top_langs, now),
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
