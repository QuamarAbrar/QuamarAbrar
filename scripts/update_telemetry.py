#!/usr/bin/env python3
"""Syncs live GitHub telemetry into Kinetic Telemetry dark/light SVG strips."""
import json
import os
import urllib.request
from datetime import datetime, timezone

USERNAME = os.getenv("GITHUB_USERNAME", "QuamarAbrar")
TOKEN = os.getenv("GITHUB_TOKEN", "")

def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "QuamarAbrar-Kinetic-Telemetry"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))

def render_svg(mode, repos_count, followers, top_langs, updated_at):
    if mode == "dark":
        bg, border, ink, muted, accent = "#090A0D", "#222530", "#F4F5F7", "#8B909E", "#C8F904"
    else:
        bg, border, ink, muted, accent = "#F4F4F1", "#D5D7D0", "#111216", "#5F6470", "#4D6600"

    lang_str = "  ·  ".join(top_langs) if top_langs else "TypeScript  ·  Python  ·  CSS"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 80" width="1200" height="80" role="img" aria-label="GitHub Telemetry">
  <style><![CDATA[
    .mono {{ font-family: ui-monospace, 'SFMono-Regular', 'JetBrains Mono', Menlo, monospace; font-variant-numeric: tabular-nums; }}
  ]]></style>
  <rect width="1200" height="80" fill="{bg}"/>
  <line x1="0" y1="0.5" x2="1200" y2="0.5" stroke="{border}"/>
  <line x1="0" y1="79.5" x2="1200" y2="79.5" stroke="{border}"/>

  <text x="8" y="30" class="mono" font-size="10" fill="{muted}" letter-spacing="1.6">SECTOR_01 // REPOSITORIES</text>
  <text x="8" y="58" class="mono" font-size="17" font-weight="bold" fill="{ink}">{repos_count:02d}</text>

  <text x="260" y="30" class="mono" font-size="10" fill="{muted}" letter-spacing="1.6">SECTOR_02 // FOLLOWERS</text>
  <text x="260" y="58" class="mono" font-size="17" font-weight="bold" fill="{ink}">{followers:02d}</text>

  <text x="490" y="30" class="mono" font-size="10" fill="{muted}" letter-spacing="1.6">SECTOR_03 // PRIMARY STACK</text>
  <text x="490" y="58" class="mono" font-size="14" fill="{accent}">{lang_str}</text>

  <text x="1192" y="30" class="mono" font-size="10" fill="{muted}" text-anchor="end" letter-spacing="1.6">SYNC // UTC</text>
  <text x="1192" y="58" class="mono" font-size="13.5" fill="{ink}" text-anchor="end">{updated_at}</text>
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
