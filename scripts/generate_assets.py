#!/usr/bin/env python3
"""Generate Midnight Luxe (dark) & Architectural Atelier (light) kinetic SVGs."""
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "dark": {
        "bg": "#0D0D12",
        "card": "#14141C",
        "card_inner": "#1A1A24",
        "ink": "#FAF8F5",
        "ink_muted": "#9A9AA6",
        "border": "#2A2834",
        "accent": "#C9A84C",       # Brushed Champagne
        "accent_soft": "#C9A84C22",
        "secondary": "#E07A5F",    # Warm Terracotta Glow
        "glow_a": "#C9A84C",
        "glow_b": "#3B3355",
    },
    "light": {
        "bg": "#EAE6DF",
        "card": "#F4F1EB",
        "card_inner": "#FAF8F3",
        "ink": "#1C1B1A",
        "ink_muted": "#6F6A63",
        "border": "#D6D0C6",
        "accent": "#A84B2B",       # Muted Terracotta
        "accent_soft": "#A84B2B1A",
        "secondary": "#9E7B2F",    # Warm Brass
        "glow_a": "#A84B2B",
        "glow_b": "#D8CEBE",
    },
}

FONT_SANS = "'Plus Jakarta Sans', 'Manrope', 'Neue Haas Grotesk', system-ui, -apple-system, sans-serif"
FONT_SERIF = "'Instrument Serif', 'Cormorant Garamond', 'Playfair Display', Georgia, serif"
FONT_MONO = "'IBM Plex Mono', 'JetBrains Mono', ui-monospace, monospace"


