#!/usr/bin/env python3
"""Syncs live GitHub telemetry into minimalist dark/light SVG strips."""
import json
import os
import urllib.request
from datetime import datetime, timezone

USERNAME = os.getenv("GITHUB_USERNAME", "QuamarAbrar")
TOKEN = os.getenv("GITHUB_TOKEN", "")

def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "QuamarAbrar-Minimal-Telemetry"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))

def render_svg(mode, repos_count, followers, top_langs, updated_at):
    if mode == "dark":
        bg, border, ink, muted, accent = "#0E0F12", "#1F2128", "#F2F0EB", "#8A8D96", "#C5A86F"
    else:
        bg, border, ink, muted, accent = "#F7F6F2", "#E2DFD7", "#181817", "#6E6B64", "#8C734B"

    lang_str = "  •  ".join(top_langs) if top_langs else "TypeScript  •  Python  •  CSS"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 74" width="1200" height="74" role="img" aria-label="GitHub Telemetry">
  <style><![CDATA[
    .mono {{ font-family: ui-monospace, 'SFMono-Regular', 'JetBrains Mono', Menlo, monospace; font-variant-numeric: tabular-nums; }}
  ]]></style>
  <rect width="1200" height="74" fill="{bg}"/>
  <line x1="0" y1="0.5" x2="1200" y2="0.5" stroke="{border}"/>
  <line x1="0" y1="73.5" x2="1200" y2="73.5" stroke="{border}"/>

  <text x="0" y="28" class="mono" font-family="monospace" font-size="10" fill="{muted}" letter-spacing="1.6">REPOSITORIES</text>
  <text x="0" y="54" class="mono" font-family="monospace" font-size="15" font-weight="bold" fill="{ink}">{repos_count:02d}</text>

  <text x="220" y="28" class="mono" font-family="monospace" font-size="10" fill="{muted}" letter-spacing="1.6">FOLLOWERS</text>
  <text x="220" y="54" class="mono" font-family="monospace" font-size="15" font-weight="bold" fill="{ink}">{followers:02d}</text>

  <text x="440" y="28" class="mono" font-family="monospace" font-size="10" fill="{muted}" letter-spacing="1.6">PRIMARY LANGUAGES</text>
  <text x="440" y="54" class="mono" font-family="monospace" font-size="13.5" fill="{accent}">{lang_str}</text>

  <text x="1200" y="28" class="mono" font-family="monospace" font-size="10" fill="{muted}" text-anchor="end" letter-spacing="1.6">UPDATED UTC</text>
  <text x="1200" y="54" class="mono" font-family="monospace" font-size="13" fill="{ink}" text-anchor="end">{updated_at}</text>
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
