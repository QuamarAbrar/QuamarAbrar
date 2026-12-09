#!/usr/bin/env python3
"""Generate asymmetric Architectural Atelier (light) & Midnight Luxe (dark) SVGs."""
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "dark": {
        "bg": "#0D0D12",
        "ink": "#FAF8F5",
        "ink_muted": "#9A9AA6",
        "hairline": "#25242E",
        "accent": "#C9A84C",
        "secondary": "#E07A5F",
        "watermark": "#FAF8F5",
    },
    "light": {
        "bg": "#EAE6DF",
        "ink": "#1C1B1A",
        "ink_muted": "#6F6A63",
        "hairline": "#D0C9BE",
        "accent": "#A84B2B",
        "secondary": "#8C6D23",
        "watermark": "#1C1B1A",
    },
}

FONT_SANS = "'Plus Jakarta Sans', 'Manrope', system-ui, -apple-system, sans-serif"
FONT_SERIF = "'Instrument Serif', 'Cormorant Garamond', Georgia, serif"
FONT_MONO = "'IBM Plex Mono', 'JetBrains Mono', ui-monospace, monospace"


def grain_defs(uid: str) -> str:
    return f'''<filter id="grain-{uid}" x="0%" y="0%" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="3" stitchTiles="stitch"/>
      <feColorMatrix type="saturate" values="0"/>
    </filter>'''