def build_hero(t: dict[str, str]) -> str:
    """Build 1200x420 Midnight Luxe / Architectural Atelier Hero SVG."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 420" width="1200" height="420" role="img" aria-label="Quamar Abrar — Design Engineer and UI/UX Designer">
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .serif {{ font-family: {FONT_SERIF}; }}
    .mono {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}
    .rise-1 {{ animation: rise 0.8s cubic-bezier(0.16, 1, 0.3, 1) both; }}
    .rise-2 {{ animation: rise 0.8s cubic-bezier(0.16, 1, 0.3, 1) 0.1s both; }}
    .rise-3 {{ animation: rise 0.8s cubic-bezier(0.16, 1, 0.3, 1) 0.2s both; }}
    @keyframes rise {{
      from {{ opacity: 0.96; transform: translateY(12px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .rise-1, .rise-2, .rise-3 {{ animation: none; opacity: 1; transform: none; }}
    }}
  </style>

  <defs>
    <radialGradient id="ambient-glow" cx="78%" cy="35%" r="55%">
      <stop offset="0%" stop-color="{t['glow_a']}" stop-opacity="0.16"/>
      <stop offset="55%" stop-color="{t['glow_b']}" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="{t['bg']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="card-sheen" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.35"/>
      <stop offset="45%" stop-color="{t['border']}" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0.18"/>
    </linearGradient>
    <linearGradient id="glint-sweep" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['accent']}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="pass-clip">
      <rect x="852" y="96" width="256" height="272" rx="18"/>
    </clipPath>
  </defs>

  <!-- Outer Editorial Canvas -->
  <rect width="1200" height="420" rx="20" fill="{t['bg']}"/>
  <rect width="1200" height="420" rx="20" fill="url(#ambient-glow)"/>
  <rect x="1" y="1" width="1198" height="418" rx="19" fill="none" stroke="{t['border']}" stroke-width="1"/>

  <!-- Subtle Architectural Arcs -->
  <circle cx="980" cy="230" r="190" fill="none" stroke="{t['border']}" stroke-width="1" stroke-dasharray="2 6" opacity="0.7"/>
  <circle cx="980" cy="230" r="245" fill="none" stroke="{t['border']}" stroke-width="1" opacity="0.45"/>

  <!-- Top Editorial Eyebrow -->
  <g class="rise-1">
    <circle cx="64" cy="58" r="4" fill="{t['accent']}">
      <animate attributeName="opacity" values="1;0.4;1" dur="2.8s" repeatCount="indefinite"/>
    </circle>
    <circle cx="64" cy="58" r="4" fill="none" stroke="{t['accent']}" stroke-width="1">
      <animate attributeName="r" values="4;12" dur="2.8s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.7;0" dur="2.8s" repeatCount="indefinite"/>
    </circle>
    <text x="80" y="62" fill="{t['ink_muted']}" font-size="11.5" letter-spacing="1.8" class="mono">BENGALURU, IN · DESIGN &amp; PRODUCT ARCHITECTURE</text>
  </g>

  <!-- Main Typographic Lockup -->
  <g class="rise-2">
    <text x="60" y="162" fill="{t['ink']}" font-size="76" font-weight="800" letter-spacing="-2.6" class="sans">Quamar Abrar</text>
    <text x="62" y="218" fill="{t['accent']}" font-size="34" font-style="italic" class="serif">Founding Design Engineer at Lireons · UI/UX Designer at PhysicsWallah</text>
    <text x="62" y="264" fill="{t['ink_muted']}" font-size="15" class="sans">Crafting tactile digital instruments, cognitive-first information architecture, and zero-slop interfaces.</text>
  </g>

  <!-- Bottom Editorial Pills -->
  <g class="rise-3">
    <line x1="62" y1="306" x2="770" y2="306" stroke="{t['border']}" stroke-width="1"/>

    <rect x="62" y="330" width="164" height="38" rx="19" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    <circle cx="84" cy="349" r="3.5" fill="{t['accent']}"/>
    <text x="98" y="353" fill="{t['ink']}" font-size="12" font-weight="600" class="mono">lireons.com</text>

    <rect x="242" y="330" width="196" height="38" rx="19" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    <circle cx="264" cy="349" r="3.5" fill="{t['secondary']}"/>
    <text x="278" y="353" fill="{t['ink']}" font-size="12" font-weight="600" class="mono">quamarabrar.xyz</text>

    <rect x="454" y="330" width="182" height="38" rx="19" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    <circle cx="476" cy="349" r="3.5" fill="{t['ink_muted']}"/>
    <text x="490" y="353" fill="{t['ink']}" font-size="12" font-weight="600" class="mono">MasterVisuals</text>
  </g>

  <!-- Right: Floating Atelier Studio Pass -->
  <circle cx="980" cy="34" r="4.5" fill="{t['card']}" stroke="{t['accent']}" stroke-width="1.5"/>
  <g>
    <animateTransform
      attributeName="transform"
      type="rotate"
      values="-1.6 980 34; 1.6 980 34; -1.6 980 34"
      keyTimes="0; 0.5; 1"
      calcMode="spline"
      keySplines="0.45 0.05 0.55 0.95; 0.45 0.05 0.55 0.95"
      dur="8s"
      repeatCount="indefinite"/>

    <!-- Minimal Ribbon Lanyard -->
    <line x1="980" y1="38" x2="980" y2="88" stroke="{t['accent']}" stroke-width="2" opacity="0.8"/>
    <rect x="968" y="84" width="24" height="12" rx="4" fill="{t['card_inner']}" stroke="{t['accent']}" stroke-width="1.2"/>

    <!-- Atelier Pass Card -->
    <rect x="852" y="96" width="256" height="272" rx="18" fill="{t['card']}" stroke="url(#card-sheen)" stroke-width="1.5"/>

    <!-- Subtle Sweeping Specular Glint -->
    <g clip-path="url(#pass-clip)">
      <rect x="650" y="96" width="120" height="272" fill="url(#glint-sweep)" transform="skewX(-18)">
        <animate attributeName="x" values="620;1220;1220" keyTimes="0;0.45;1" dur="6s" repeatCount="indefinite"/>
      </rect>
    </g>

    <text x="876" y="128" fill="{t['accent']}" font-size="10.5" letter-spacing="1.6" class="mono">ATELIER PASS · 2026</text>
    <text x="1084" y="128" text-anchor="end" fill="{t['ink_muted']}" font-size="10.5" class="mono">001</text>
    <line x1="876" y1="142" x2="1084" y2="142" stroke="{t['border']}" stroke-width="1"/>

    <!-- Arched Monogram Medallion -->
    <rect x="926" y="160" width="108" height="114" rx="54" fill="{t['card_inner']}" stroke="{t['border']}" stroke-width="1"/>
    <circle cx="964" cy="218" r="21" fill="none" stroke="{t['ink']}" stroke-width="2.2"/>
    <line x1="977" y1="231" x2="991" y2="245" stroke="{t['accent']}" stroke-width="2.6" stroke-linecap="round"/>
    <path d="M990,238 L1004,196 L1018,238 M995,224 H1013" fill="none" stroke="{t['accent']}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>

    <line x1="876" y1="294" x2="1084" y2="294" stroke="{t['border']}" stroke-width="1"/>
    <text x="876" y="320" fill="{t['ink']}" font-size="16" font-weight="700" class="sans">Quamar Abrar</text>
    <text x="876" y="342" fill="{t['ink_muted']}" font-size="13" font-style="italic" class="serif">Design Engineer &amp; UI/UX</text>
  </g>
</svg>'''


def build_systems(t: dict[str, str]) -> str:
    """Build 1200x340 3-Card Tactile Editorial Showcase SVG."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 340" width="1200" height="340" role="img" aria-label="Selected Works: Lireons, PW Scout, and MasterVisuals">
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .serif {{ font-family: {FONT_SERIF}; }}
    .mono {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}
    .card-enter {{ animation: rise 0.75s cubic-bezier(0.16, 1, 0.3, 1) both; }}
    @keyframes rise {{
      from {{ opacity: 0.96; transform: translateY(10px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .card-enter {{ animation: none; opacity: 1; transform: none; }}
    }}
  </style>

  <rect width="1200" height="340" fill="none"/>

  <!-- Card 01: Lireons -->
  <g class="card-enter">
    <rect x="0" y="8" width="384" height="324" rx="18" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="28" y="44" fill="{t['accent']}" font-size="11" letter-spacing="1.6" class="mono">01 · VENTURE</text>

    <!-- Live Status Ping -->
    <circle cx="348" cy="40" r="4" fill="{t['accent']}"/>
    <circle cx="348" cy="40" r="4" fill="none" stroke="{t['accent']}" stroke-width="1.2">
      <animate attributeName="r" values="4;13" dur="2.6s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.8;0" dur="2.6s" repeatCount="indefinite"/>
    </circle>

    <text x="28" y="88" fill="{t['ink']}" font-size="26" font-weight="800" letter-spacing="-0.6" class="sans">Lireons</text>
    <text x="28" y="116" fill="{t['ink_muted']}" font-size="18" font-style="italic" class="serif">Founding Member &amp; Design Engineer</text>
    <line x1="28" y1="138" x2="356" y2="138" stroke="{t['border']}" stroke-width="1"/>

    <rect x="28" y="156" width="328" height="36" rx="10" fill="{t['card_inner']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="44" y="179" fill="{t['ink']}" font-size="12" class="mono">Direct Razorpay Checkout</text>

    <rect x="28" y="202" width="328" height="36" rx="10" fill="{t['card_inner']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="44" y="225" fill="{t['ink']}" font-size="12" class="mono">Custom Domains · Auto SSL</text>

    <rect x="28" y="248" width="328" height="36" rx="10" fill="{t['card_inner']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="44" y="271" fill="{t['ink']}" font-size="12" class="mono">In-Lesson Code Runner</text>

    <text x="28" y="310" fill="{t['accent']}" font-size="11.5" class="mono">lireons.com →</text>
  </g>

  <!-- Card 02: PW Scout -->
  <g class="card-enter">
    <rect x="408" y="8" width="384" height="324" rx="18" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="436" y="44" fill="{t['accent']}" font-size="11" letter-spacing="1.6" class="mono">02 · PRODUCT &amp; IA</text>
    <text x="764" y="44" text-anchor="end" fill="{t['ink_muted']}" font-size="10.5" class="mono">PHYSICSWALLAH</text>

    <text x="436" y="88" fill="{t['ink']}" font-size="26" font-weight="800" letter-spacing="-0.6" class="sans">PW Scout</text>
    <text x="436" y="116" fill="{t['ink_muted']}" font-size="18" font-style="italic" class="serif">UI/UX Designer · Cognitive Flows</text>
    <line x1="436" y1="138" x2="764" y2="138" stroke="{t['border']}" stroke-width="1"/>

    <!-- Curved Kinetic Flow Diagram -->
    <rect x="436" y="156" width="328" height="114" rx="12" fill="{t['card_inner']}" stroke="{t['border']}" stroke-width="1"/>
    <path d="M510,213 C532,213 534,213 552,213" fill="none" stroke="{t['border']}" stroke-width="1.5"/>
    <path d="M636,213 C656,213 656,188 674,188" fill="none" stroke="{t['border']}" stroke-width="1.5"/>
    <path d="M636,213 C656,213 656,238 674,238" fill="none" stroke="{t['border']}" stroke-width="1.5"/>

    <path d="M510,213 C532,213 534,213 552,213 M636,213 C656,213 656,188 674,188" fill="none" stroke="{t['accent']}" stroke-width="1.8" stroke-dasharray="12 10">
      <animate attributeName="stroke-dashoffset" values="22;0" dur="1.6s" repeatCount="indefinite"/>
    </path>
    <path d="M636,213 C656,213 656,238 674,238" fill="none" stroke="{t['secondary']}" stroke-width="1.8" stroke-dasharray="10 8">
      <animate attributeName="stroke-dashoffset" values="18;0" dur="2s" repeatCount="indefinite"/>
    </path>

    <rect x="450" y="197" width="60" height="32" rx="8" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="480" y="217" text-anchor="middle" fill="{t['ink']}" font-size="10" class="mono">Search</text>

    <rect x="552" y="189" width="84" height="48" rx="10" fill="{t['card']}" stroke="{t['accent']}" stroke-width="1.2"/>
    <text x="594" y="210" text-anchor="middle" fill="{t['ink']}" font-size="10" font-weight="600" class="mono">HUNTER AI</text>
    <text x="594" y="226" text-anchor="middle" fill="{t['accent']}" font-size="9.5" class="mono">10% Gate</text>

    <rect x="674" y="173" width="76" height="28" rx="8" fill="{t['card']}" stroke="{t['accent']}" stroke-width="1"/>
    <text x="712" y="191" text-anchor="middle" fill="{t['ink']}" font-size="9.5" class="mono">Interview</text>

    <rect x="674" y="224" width="76" height="28" rx="8" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="712" y="242" text-anchor="middle" fill="{t['ink_muted']}" font-size="9.5" class="mono">PWSkills</text>

    <text x="436" y="310" fill="{t['ink_muted']}" font-size="11.5" class="mono">Hick's Law · Salary-Tiered Routing</text>
  </g>

  <!-- Card 03: MasterVisuals -->
  <g class="card-enter">
    <rect x="816" y="8" width="384" height="324" rx="18" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="844" y="44" fill="{t['accent']}" font-size="11" letter-spacing="1.6" class="mono">03 · OPEN SOURCE</text>
    <text x="1172" y="44" text-anchor="end" fill="{t['ink_muted']}" font-size="10.5" class="mono">MIT</text>

    <text x="844" y="88" fill="{t['ink']}" font-size="26" font-weight="800" letter-spacing="-0.6" class="sans">MasterVisuals</text>
    <text x="844" y="116" fill="{t['ink_muted']}" font-size="18" font-style="italic" class="serif">Anti-Slop Visual Design Skill</text>
    <line x1="844" y1="138" x2="1172" y2="138" stroke="{t['border']}" stroke-width="1"/>

    <rect x="844" y="156" width="328" height="72" rx="12" fill="{t['card_inner']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="860" y="182" fill="{t['ink_muted']}" font-size="10" letter-spacing="1" class="mono">CLAUDE · GEMINI · CODEX</text>
    <text x="860" y="208" fill="{t['ink']}" font-size="11.5" class="mono">$ npx skills add QuamarAbrar/MasterVisuals</text>
    <rect x="1152" y="197" width="6" height="13" rx="1" fill="{t['accent']}">
      <animate attributeName="opacity" values="1;0.15;1" dur="1.2s" repeatCount="indefinite"/>
    </rect>

    <text x="844" y="256" fill="{t['ink']}" font-size="12" class="mono">6 Awwwards Presets · OKLCH Physics</text>
    <text x="844" y="278" fill="{t['ink_muted']}" font-size="12" class="mono">80-Rule Constitution · slop_audit.py</text>
    <text x="844" y="310" fill="{t['accent']}" font-size="11.5" class="mono">github.com/QuamarAbrar/MasterVisuals →</text>
  </g>
</svg>'''


def build_orbit(t: dict[str, str]) -> str:
    """Build 1200x260 Editorial Craft & Stack Orbit SVG."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 260" width="1200" height="260" role="img" aria-label="Core Craft and Stack Orbit">
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .serif {{ font-family: {FONT_SERIF}; }}
    .mono {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}
  </style>

  <rect width="1200" height="260" rx="18" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <line x1="420" y1="24" x2="420" y2="236" stroke="{t['border']}" stroke-width="1"/>

  <!-- Left: Minimalist Orbital Stack -->
  <text x="32" y="42" fill="{t['accent']}" font-size="11" letter-spacing="1.6" class="mono">STACK ORBIT</text>
  <g transform="translate(210, 142)">
    <circle r="78" fill="none" stroke="{t['border']}" stroke-width="1" stroke-dasharray="3 5"/>
    <circle r="50" fill="none" stroke="{t['border']}" stroke-width="1"/>
    <circle r="20" fill="{t['card_inner']}" stroke="{t['accent']}" stroke-width="1.2"/>
    <text x="0" y="4" text-anchor="middle" fill="{t['ink']}" font-size="9.5" font-weight="600" class="mono">CRAFT</text>

    <g>
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="24s" repeatCount="indefinite"/>
      <circle cx="78" cy="0" r="4" fill="{t['accent']}"/>
      <rect x="86" y="-11" width="70" height="22" rx="11" fill="{t['card_inner']}" stroke="{t['accent']}" stroke-width="1"/>
      <text x="121" y="3" text-anchor="middle" fill="{t['ink']}" font-size="9.5" class="mono">REACT / TS</text>

      <circle cx="-78" cy="0" r="4" fill="{t['secondary']}"/>
      <rect x="-144" y="-11" width="58" height="22" rx="11" fill="{t['card_inner']}" stroke="{t['secondary']}" stroke-width="1"/>
      <text x="-115" y="3" text-anchor="middle" fill="{t['ink']}" font-size="9.5" class="mono">OKLCH</text>
    </g>

    <g>
      <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="16s" repeatCount="indefinite"/>
      <circle cx="0" cy="-50" r="3.5" fill="{t['ink']}"/>
      <rect x="-32" y="-76" width="64" height="20" rx="10" fill="{t['card_inner']}" stroke="{t['border']}" stroke-width="1"/>
      <text x="0" y="-63" text-anchor="middle" fill="{t['ink']}" font-size="9.5" class="mono">GSAP 3</text>
    </g>
  </g>

  <!-- Right: 4-Pillar Editorial Matrix -->
  <text x="456" y="42" fill="{t['accent']}" font-size="11" letter-spacing="1.6" class="mono">DISCIPLINES</text>
  <line x1="456" y1="142" x2="1164" y2="142" stroke="{t['border']}" stroke-width="1"/>
  <line x1="810" y1="56" x2="810" y2="230" stroke="{t['border']}" stroke-width="1"/>

  <text x="468" y="82" fill="{t['ink']}" font-size="17" font-weight="700" class="sans">UI/UX &amp; Information Architecture</text>
  <text x="468" y="106" fill="{t['ink_muted']}" font-size="15" font-style="italic" class="serif">Hick's Law flows, Excalidraw systems, UX copywriting</text>

  <text x="836" y="82" fill="{t['ink']}" font-size="17" font-weight="700" class="sans">Design Engineering &amp; Motion</text>
  <text x="836" y="106" fill="{t['ink_muted']}" font-size="15" font-style="italic" class="serif">GPU-composited choreography, interactive micro-UIs</text>

  <text x="468" y="178" fill="{t['ink']}" font-size="17" font-weight="700" class="sans">Creator Commerce Infrastructure</text>
  <text x="468" y="202" fill="{t['ink_muted']}" font-size="15" font-style="italic" class="serif">Direct Razorpay, custom SSL domains, code runners</text>

  <text x="836" y="178" fill="{t['ink']}" font-size="17" font-weight="700" class="sans">Anti-Slop Visual Systems</text>
  <text x="836" y="202" fill="{t['ink_muted']}" font-size="15" font-style="italic" class="serif">Perceptual OKLCH palettes &amp; static quality gates</text>
</svg>'''


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for mode, theme in THEMES.items():
        (ASSETS_DIR / f"hero-{mode}.svg").write_text(build_hero(theme), encoding="utf-8")
        (ASSETS_DIR / f"systems-{mode}.svg").write_text(build_systems(theme), encoding="utf-8")
        (ASSETS_DIR / f"orbit-{mode}.svg").write_text(build_orbit(theme), encoding="utf-8")
    print("Regenerated Midnight Luxe & Architectural Atelier SVGs.")


if __name__ == "__main__":
    main()
