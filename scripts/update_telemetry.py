#!/usr/bin/env python3
"""Syncs live GitHub telemetry into Psychoactive-inspired atmospheric glass SVGs."""
import json
import os
import urllib.request
from datetime import datetime, timezone

USERNAME = os.getenv("GITHUB_USERNAME", "QuamarAbrar")
TOKEN = os.getenv("GITHUB_TOKEN", "")

def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "QuamarAbrar-Atmospheric-Telemetry"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))

def render_svg(mode, repos_count, followers, top_langs, updated_at):
    if mode == "dark":
        bg, border, ink, muted, accent = "#070A0F", "#DCEEFF", "#EDF4FA", "#7C93A6", "#22D3EE"
        b_op = "0.16"
    else:
        bg, border, ink, muted, accent = "#EEF3F7", "#0E1722", "#0E1722", "#4A5E70", "#0284C7"
        b_op = "0.14"

    lang_str = "  ·  ".join(top_langs) if top_langs else "TypeScript  ·  Python  ·  CSS"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 78" width="1200" height="78" role="img" aria-label="GitHub Telemetry">
  <style><![CDATA[
    .mono {{ font-family: ui-monospace, 'SFMono-Regular', 'JetBrains Mono', Menlo, monospace; font-variant-numeric: tabular-nums; }}
  ]]></style>
  <rect width="1200" height="78" rx="12" fill="{bg}"/>
  <rect x="1" y="1" width="1198" height="76" rx="11" fill="none" stroke="{border}" stroke-opacity="{b_op}" stroke-width="1"/>

  <text x="48" y="30" class="mono" font-size="10" fill="{muted}" letter-spacing="1.6">REPOSITORIES</text>
  <text x="48" y="56" class="mono" font-size="16" font-weight="bold" fill="{ink}">{repos_count:02d}</text>

  <text x="260" y="30" class="mono" font-size="10" fill="{muted}" letter-spacing="1.6">FOLLOWERS</text>
  <text x="260" y="56" class="mono" font-size="16" font-weight="bold" fill="{ink}">{followers:02d}</text>

  <text x="470" y="30" class="mono" font-size="10" fill="{muted}" letter-spacing="1.6">PRIMARY STACK</text>
  <text x="470" y="56" class="mono" font-size="13.5" fill="{accent}">{lang_str}</text>

  <text x="1152" y="30" class="mono" font-size="10" fill="{muted}" text-anchor="end" letter-spacing="1.6">SYNC // UTC</text>
  <text x="1152" y="56" class="mono" font-size="13" fill="{ink}" text-anchor="end">{updated_at}</text>
</svg>"""

def main():
    user = fetch_json(f"https://api.github.com/users/{USERNAME}")
    repos = fetch_json(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=updated")
    lang_counts = {}
    for r in repos:
        if not r.get("fork") and r.get("language"):
            lang_counts[r["language"]] = lang_counts.get(r["language"], 0) + 1
    top_langs = [k for k, _ in sorted(lang_counts.items(), key=lambda x: -x[1])[:4]]
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")

    os.makedirs("assets", exist_ok=True)
    for m in ("dark", "light"):
        with open(f"assets/telemetry-{m}.svg", "w", encoding="utf-8") as f:
            f.write(render_svg(m, user.get("public_repos", 0), user.get("followers", 0), top_langs, now))

if __name__ == "__main__":
    main()