def build_hero(mode: str, t: dict[str, str]) -> str:
    """Asymmetric 65/35 Editorial Opening with rotating textPath seal and baseline hairlines."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 440" width="1200" height="440" role="img" aria-label="Quamar Abrar — Design Engineer and UI/UX Designer">
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .serif {{ font-family: {FONT_SERIF}; }}
    .mono {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}
    .line-grow {{ transform-origin: top; animation: scaleLine 0.9s cubic-bezier(0.16, 1, 0.3, 1) both; }}
    .rise-1 {{ animation: rise 0.8s cubic-bezier(0.16, 1, 0.3, 1) both; }}
    .rise-2 {{ animation: rise 0.8s cubic-bezier(0.16, 1, 0.3, 1) 0.1s both; }}
    .rise-3 {{ animation: rise 0.8s cubic-bezier(0.16, 1, 0.3, 1) 0.2s both; }}
    @keyframes scaleLine {{
      from {{ transform: scaleY(0.15); opacity: 0.96; }}
      to {{ transform: scaleY(1); opacity: 1; }}
    }}
    @keyframes rise {{
      from {{ opacity: 0.96; transform: translateY(10px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .line-grow, .rise-1, .rise-2, .rise-3 {{ animation: none; opacity: 1; transform: none; }}
    }}
  </style>

  <defs>
    {grain_defs(f"hero-{mode}")}
    <path id="seal-circle-{mode}" d="M 990,220 m -92,0 a 92,92 0 1,1 184,0 a 92,92 0 1,1 -184,0"/>
  </defs>

  <!-- Canvas & Analogue Grain -->
  <rect width="1200" height="440" fill="{t['bg']}"/>
  <rect width="1200" height="440" filter="url(#grain-{f'hero-{mode}'})" opacity="0.035"/>

  <!-- Background Watermark Typography (2.5% opacity) -->
  <text x="58" y="340" fill="{t['watermark']}" opacity="0.028" font-size="220" font-weight="800" letter-spacing="-8" class="sans">ABRAR</text>

  <!-- 5 Subtle Vertical Baseline Hairlines -->
  <line x1="60" y1="0" x2="60" y2="440" stroke="{t['hairline']}" stroke-width="1" opacity="0.55" class="line-grow"/>
  <line x1="310" y1="0" x2="310" y2="440" stroke="{t['hairline']}" stroke-width="1" opacity="0.35" class="line-grow"/>
  <line x1="560" y1="0" x2="560" y2="440" stroke="{t['hairline']}" stroke-width="1" opacity="0.35" class="line-grow"/>
  <line x1="790" y1="0" x2="790" y2="440" stroke="{t['hairline']}" stroke-width="1" opacity="0.85" class="line-grow"/>
  <line x1="1140" y1="0" x2="1140" y2="440" stroke="{t['hairline']}" stroke-width="1" opacity="0.55" class="line-grow"/>

  <!-- Left 65% Editorial Column -->
  <g class="rise-1">
    <circle cx="92" cy="64" r="3.5" fill="{t['accent']}">
      <animate attributeName="opacity" values="1;0.35;1" dur="3s" repeatCount="indefinite"/>
    </circle>
    <text x="108" y="68" fill="{t['ink_muted']}" font-size="12" class="mono">Bengaluru, India · 12.97° N</text>
  </g>

  <g class="rise-2">
    <text x="90" y="178" fill="{t['ink']}" font-size="78" font-weight="800" letter-spacing="-2.8" class="sans">Quamar Abrar</text>
    <text x="92" y="232" fill="{t['accent']}" font-size="38" font-style="italic" class="serif">Design Engineer &amp; UI/UX Architect</text>
  </g>

  <g class="rise-3">
    <text x="92" y="288" fill="{t['ink_muted']}" font-size="15" class="sans">Founding Member &amp; Design Engineer at Lireons. UI/UX Designer at PhysicsWallah.</text>
    <text x="92" y="314" fill="{t['ink_muted']}" font-size="15" class="sans">Shaping cognitive-first product flows, editorial systems, and tactile web craft.</text>

    <line x1="92" y1="354" x2="740" y2="354" stroke="{t['hairline']}" stroke-width="1"/>
    <text x="92" y="388" fill="{t['ink']}" font-size="12.5" class="mono">lireons.com</text>
    <text x="240" y="388" fill="{t['ink_muted']}" font-size="12.5" class="mono">/</text>
    <text x="274" y="388" fill="{t['ink']}" font-size="12.5" class="mono">quamarabrar.xyz</text>
    <text x="454" y="388" fill="{t['ink_muted']}" font-size="12.5" class="mono">/</text>
    <text x="488" y="388" fill="{t['accent']}" font-size="12.5" class="mono">MasterVisuals</text>
  </g>

  <!-- Right 35%: Rotating Circular Editorial Seal & Architectural Arch -->
  <g>
    <!-- Arched Focal Geometry -->
    <path d="M 946,274 L 946,216 A 44,44 0 0,1 1034,216 L 1034,274 Z" fill="none" stroke="{t['hairline']}" stroke-width="1.2"/>
    <circle cx="990" cy="220" r="56" fill="none" stroke="{t['accent']}" stroke-width="1" opacity="0.5"/>
    <circle cx="990" cy="220" r="4" fill="{t['accent']}"/>

    <!-- Rotating Circular textPath Seal -->
    <g>
      <animateTransform attributeName="transform" type="rotate" from="0 990 220" to="360 990 220" dur="28s" repeatCount="indefinite"/>
      <text fill="{t['ink_muted']}" font-size="10.5" letter-spacing="3.2" class="mono">
        <textPath href="#seal-circle-{mode}" startOffset="0%">• DESIGN ENGINEER • UI/UX ARCHITECT • BENGALURU •</textPath>
      </text>
    </g>
  </g>
</svg>'''


def build_works(mode: str, t: dict[str, str]) -> str:
    """Asymmetric 3-Row Editorial Index List separated only by 1px hairlines (zero cards)."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 420" width="1200" height="420" role="img" aria-label="Selected Works: Lireons, PW Job Space, and MasterVisuals">
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .serif {{ font-family: {FONT_SERIF}; }}
    .mono {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}
    .rise {{ animation: rise 0.75s cubic-bezier(0.16, 1, 0.3, 1) both; }}
    @keyframes rise {{
      from {{ opacity: 0.96; transform: translateY(8px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .rise {{ animation: none; opacity: 1; transform: none; }}
    }}
  </style>

  <defs>
    {grain_defs(f"works-{mode}")}
  </defs>

  <rect width="1200" height="420" fill="{t['bg']}"/>
  <rect width="1200" height="420" filter="url(#grain-{f'works-{mode}'})" opacity="0.035"/>

  <!-- Section Title -->
  <text x="60" y="38" fill="{t['ink_muted']}" font-size="11.5" letter-spacing="1.6" class="mono">SELECTED SYSTEMS &amp; ARCHITECTURE</text>
  <line x1="60" y1="54" x2="1140" y2="54" stroke="{t['hairline']}" stroke-width="1"/>

  <!-- Row 01: Lireons -->
  <g class="rise">
    <text x="60" y="102" fill="{t['accent']}" font-size="13" class="mono">01</text>
    <text x="116" y="108" fill="{t['ink']}" font-size="34" font-weight="800" letter-spacing="-1" class="sans">Lireons</text>
    <text x="116" y="138" fill="{t['ink_muted']}" font-size="20" font-style="italic" class="serif">Founding Member &amp; Design Engineer</text>

    <text x="520" y="102" fill="{t['ink']}" font-size="13.5" class="sans">Online academy &amp; creator commerce infrastructure.</text>
    <text x="520" y="128" fill="{t['ink_muted']}" font-size="12" class="mono">Direct Razorpay checkout · Custom SSL domains · In-lesson code runner</text>

    <!-- Minimalist Kinetic Signal Wave (Unboxed) -->
    <path d="M 1020,110 Q 1045,86 1070,110 T 1120,110" fill="none" stroke="{t['hairline']}" stroke-width="1.5"/>
    <path d="M 1020,110 Q 1045,86 1070,110 T 1120,110" fill="none" stroke="{t['accent']}" stroke-width="1.8" stroke-dasharray="24 40">
      <animate attributeName="stroke-dashoffset" values="64;0" dur="2.2s" repeatCount="indefinite"/>
    </path>
    <circle cx="1132" cy="110" r="3" fill="{t['accent']}"/>
  </g>

  <line x1="60" y1="168" x2="1140" y2="168" stroke="{t['hairline']}" stroke-width="1"/>

  <!-- Row 02: PW Job Space -->
  <g class="rise">
    <text x="60" y="216" fill="{t['accent']}" font-size="13" class="mono">02</text>
    <text x="116" y="222" fill="{t['ink']}" font-size="34" font-weight="800" letter-spacing="-1" class="sans">PW Job Space</text>
    <text x="116" y="252" fill="{t['ink_muted']}" font-size="20" font-style="italic" class="serif">UI/UX Designer · PhysicsWallah</text>

    <text x="520" y="216" fill="{t['ink']}" font-size="13.5" class="sans">Hick's Law flows, HUNTER AI viva (10% gate) &amp; salary-tiered routing.</text>
    <text x="520" y="242" fill="{t['ink_muted']}" font-size="12" class="mono">Zero-friction search · Public/curated tracks · pwskills.com recovery</text>

    <!-- Minimalist 2-Branch Flow Path (Unboxed) -->
    <circle cx="1024" cy="224" r="3" fill="{t['ink']}"/>
    <path d="M 1027,224 C 1060,224 1065,206 1110,206" fill="none" stroke="{t['accent']}" stroke-width="1.5" stroke-dasharray="14 10">
      <animate attributeName="stroke-dashoffset" values="24;0" dur="1.8s" repeatCount="indefinite"/>
    </path>
    <path d="M 1027,224 C 1060,224 1065,242 1110,242" fill="none" stroke="{t['secondary']}" stroke-width="1.5" stroke-dasharray="12 10">
      <animate attributeName="stroke-dashoffset" values="22;0" dur="2.2s" repeatCount="indefinite"/>
    </path>
    <circle cx="1114" cy="206" r="3" fill="{t['accent']}"/>
    <circle cx="1114" cy="242" r="3" fill="{t['secondary']}"/>
  </g>

  <line x1="60" y1="282" x2="1140" y2="282" stroke="{t['hairline']}" stroke-width="1"/>

  <!-- Row 03: MasterVisuals -->
  <g class="rise">
    <text x="60" y="330" fill="{t['accent']}" font-size="13" class="mono">03</text>
    <text x="116" y="336" fill="{t['ink']}" font-size="34" font-weight="800" letter-spacing="-1" class="sans">MasterVisuals</text>
    <text x="116" y="366" fill="{t['ink_muted']}" font-size="20" font-style="italic" class="serif">Open-Source Anti-Slop Skill Engine</text>

    <text x="520" y="330" fill="{t['ink']}" font-size="13.5" class="sans">Perceptual OKLCH palettes, 6 Awwwards presets &amp; static linting.</text>
    <text x="520" y="356" fill="{t['accent']}" font-size="12" class="mono">npx skills add QuamarAbrar/MasterVisuals</text>

    <!-- Slow-Rotating Architectural + Marker -->
    <g transform="translate(1110, 338)">
      <g>
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="20s" repeatCount="indefinite"/>
        <line x1="-10" y1="0" x2="10" y2="0" stroke="{t['accent']}" stroke-width="1.4"/>
        <line x1="0" y1="-10" x2="0" y2="10" stroke="{t['accent']}" stroke-width="1.4"/>
      </g>
    </g>
  </g>

  <line x1="60" y1="398" x2="1140" y2="398" stroke="{t['hairline']}" stroke-width="1"/>
</svg>'''


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for old in ASSETS_DIR.glob("systems-*.svg"):
        old.unlink()
    for old in ASSETS_DIR.glob("orbit-*.svg"):
        old.unlink()
    for mode, theme in THEMES.items():
        (ASSETS_DIR / f"hero-{mode}.svg").write_text(build_hero(mode, theme), encoding="utf-8")
        (ASSETS_DIR / f"works-{mode}.svg").write_text(build_works(mode, theme), encoding="utf-8")
    print("Generated asymmetric Architectural Atelier & Midnight Luxe SVGs.")


if __name__ == "__main__":
    main()
