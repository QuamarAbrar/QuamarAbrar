#!/usr/bin/env python3
"""Generate Quiet Minimalist Luxury & Swiss Editorial SVGs for @QuamarAbrar."""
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

FONT_SANS = "'Plus Jakarta Sans', 'Neue Haas Grotesk', 'Manrope', system-ui, -apple-system, sans-serif"
FONT_SERIF = "'Instrument Serif', 'Cormorant Garamond', Georgia, serif"
FONT_MONO = "'IBM Plex Mono', 'JetBrains Mono', ui-monospace, monospace"


def build_header(t: dict[str, str]) -> str:
    """1200x300 Quiet Minimalist Luxury Header SVG."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 300" width="1200" height="300" role="img" aria-label="Quamar Abrar — Design Engineer and Information Architect">
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .serif {{ font-family: {FONT_SERIF}; }}
    .mono {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}
    .settle-1 {{ animation: settle 0.8s cubic-bezier(0.16, 1, 0.3, 1) both; }}
    .settle-2 {{ animation: settle 0.8s cubic-bezier(0.16, 1, 0.3, 1) 0.08s both; }}
    .settle-3 {{ animation: settle 0.8s cubic-bezier(0.16, 1, 0.3, 1) 0.16s both; }}
    @keyframes settle {{
      from {{ opacity: 0.96; transform: translateY(8px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .settle-1, .settle-2, .settle-3 {{ animation: none; opacity: 1; transform: none; }}
    }}
  </style>

  <rect width="1200" height="300" fill="{t['bg']}"/>

  <!-- Top Hairline Meta Strip -->
  <g class="settle-1">
    <text x="48" y="48" fill="{t['ink']}" font-size="12" letter-spacing="1.8" class="mono">QUAMAR ABRAR</text>
    <text x="1152" y="48" text-anchor="end" fill="{t['muted']}" font-size="11.5" letter-spacing="1.4" class="mono">BENGALURU  •  QUAMARABRAR.XYZ</text>
    <line x1="48" y1="68" x2="1152" y2="68" stroke="{t['hairline']}" stroke-width="1"/>
  </g>

  <!-- Understated Editorial Thesis -->
  <g class="settle-2">
    <text x="48" y="156" fill="{t['ink']}" font-size="52" font-style="italic" letter-spacing="-0.6" class="serif">Designing calm, high-precision digital products.</text>
  </g>

  <!-- Concise Two-Line Role Summary -->
  <g class="settle-3">
    <text x="48" y="216" fill="{t['muted']}" font-size="15.5" class="sans">Design Engineer &amp; Information Architect — Founding Member at <tspan fill="{t['ink']}">Lireons</tspan>,</text>
    <text x="48" y="242" fill="{t['muted']}" font-size="15.5" class="sans">and UI/UX Designer &amp; Frontend Web Developer at <tspan fill="{t['ink']}">PhysicsWallah</tspan>.</text>
    <line x1="48" y1="280" x2="160" y2="280" stroke="{t['accent']}" stroke-width="1"/>
  </g>
</svg>'''


def build_index(t: dict[str, str]) -> str:
    """1200x340 Pure 4-Column Typographic Hairline Ledger (zero boxes or icons)."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 340" width="1200" height="340" role="img" aria-label="Selected Systems Index: Lireons, MasterVisuals, and PW Scout">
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

  <rect width="1200" height="340" fill="{t['bg']}"/>

  <!-- Column Headers -->
  <text x="48" y="38" fill="{t['muted']}" font-size="11" letter-spacing="1.6" class="mono">YEAR</text>
  <text x="168" y="38" fill="{t['muted']}" font-size="11" letter-spacing="1.6" class="mono">SYSTEM</text>
  <text x="396" y="38" fill="{t['muted']}" font-size="11" letter-spacing="1.6" class="mono">ROLE &amp; SCOPE</text>
  <text x="1152" y="38" text-anchor="end" fill="{t['muted']}" font-size="11" letter-spacing="1.6" class="mono">LINK</text>
  <line x1="48" y1="54" x2="1152" y2="54" stroke="{t['hairline']}" stroke-width="1"/>

  <!-- Row 01: Lireons -->
  <g class="settle">
    <text x="48" y="106" fill="{t['muted']}" font-size="13" class="mono">2026</text>
    <text x="168" y="106" fill="{t['ink']}" font-size="18" font-weight="600" letter-spacing="-0.3" class="sans">Lireons</text>
    <text x="396" y="106" fill="{t['muted']}" font-size="14" class="sans">Founding Member — Creator commerce, Razorpay settlement, edge SSL &amp; code sandboxes</text>
    <text x="1152" y="106" text-anchor="end" fill="{t['accent']}" font-size="12.5" class="mono">lireons.com</text>
  </g>
  <line x1="48" y1="142" x2="1152" y2="142" stroke="{t['hairline']}" stroke-width="1"/>

  <!-- Row 02: MasterVisuals -->
  <g class="settle">
    <text x="48" y="194" fill="{t['muted']}" font-size="13" class="mono">2026</text>
    <text x="168" y="194" fill="{t['ink']}" font-size="18" font-weight="600" letter-spacing="-0.3" class="sans">MasterVisuals</text>
    <text x="396" y="194" fill="{t['muted']}" font-size="14" class="sans">Author — Open-source AI visual design skill &amp; 80-rule anti-slop linter</text>
    <text x="1152" y="194" text-anchor="end" fill="{t['accent']}" font-size="12.5" class="mono">github.com/QuamarAbrar/MasterVisuals</text>
  </g>
  <line x1="48" y1="230" x2="1152" y2="230" stroke="{t['hairline']}" stroke-width="1"/>

  <!-- Row 03: PW Scout -->
  <g class="settle">
    <text x="48" y="282" fill="{t['muted']}" font-size="13" class="mono">2025–26</text>
    <text x="168" y="282" fill="{t['ink']}" font-size="18" font-weight="600" letter-spacing="-0.3" class="sans">PW Scout</text>
    <text x="396" y="282" fill="{t['muted']}" font-size="14" class="sans">UI/UX &amp; IA — Cognitive-load-calibrated hiring architecture &amp; HUNTER AI assessment flows</text>
    <text x="1152" y="282" text-anchor="end" fill="{t['accent']}" font-size="12.5" class="mono">pwskills.com</text>
  </g>
  <line x1="48" y1="318" x2="1152" y2="318" stroke="{t['hairline']}" stroke-width="1"/>
</svg>'''


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for old in ASSETS_DIR.glob("hero-*.svg"):
        old.unlink()
    for old in ASSETS_DIR.glob("works-*.svg"):
        old.unlink()
    for mode, theme in THEMES.items():
        (ASSETS_DIR / f"header-{mode}.svg").write_text(build_header(theme), encoding="utf-8")
        (ASSETS_DIR / f"index-{mode}.svg").write_text(build_index(theme), encoding="utf-8")
    print("Generated minimalist editorial header & index SVGs (dark & light).")


if __name__ == "__main__":
    main()
