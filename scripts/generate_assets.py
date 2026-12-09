#!/usr/bin/env python3
"""Generate dual-theme kinetic SVG components for @QuamarAbrar's GitHub Profile."""
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "dark": {
        "bg": "#0C0D12",
        "surface": "#13151D",
        "surface_alt": "#181B25",
        "ink": "#FAF8F5",
        "ink_muted": "#9A9AA6",
        "hairline": "#252836",
        "grid": "#171A24",
        "vermilion": "#FF4D2D",
        "champagne": "#D4AF37",
        "pass_bg": "#151720",
        "pass_edge": "#2B2F40",
    },
    "light": {
        "bg": "#F5F3EE",
        "surface": "#ECE8E0",
        "surface_alt": "#E5E0D6",
        "ink": "#1A1918",
        "ink_muted": "#66615A",
        "hairline": "#D3CEC4",
        "grid": "#E7E3DA",
        "vermilion": "#D9381E",
        "champagne": "#B08922",
        "pass_bg": "#EFECE5",
        "pass_edge": "#C9C3B8",
    },
}

FONT_SANS = "'Archivo Black', 'Syne', 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif"
FONT_SERIF = "'Instrument Serif', 'Cormorant Garamond', Georgia, serif"
FONT_MONO = "'JetBrains Mono', 'IBM Plex Mono', 'SFMono-Regular', ui-monospace, monospace"


def corner_brackets(x: int, y: int, w: int, h: int, color: str, size: int = 8) -> str:
    """Return 4 precision L-brackets framing a rectangle."""
    x2, y2 = x + w, y + h
    return (
        f'<path d="M{x},{y+size} V{y} H{x+size} '
        f'M{x2-size},{y} H{x2} V{y+size} '
        f'M{x},{y2-size} V{y2} H{x+size} '
        f'M{x2-size},{y2} H{x2} V{y2-size}" '
        f'fill="none" stroke="{color}" stroke-width="1.25"/>'
    )


