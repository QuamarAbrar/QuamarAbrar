#!/usr/bin/env python3
"""Generate Quiet Minimalist Luxury SVGs (header & ledger) for @QuamarAbrar."""
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "dark": {
        "bg": "#0E0F12",
        "ink": "#F2F0EB",
        "muted": "#8A8D96",
        "hairline": "#1F2128",
        "accent": "#C5A86F",
    },
    "light": {
        "bg": "#F7F6F2",
        "ink": "#181817",
        "muted": "#6E6B64",
        "hairline": "#E2DFD7",
        "accent": "#8C734B",
    },
}

FONT_SERIF = "Georgia, 'Times New Roman', serif"
FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Plus Jakarta Sans', 'Neue Haas Grotesk', sans-serif"
FONT_MONO = "ui-monospace, 'SFMono-Regular', 'JetBrains Mono', Menlo, monospace"


def build_header(t: dict[str, str]) -> str:
    """1200x290 Quiet Minimalist Luxury Masthead."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 290" width="1200" height="290" role="img" aria-label="Quamar Abrar — Design Engineer and Information Architect">
  <style>
    .serif {{ font-family: {FONT_SERIF}; }}
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}
    .settle-1 {{ animation: settle 0.8s cubic-bezier(0.16, 1, 0.3, 1) both; }}
    .settle-2 {{ animation: settle 0.8s cubic-bezier(0.16, 1, 0.3, 1) 0.08s both; }}
    @keyframes settle {{
      from {{ opacity: 0.96; transform: translateY(8px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .settle-1, .settle-2 {{ animation: none; opacity: 1; transform: none; }}
    }}
  </style>

  <rect width="1200" height="290" fill="{t['bg']}"/>

  <!-- Top 1px Hairline Masthead -->
  <g class="settle-1">
    <text x="48" y="48" fill="{t['ink']}" font-size="12" letter-spacing="1.8" class="mono">QUAMAR ABRAR</text>
    <text x="1152" y="48" text-anchor="end" fill="{t['muted']}" font-size="11.5" letter-spacing="1.4" class="mono">BENGALURU  •  QUAMARABRAR.XYZ</text>
    <line x1="48" y1="68" x2="1152" y2="68" stroke="{t['hairline']}" stroke-width="1"/>
  </g>

  <!-- Calm Editorial Statement -->
  <g class="settle-2">
    <text x="48" y="148" fill="{t['ink']}" font-size="38" font-weight="500" letter-spacing="-0.8" class="sans">Design Engineer &amp; <tspan font-style="italic" font-weight="400" fill="{t['accent']}" class="serif">Information Architect</tspan> —</text>
    <text x="48" y="196" fill="{t['muted']}" font-size="34" font-style="italic" letter-spacing="-0.4" class="serif">building high-craft commerce and learning software.</text>
    <text x="48" y="242" fill="{t['muted']}" font-size="13" class="mono">Founding Member at Lireons  ·  UI/UX Designer &amp; Frontend Web Developer at PhysicsWallah</text>
  </g>

  <!-- Subtle Bottom 1px Hairline -->
  <line x1="48" y1="274" x2="1152" y2="274" stroke="{t['hairline']}" stroke-width="1"/>
</svg>'''


def build_ledger(t: dict[str, str]) -> str:
    """1200x330 Pure 4-Column Typographic Hairline Ledger (zero boxes, zero icons)."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 330" width="1200" height="330" role="img" aria-label="Selected Work Ledger: Lireons, MasterVisuals, and PW Scout">
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}
    .settle {{ animation: settle 0.8s cubic-bezier(0.16, 1, 0.3, 1) both; }}
    @keyframes settle {{
      from {{ opacity: 0.96; transform: translateY(6px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .settle {{ animation: none; opacity: 1; transform: none; }}
    }}
  </style>

  <rect width="1200" height="330" fill="{t['bg']}"/>

  <!-- Column Headers -->
  <text x="48" y="34" fill="{t['muted']}" font-size="11" letter-spacing="1.6" class="mono">YEAR</text>
  <text x="156" y="34" fill="{t['muted']}" font-size="11" letter-spacing="1.6" class="mono">WORK</text>
  <text x="372" y="34" fill="{t['muted']}" font-size="11" letter-spacing="1.6" class="mono">DISCIPLINE &amp; OUTCOME</text>
  <text x="1152" y="34" text-anchor="end" fill="{t['muted']}" font-size="11" letter-spacing="1.6" class="mono">INDEX</text>
  <line x1="48" y1="50" x2="1152" y2="50" stroke="{t['hairline']}" stroke-width="1"/>

  <!-- Row 01: Lireons -->
  <g class="settle">
    <text x="48" y="102" fill="{t['muted']}" font-size="12.5" class="mono">2026</text>
    <text x="156" y="102" fill="{t['ink']}" font-size="17" font-weight="600" letter-spacing="-0.2" class="sans">Lireons</text>
    <text x="372" y="102" fill="{t['muted']}" font-size="13.5" class="sans">Founding Member — Razorpay settlement, custom SSL domains &amp; in-lesson code runner</text>
    <text x="1152" y="102" text-anchor="end" fill="{t['accent']}" font-size="12" class="mono">01 / lireons.com</text>
  </g>
  <line x1="48" y1="138" x2="1152" y2="138" stroke="{t['hairline']}" stroke-width="1"/>

  <!-- Row 02: MasterVisuals -->
  <g class="settle">
    <text x="48" y="190" fill="{t['muted']}" font-size="12.5" class="mono">2026</text>
    <text x="156" y="190" fill="{t['ink']}" font-size="17" font-weight="600" letter-spacing="-0.2" class="sans">MasterVisuals</text>
    <text x="372" y="190" fill="{t['muted']}" font-size="13.5" class="sans">Author — v3.2 AI visual design skill, 24 Awwwards studies &amp; 80-rule anti-slop linter</text>
    <text x="1152" y="190" text-anchor="end" fill="{t['accent']}" font-size="12" class="mono">02 / MasterVisuals</text>
  </g>
  <line x1="48" y1="226" x2="1152" y2="226" stroke="{t['hairline']}" stroke-width="1"/>

  <!-- Row 03: PW Scout -->
  <g class="settle">
    <text x="48" y="278" fill="{t['muted']}" font-size="12.5" class="mono">2025–26</text>
    <text x="156" y="278" fill="{t['ink']}" font-size="17" font-weight="600" letter-spacing="-0.2" class="sans">PW Scout</text>
    <text x="372" y="278" fill="{t['muted']}" font-size="13.5" class="sans">UI/UX &amp; IA — Hick's Law job flows, HUNTER AI viva (10% gate) &amp; salary-tiered routing</text>
    <text x="1152" y="278" text-anchor="end" fill="{t['accent']}" font-size="12" class="mono">03 / pwskills.com</text>
  </g>
  <line x1="48" y1="314" x2="1152" y2="314" stroke="{t['hairline']}" stroke-width="1"/>
</svg>'''


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for old in ASSETS_DIR.glob("hero-*.svg"):
        old.unlink()
    for old in ASSETS_DIR.glob("works-*.svg"):
        old.unlink()
    for old in ASSETS_DIR.glob("index-*.svg"):
        old.unlink()
    for mode, theme in THEMES.items():
        (ASSETS_DIR / f"header-{mode}.svg").write_text(build_header(theme), encoding="utf-8")
        (ASSETS_DIR / f"ledger-{mode}.svg").write_text(build_ledger(theme), encoding="utf-8")
    print("Generated Quiet Minimalist Luxury header & ledger SVGs (dark & light).")


if __name__ == "__main__":
    main()
