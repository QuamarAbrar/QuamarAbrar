#!/usr/bin/env python3
"""Syncs live GitHub telemetry into Studio MACACO-style diagnostics SVGs."""
import json
import os
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

USERNAME = os.getenv("GITHUB_USERNAME", "QuamarAbrar")
TOKEN = os.getenv("GITHUB_TOKEN", "")


def fetch_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "QuamarAbrar-Macaco-Diagnostics"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def render_diagnostics(mode: str, repos_count: int, followers: int, top_langs: list[str], updated_at: str) -> str:
    if mode == "dark":
        bg, ink, muted, accent, border = "#0A0A0B", "#EEF1F6", "#8A8D96", "#F5F000", "#2A2A30"
        mist, bar_bg = "#4A4608", "#1E1E24"
    else:
        bg, ink, muted, accent, border = "#F2F2ED", "#111114", "#5A5D66", "#162BFF", "#C5C6C0"
        mist, bar_bg = "#D8D6A0", "#DCDCD4"

    lang_str = " · ".join(top_langs) if top_langs else "TypeScript · Python"
    eq_heights = [18, 28, 14, 32, 24, 34, 20, 30, 16, 28, 32, 22, 14, 24]
    eq_bars = []
    for i, h in enumerate(eq_heights):
        x = 56 + i * 9
        y = 356 - h
        fill = ink if i < 10 else muted
        eq_bars.append(f'<rect x="{x}" y="{y}" width="4" height="{h}" fill="{fill}"/>')

    diag_rows = [
        ("UI/UX_IA", 98, 210),
        ("MOTION_ENG", 97, 205),
        ("OKLCH_QA", 99, 215),
        ("COMMERCE", 96, 200),
        ("SYSTEMS", 98, 210),
    ]
    diag_svg = []
    for idx, (label, pct, bar_w) in enumerate(diag_rows):
        y = 326 + idx * 20
        diag_svg.append(f'<text x="896" y="{y}" class="mono" font-size="9.5" fill="{muted}">{label}</text>')
        diag_svg.append(f'<rect x="976" y="{y-7}" width="130" height="6" fill="{bar_bg}"/>')
        diag_svg.append(f'<rect x="976" y="{y-7}" width="{int(bar_w*0.6)}" height="6" fill="{accent}"/>')
        diag_svg.append(f'<text x="1144" y="{y}" text-anchor="end" class="mono" font-size="9.5" fill="{ink}">{pct}%</text>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 440" width="1200" height="440" role="img" aria-label="System Initialization and Live Diagnostics">
  <style><![CDATA[
    .mono {{ font-family: 'Roboto Mono', ui-monospace, 'SFMono-Regular', Menlo, monospace; font-variant-numeric: tabular-nums; }}
    .display {{ font-family: 'Syncopate', 'Archivo Black', -apple-system, BlinkMacSystemFont, sans-serif; }}
  ]]></style>

  <defs>
    <radialGradient id="diag-mist-{mode}" cx="50%" cy="50%" r="48%">
      <stop offset="0%" stop-color="{mist}" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="{bg}" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect width="1200" height="440" fill="{bg}"/>
  <rect width="1200" height="440" fill="url(#diag-mist-{mode})"/>

  <!-- Top-Left: System Initialization & Active Projects -->
  <text x="56" y="54" class="mono" font-size="13" fill="{ink}" letter-spacing="1.2">SYSTEM INITIALIZATION &gt;&gt; COMPLETE</text>
  <line x1="56" y1="68" x2="360" y2="68" stroke="{accent}" stroke-width="2"/>

  <text x="56" y="96" class="mono" font-size="11" fill="{muted}">01 // LIREONS</text>
  <text x="200" y="96" class="mono" font-size="11" fill="{accent}">&gt;&gt; FOUNDING_MEMBER (RAZORPAY · AUTO_SSL · CODE_RUNNER)</text>

  <text x="56" y="120" class="mono" font-size="11" fill="{muted}">02 // PW_JOB_SPACE</text>
  <text x="200" y="120" class="mono" font-size="11" fill="{accent}">&gt;&gt; UI/UX_DESIGNER (HICKS_LAW · HUNTER_AI_10% · PWSKILLS)</text>

  <text x="56" y="144" class="mono" font-size="11" fill="{muted}">03 // MASTERVISUALS</text>
  <text x="200" y="144" class="mono" font-size="11" fill="{accent}">&gt;&gt; AUTHOR (SKILL_V3.2 · 24_STUDIES · 80_RULE_LINTER)</text>

  <text x="56" y="168" class="mono" font-size="11" fill="{muted}">04 // PRIMARY_STACK</text>
  <text x="200" y="168" class="mono" font-size="11" fill="{ink}">&gt;&gt; {lang_str}</text>

  <!-- Top-Right: Neural Sync Box + Oscilloscope -->
  <rect x="780" y="44" width="372" height="126" fill="none" stroke="{border}" stroke-width="1"/>
  <text x="802" y="72" class="mono" font-size="10.5" fill="{muted}" letter-spacing="1.4">NEURAL SYNC</text>
  <text x="802" y="102" class="mono" font-weight="700" font-size="24" fill="{accent}">99%</text>
  <path d="M876,94 H976 L986,80 L994,106 L1004,88 L1012,98 H1126" fill="none" stroke="{accent}" stroke-width="1.5" stroke-dasharray="180 60">
    <animate attributeName="stroke-dashoffset" values="240;0" dur="3s" repeatCount="indefinite"/>
  </path>
  <text x="802" y="132" class="mono" font-size="10.5" fill="{muted}">SIGNAL QUALITY</text>
  <text x="802" y="150" class="mono" font-size="11" fill="{accent}">&gt;&gt; OPTIMAL ({updated_at} UTC)</text>

  <!-- Center: Core Live Ring & Unit Specs -->
  <circle cx="600" cy="238" r="46" fill="none" stroke="{border}" stroke-width="2"/>
  <circle cx="600" cy="238" r="46" fill="none" stroke="{accent}" stroke-width="3" stroke-dasharray="190 100" stroke-linecap="round">
    <animateTransform attributeName="transform" type="rotate" from="0 600 238" to="360 600 238" dur="8s" repeatCount="indefinite"/>
  </circle>
  <text x="600" y="234" text-anchor="middle" class="mono" font-size="10" fill="{muted}">CORE</text>
  <text x="600" y="250" text-anchor="middle" class="mono" font-weight="700" font-size="11" fill="{accent}">LIVE</text>

  <text x="780" y="206" class="mono" font-weight="700" font-size="13" fill="{ink}" letter-spacing="1.4">UNIT // QA-01</text>
  <text x="780" y="226" class="mono" font-size="11" fill="{muted}">BENGALURU, INDIA</text>
  <text x="780" y="246" class="mono" font-size="11" fill="{muted}">REPOSITORIES: <tspan fill="{ink}">{repos_count:02d}</tspan>  ·  FOLLOWERS: <tspan fill="{ink}">{followers:02d}</tspan></text>
  <text x="780" y="266" class="mono" font-size="11" fill="{muted}">STATUS: <tspan fill="{accent}">ACTIVE</tspan></text>

  <!-- Mid-Left: Sys Status Waveform -->
  <text x="230" y="220" class="mono" font-size="10" fill="{muted}">SYS_STATUS</text>
  <path d="M230,238 H306 L312,226 L318,248 L324,234 H378" fill="none" stroke="{accent}" stroke-width="1.2"/>
  <text x="230" y="264" class="mono" font-size="10.5" fill="{accent}">NOMINAL</text>

  <!-- Bottom-Left: Power Output Equalizer -->
  <text x="56" y="312" class="mono" font-size="10" fill="{muted}" letter-spacing="1.4">GITHUB TELEMETRY</text>
  {''.join(eq_bars)}
  <text x="192" y="352" class="mono" font-weight="700" font-size="20" fill="{accent}">{repos_count:02d} REPOS</text>
  <text x="56" y="378" class="mono" font-size="10" fill="{muted}">FOLLOWERS // <tspan fill="{ink}">{followers:02d}</tspan></text>
  <text x="56" y="408" class="mono" font-size="10.5" fill="{muted}">SYNC_STATE <tspan font-weight="700" font-size="18" fill="{accent}">LIVE</tspan></text>

  <!-- Bottom-Right: Diagnostics Bar Matrix -->
  <rect x="880" y="294" width="272" height="124" fill="none" stroke="{border}" stroke-width="1"/>
  <text x="896" y="310" class="mono" font-size="10" fill="{muted}" letter-spacing="1.4">DIAGNOSTICS</text>
  {''.join(diag_svg)}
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
        Path(f"assets/diagnostics-{m}.svg").write_text(
            render_diagnostics(m, user.get("public_repos", 0), user.get("followers", 0), top_langs, now),
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