def build_hero(t: dict[str, str]) -> str:
    """Build 1200x440 Hero SVG with drafting grid, staggered type, and swinging Studio Pass."""
    grid_lines = []
    for gx in range(80, 1200, 80):
        grid_lines.append(f'<line x1="{gx}" y1="0" x2="{gx}" y2="440" stroke="{t["grid"]}" stroke-width="1"/>')
    for gy in range(80, 440, 80):
        grid_lines.append(f'<line x1="0" y1="{gy}" x2="1200" y2="{gy}" stroke="{t["grid"]}" stroke-width="1"/>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 440" width="1200" height="440" role="img" aria-label="Quamar Abrar — Design Engineer and Product Architect">
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .serif {{ font-family: {FONT_SERIF}; }}
    .mono {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}
    .enter-1 {{ animation: rise 0.75s cubic-bezier(0.16, 1, 0.3, 1) both; }}
    .enter-2 {{ animation: rise 0.75s cubic-bezier(0.16, 1, 0.3, 1) 0.08s both; }}
    .enter-3 {{ animation: rise 0.75s cubic-bezier(0.16, 1, 0.3, 1) 0.16s both; }}
    .enter-4 {{ animation: rise 0.75s cubic-bezier(0.16, 1, 0.3, 1) 0.24s both; }}
    @keyframes rise {{
      from {{ opacity: 0.96; transform: translateY(14px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .enter-1, .enter-2, .enter-3, .enter-4 {{ animation: none; opacity: 1; transform: none; }}
    }}
  </style>

  <defs>
    <clipPath id="pass-clip">
      <rect x="876" y="108" width="236" height="276" rx="4"/>
    </clipPath>
  </defs>

  <!-- Base Surface & Architectural Grid -->
  <rect width="1200" height="440" fill="{t['bg']}"/>
  {''.join(grid_lines)}

  <!-- Outer Frame & Vertical Split Hairline -->
  <rect x="20" y="20" width="1160" height="400" fill="none" stroke="{t['hairline']}" stroke-width="1"/>
  <line x1="812" y1="20" x2="812" y2="420" stroke="{t['hairline']}" stroke-width="1"/>
  <line x1="20" y1="322" x2="812" y2="322" stroke="{t['hairline']}" stroke-width="1"/>
  {corner_brackets(20, 20, 1160, 400, t['champagne'], 12)}

  <!-- Top Telemetry Bar -->
  <g class="enter-1">
    <circle cx="56" cy="54" r="4" fill="{t['vermilion']}">
      <animate attributeName="opacity" values="1;0.35;1" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <circle cx="56" cy="54" r="4" fill="none" stroke="{t['vermilion']}" stroke-width="1.2">
      <animate attributeName="r" values="4;11" dur="2.2s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.8;0" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <text x="72" y="58" fill="{t['ink_muted']}" font-size="11" letter-spacing="1.6" class="mono">LIVE // BENGALURU, IN · 12.9716° N, 77.5946° E</text>
    <text x="784" y="58" text-anchor="end" fill="{t['champagne']}" font-size="11" letter-spacing="1.4" class="mono">00 // PROFILE_V2.6</text>
  </g>

  <!-- Primary Typography Block -->
  <g class="enter-2">
    <text x="52" y="128" fill="{t['vermilion']}" font-size="12" letter-spacing="2.2" class="mono">FOUNDING DESIGN ENGINEER · PRODUCT ARCHITECT</text>
    <text x="50" y="206" fill="{t['ink']}" font-size="74" font-weight="900" letter-spacing="-2.5" class="sans">QUAMAR ABRAR</text>
  </g>

  <g class="enter-3">
    <text x="54" y="254" fill="{t['ink']}" font-size="29" font-style="italic" class="serif">Founding Member at Lireons · UI/UX &amp; Frontend at PhysicsWallah</text>
    <text x="54" y="290" fill="{t['ink_muted']}" font-size="13" letter-spacing="0.3" class="mono">Engineering tactile web instruments, high-clarity IA, and zero-slop design systems.</text>
  </g>

  <!-- Bottom Bracketed Metadata Cells -->
  <g class="enter-4">
    {corner_brackets(52, 342, 232, 56, t['hairline'], 7)}
    <text x="66" y="363" fill="{t['ink_muted']}" font-size="10" letter-spacing="1.4" class="mono">01 // VENTURE</text>
    <text x="66" y="384" fill="{t['ink']}" font-size="13" font-weight="700" class="mono">LIREONS.COM</text>

    {corner_brackets(300, 342, 232, 56, t['hairline'], 7)}
    <text x="314" y="363" fill="{t['ink_muted']}" font-size="10" letter-spacing="1.4" class="mono">02 // PRODUCT</text>
    <text x="314" y="384" fill="{t['ink']}" font-size="13" font-weight="700" class="mono">PW SCOUT · PWSKILLS</text>

    {corner_brackets(548, 342, 236, 56, t['hairline'], 7)}
    <text x="562" y="363" fill="{t['ink_muted']}" font-size="10" letter-spacing="1.4" class="mono">03 // PORTFOLIO</text>
    <text x="562" y="384" fill="{t['champagne']}" font-size="13" font-weight="700" class="mono">QUAMARABRAR.XYZ</text>
  </g>

  <!-- Right Pane: Physics-Damped Swinging Founder Studio Pass -->
  <text x="840" y="58" fill="{t['ink_muted']}" font-size="10" letter-spacing="1.5" class="mono">// CREDENTIAL_NODE</text>
  <circle cx="994" cy="36" r="5" fill="{t['surface_alt']}" stroke="{t['champagne']}" stroke-width="1.5"/>

  <g>
    <animateTransform
      attributeName="transform"
      type="rotate"
      values="-2.4 994 36; 2.4 994 36; -2.4 994 36"
      keyTimes="0; 0.5; 1"
      calcMode="spline"
      keySplines="0.45 0.05 0.55 0.95; 0.45 0.05 0.55 0.95"
      dur="7.5s"
      repeatCount="indefinite"/>

    <!-- Lanyard Strap & Clasp -->
    <line x1="990" y1="38" x2="990" y2="96" stroke="{t['champagne']}" stroke-width="2"/>
    <line x1="998" y1="38" x2="998" y2="96" stroke="{t['vermilion']}" stroke-width="2"/>
    <rect x="980" y="92" width="28" height="16" rx="2" fill="{t['surface_alt']}" stroke="{t['champagne']}" stroke-width="1.2"/>

    <!-- Studio Pass Card -->
    <rect x="876" y="108" width="236" height="276" rx="4" fill="{t['pass_bg']}" stroke="{t['pass_edge']}" stroke-width="1.25"/>
    {corner_brackets(884, 116, 220, 260, t['champagne'], 6)}

    <!-- Pass Header -->
    <text x="896" y="138" fill="{t['vermilion']}" font-size="10" letter-spacing="1.6" class="mono">STUDIO PASS // 2026</text>
    <text x="1092" y="138" text-anchor="end" fill="{t['ink_muted']}" font-size="10" class="mono">ID-001</text>
    <line x1="896" y1="150" x2="1092" y2="150" stroke="{t['hairline']}" stroke-width="1"/>

    <!-- Geometric QA Vector Monogram -->
    <rect x="942" y="172" width="104" height="104" fill="{t['surface']}" stroke="{t['hairline']}" stroke-width="1"/>
    <circle cx="980" cy="224" r="24" fill="none" stroke="{t['ink']}" stroke-width="2.5"/>
    <line x1="994" y1="238" x2="1010" y2="254" stroke="{t['vermilion']}" stroke-width="3"/>
    <path d="M1006,248 L1022,200 L1038,248 M1012,232 H1032" fill="none" stroke="{t['champagne']}" stroke-width="2.5" stroke-linejoin="round"/>

    <!-- Continuous Laser Scanline inside Pass -->
    <g clip-path="url(#pass-clip)">
      <line x1="876" y1="112" x2="1112" y2="112" stroke="{t['vermilion']}" stroke-width="1.5" opacity="0.65">
        <animate attributeName="y1" values="112;378;112" dur="4.2s" repeatCount="indefinite"/>
        <animate attributeName="y2" values="112;378;112" dur="4.2s" repeatCount="indefinite"/>
      </line>
    </g>

    <!-- Pass Footer Details -->
    <line x1="896" y1="296" x2="1092" y2="296" stroke="{t['hairline']}" stroke-width="1"/>
    <text x="896" y="320" fill="{t['ink']}" font-size="14" font-weight="800" letter-spacing="-0.3" class="sans">QUAMAR ABRAR</text>
    <text x="896" y="340" fill="{t['ink_muted']}" font-size="10" letter-spacing="1.1" class="mono">FOUNDING DESIGN ENG</text>
    <text x="896" y="362" fill="{t['champagne']}" font-size="10" letter-spacing="1.2" class="mono">BLR · 12.97°N · VERIFIED</text>
  </g>
</svg>'''


def build_systems(t: dict[str, str]) -> str:
    """Build 1200x320 3-card architectural showcase SVG."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 320" width="1200" height="320" role="img" aria-label="Systems Architecture: Lireons, PW Scout, and MasterVisuals">
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .serif {{ font-family: {FONT_SERIF}; }}
    .mono {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}
    .fade-in {{ animation: appear 0.7s cubic-bezier(0.16, 1, 0.3, 1) both; }}
    @keyframes appear {{
      from {{ opacity: 0.96; transform: translateY(10px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .fade-in {{ animation: none; opacity: 1; transform: none; }}
    }}
  </style>

  <rect width="1200" height="320" fill="{t['bg']}"/>
  <rect x="20" y="16" width="1160" height="288" fill="{t['surface']}" stroke="{t['hairline']}" stroke-width="1"/>
  <line x1="406" y1="16" x2="406" y2="304" stroke="{t['hairline']}" stroke-width="1"/>
  <line x1="793" y1="16" x2="793" y2="304" stroke="{t['hairline']}" stroke-width="1"/>

  <!-- Column 01: LIREONS -->
  <g class="fade-in">
    {corner_brackets(36, 32, 354, 256, t['champagne'], 8)}
    <text x="54" y="60" fill="{t['vermilion']}" font-size="11" letter-spacing="1.6" class="mono">01 // LIREONS</text>

    <!-- Radar Ping Indicator -->
    <circle cx="358" cy="56" r="4" fill="{t['vermilion']}"/>
    <circle cx="358" cy="56" r="4" fill="none" stroke="{t['vermilion']}" stroke-width="1.2">
      <animate attributeName="r" values="4;14" dur="2.4s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.85;0" dur="2.4s" repeatCount="indefinite"/>
    </circle>
    <text x="336" y="60" text-anchor="end" fill="{t['ink_muted']}" font-size="10" class="mono">PROD</text>

    <text x="54" y="100" fill="{t['ink']}" font-size="22" font-weight="800" letter-spacing="-0.5" class="sans">Creator Academy Infra</text>
    <text x="54" y="124" fill="{t['ink_muted']}" font-size="15" font-style="italic" class="serif">Founding Member &amp; Design Engineer</text>
    <line x1="54" y1="142" x2="372" y2="142" stroke="{t['hairline']}" stroke-width="1"/>

    <text x="54" y="170" fill="{t['ink']}" font-size="11.5" class="mono">[+] Direct Razorpay Checkout</text>
    <text x="54" y="196" fill="{t['ink']}" font-size="11.5" class="mono">[+] Custom Domains + Auto SSL</text>
    <text x="54" y="222" fill="{t['ink']}" font-size="11.5" class="mono">[+] In-Lesson Live Code Runner</text>
    <text x="54" y="248" fill="{t['champagne']}" font-size="11.5" class="mono">[+] Creator-First Take-Rates</text>
    <text x="54" y="274" fill="{t['ink_muted']}" font-size="10.5" class="mono">URI // lireons.com</text>
  </g>

  <!-- Column 02: PW SCOUT -->
  <g class="fade-in">
    {corner_brackets(422, 32, 355, 256, t['champagne'], 8)}
    <text x="440" y="60" fill="{t['vermilion']}" font-size="11" letter-spacing="1.6" class="mono">02 // PW SCOUT</text>
    <text x="760" y="60" text-anchor="end" fill="{t['ink_muted']}" font-size="10" class="mono">PHYSICSWALLAH</text>

    <text x="440" y="100" fill="{t['ink']}" font-size="22" font-weight="800" letter-spacing="-0.5" class="sans">Cognitive IA &amp; Hiring</text>
    <text x="440" y="124" fill="{t['ink_muted']}" font-size="15" font-style="italic" class="serif">Hick's Law Flows · HUNTER AI Viva</text>
    <line x1="440" y1="142" x2="760" y2="142" stroke="{t['hairline']}" stroke-width="1"/>

    <!-- Animated stroke-dashoffset node-routing diagram -->
    <rect x="440" y="158" width="320" height="84" fill="{t['bg']}" stroke="{t['hairline']}" stroke-width="1"/>
    <path d="M472,200 H556 M606,184 H664 M606,216 H664" fill="none" stroke="{t['hairline']}" stroke-width="1.5"/>
    <path d="M472,200 H556 M606,184 H664" fill="none" stroke="{t['vermilion']}" stroke-width="1.8" stroke-dasharray="14 10">
      <animate attributeName="stroke-dashoffset" values="24;0" dur="1.4s" repeatCount="indefinite"/>
    </path>
    <path d="M606,216 H664" fill="none" stroke="{t['champagne']}" stroke-width="1.8" stroke-dasharray="10 8">
      <animate attributeName="stroke-dashoffset" values="18;0" dur="1.8s" repeatCount="indefinite"/>
    </path>

    <rect x="448" y="186" width="54" height="28" rx="2" fill="{t['surface_alt']}" stroke="{t['ink_muted']}" stroke-width="1"/>
    <text x="475" y="204" text-anchor="middle" fill="{t['ink']}" font-size="9.5" class="mono">SEARCH</text>

    <rect x="546" y="176" width="76" height="48" rx="2" fill="{t['surface_alt']}" stroke="{t['vermilion']}" stroke-width="1.2"/>
    <text x="584" y="197" text-anchor="middle" fill="{t['ink']}" font-size="9.5" font-weight="700" class="mono">HUNTER AI</text>
    <text x="584" y="213" text-anchor="middle" fill="{t['vermilion']}" font-size="9" class="mono">10% GATE</text>

    <rect x="664" y="170" width="88" height="24" rx="2" fill="{t['surface_alt']}" stroke="{t['champagne']}" stroke-width="1"/>
    <text x="708" y="186" text-anchor="middle" fill="{t['ink']}" font-size="9" class="mono">INTERVIEW</text>

    <rect x="664" y="204" width="88" height="24" rx="2" fill="{t['surface_alt']}" stroke="{t['hairline']}" stroke-width="1"/>
    <text x="708" y="220" text-anchor="middle" fill="{t['ink_muted']}" font-size="9" class="mono">PWSKILLS LOOP</text>

    <text x="440" y="274" fill="{t['ink_muted']}" font-size="10.5" class="mono">Public/Curated Tracks · Salary Routing</text>
  </g>

  <!-- Column 03: MASTERVISUALS -->
  <g class="fade-in">
    {corner_brackets(809, 32, 355, 256, t['champagne'], 8)}
    <text x="828" y="60" fill="{t['vermilion']}" font-size="11" letter-spacing="1.6" class="mono">03 // MASTERVISUALS</text>
    <text x="1146" y="60" text-anchor="end" fill="{t['champagne']}" font-size="10" class="mono">OPEN SOURCE</text>

    <text x="828" y="100" fill="{t['ink']}" font-size="22" font-weight="800" letter-spacing="-0.5" class="sans">Anti-Slop Skill Engine</text>
    <text x="828" y="124" fill="{t['ink_muted']}" font-size="15" font-style="italic" class="serif">OKLCH Physics · 80-Rule Constitution</text>
    <line x1="828" y1="142" x2="1146" y2="142" stroke="{t['hairline']}" stroke-width="1"/>

    <!-- CLI Terminal Preview -->
    <rect x="828" y="158" width="318" height="64" fill="{t['bg']}" stroke="{t['hairline']}" stroke-width="1"/>
    <text x="842" y="180" fill="{t['ink_muted']}" font-size="10" class="mono">INSTALL // CLAUDE · GEMINI · CODEX</text>
    <text x="842" y="204" fill="{t['ink']}" font-size="11.5" class="mono">$ npx skills add QuamarAbrar/MasterVisuals</text>
    <rect x="1132" y="193" width="7" height="13" fill="{t['vermilion']}">
      <animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/>
    </rect>

    <text x="828" y="248" fill="{t['ink']}" font-size="11" class="mono">6 Awwwards Presets · slop_audit.py</text>
    <text x="828" y="274" fill="{t['ink_muted']}" font-size="10.5" class="mono">REPO // github.com/QuamarAbrar/MasterVisuals</text>
  </g>
</svg>'''


def build_orbit(t: dict[str, str]) -> str:
    """Build 1200x300 Orbit & 4-cell Engineering Discipline Matrix SVG."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 300" width="1200" height="300" role="img" aria-label="Stack Orbit and Engineering Discipline Matrix">
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}
  </style>

  <rect width="1200" height="300" fill="{t['bg']}"/>
  <rect x="20" y="16" width="1160" height="268" fill="{t['surface']}" stroke="{t['hairline']}" stroke-width="1"/>
  <line x1="460" y1="16" x2="460" y2="284" stroke="{t['hairline']}" stroke-width="1"/>

  <!-- Left Pane: Concentric Orbital Diagram -->
  <text x="44" y="46" fill="{t['ink_muted']}" font-size="10.5" letter-spacing="1.5" class="mono">// STACK_ORBIT</text>
  {corner_brackets(44, 58, 392, 208, t['hairline'], 8)}

  <g transform="translate(240, 162)">
    <circle r="86" fill="none" stroke="{t['hairline']}" stroke-width="1" stroke-dasharray="4 4"/>
    <circle r="56" fill="none" stroke="{t['hairline']}" stroke-width="1"/>
    <circle r="22" fill="{t['bg']}" stroke="{t['champagne']}" stroke-width="1.2"/>
    <text x="0" y="4" text-anchor="middle" fill="{t['ink']}" font-size="10" font-weight="700" class="mono">CORE</text>

    <!-- Outer Orbit: Clockwise -->
    <g>
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="22s" repeatCount="indefinite"/>
      <circle cx="86" cy="0" r="4" fill="{t['vermilion']}"/>
      <rect x="94" y="-11" width="72" height="22" rx="2" fill="{t['bg']}" stroke="{t['vermilion']}" stroke-width="1"/>
      <text x="130" y="3" text-anchor="middle" fill="{t['ink']}" font-size="9.5" class="mono">REACT / TS</text>

      <circle cx="-86" cy="0" r="4" fill="{t['champagne']}"/>
      <rect x="-152" y="-11" width="58" height="22" rx="2" fill="{t['bg']}" stroke="{t['champagne']}" stroke-width="1"/>
      <text x="-123" y="3" text-anchor="middle" fill="{t['ink']}" font-size="9.5" class="mono">OKLCH</text>
    </g>

    <!-- Inner Orbit: Counter-Clockwise -->
    <g>
      <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="15s" repeatCount="indefinite"/>
      <circle cx="0" cy="-56" r="3.5" fill="{t['ink']}"/>
      <rect x="-31" y="-82" width="62" height="20" rx="2" fill="{t['bg']}" stroke="{t['hairline']}" stroke-width="1"/>
      <text x="0" y="-69" text-anchor="middle" fill="{t['ink']}" font-size="9.5" class="mono">GSAP 3</text>
    </g>
  </g>

  <!-- Right Pane: 4-Cell Engineering Discipline Matrix -->
  <text x="488" y="46" fill="{t['ink_muted']}" font-size="10.5" letter-spacing="1.5" class="mono">// ENGINEERING_DISCIPLINE_MATRIX</text>
  <line x1="488" y1="162" x2="1156" y2="162" stroke="{t['hairline']}" stroke-width="1"/>
  <line x1="822" y1="62" x2="822" y2="266" stroke="{t['hairline']}" stroke-width="1"/>

  <!-- Cell 01 -->
  <text x="504" y="92" fill="{t['vermilion']}" font-size="10.5" letter-spacing="1.4" class="mono">01 // DESIGN ENGINEERING</text>
  <text x="504" y="118" fill="{t['ink']}" font-size="16" font-weight="800" class="sans">Tactile Web Instruments</text>
  <text x="504" y="140" fill="{t['ink_muted']}" font-size="11.5" class="mono">GPU-composited motion · Micro-UIs</text>

  <!-- Cell 02 -->
  <text x="844" y="92" fill="{t['vermilion']}" font-size="10.5" letter-spacing="1.4" class="mono">02 // INFORMATION ARCH</text>
  <text x="844" y="118" fill="{t['ink']}" font-size="16" font-weight="800" class="sans">Cognitive Load &amp; Flows</text>
  <text x="844" y="140" fill="{t['ink_muted']}" font-size="11.5" class="mono">Hick's Law · Excalidraw · UX Copy</text>

  <!-- Cell 03 -->
  <text x="504" y="194" fill="{t['champagne']}" font-size="10.5" letter-spacing="1.4" class="mono">03 // CREATOR INFRA</text>
  <text x="504" y="220" fill="{t['ink']}" font-size="16" font-weight="800" class="sans">Commerce &amp; Sandboxes</text>
  <text x="504" y="242" fill="{t['ink_muted']}" font-size="11.5" class="mono">Razorpay · Auto SSL · Code Runners</text>

  <!-- Cell 04 -->
  <text x="844" y="194" fill="{t['champagne']}" font-size="10.5" letter-spacing="1.4" class="mono">04 // ANTI-SLOP QA</text>
  <text x="844" y="220" fill="{t['ink']}" font-size="16" font-weight="800" class="sans">Deterministic Verification</text>
  <text x="844" y="242" fill="{t['ink_muted']}" font-size="11.5" class="mono">OKLCH Tokens · Static Lint · Obscura</text>
</svg>'''


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for mode, theme in THEMES.items():
        (ASSETS_DIR / f"hero-{mode}.svg").write_text(build_hero(theme), encoding="utf-8")
        (ASSETS_DIR / f"systems-{mode}.svg").write_text(build_systems(theme), encoding="utf-8")
        (ASSETS_DIR / f"orbit-{mode}.svg").write_text(build_orbit(theme), encoding="utf-8")
    print("Generated hero, systems, and orbit SVGs (dark & light).")


if __name__ == "__main__":
    main()
