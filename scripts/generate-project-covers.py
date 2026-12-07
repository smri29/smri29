#!/usr/bin/env python3
"""Generate the profile's project covers. Run with --check to detect stale assets.

Uses only Python's standard library. Illustrations are conceptual, not app screenshots
or measured results. Edit PROJECTS or DRAWINGS, then run this file to regenerate.
"""

import argparse
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROJECTS = (
    ("orbit", "Orbit", "DOCUMENT INTELLIGENCE", "From documents to grounded answers", "#67E8F9"),
    ("solartwin", "SolarTwin AI", "SPATIO-TEMPORAL FORECASTING", "Learning across solar microgrids", "#FCD48A"),
    ("lensguard", "LENSGuard", "APPLIED SECURITY RESEARCH", "Known attacks. Unseen anomalies.", "#86EFAC"),
    ("devkitcircle", "DevKitCircle", "TOOLS FOR DEVELOPERS", "Everyday utilities, in your browser", "#C4B5FD"),
    ("shieldcircle", "ShieldCircle", "WEB SECURITY INSPECTION", "Inspect. Understand. Strengthen.", "#FDA4AF"),
    ("auctionpulse", "AuctionPulse", "REAL-TIME SOFTWARE", "Keeping every bid in sync", "#93C5FD"),
)

DRAWINGS = {
    "orbit": '''
      <g stroke="currentColor" stroke-width="2" fill="none">
        <rect x="17" y="45" width="58" height="78" rx="7" opacity=".35"/>
        <rect x="27" y="35" width="58" height="78" rx="7"/>
        <path d="M40 53H71M40 66H71M40 79H60M94 76H124M117 70L124 76L117 82"/>
        <rect x="138" y="49" width="51" height="51" rx="10"/>
        <path d="M150 62H177M150 75H177M150 88H166M199 76H229M222 70L229 76L222 82"/>
        <path d="M241 43H302V99H264L252 111V99H241Z" stroke-linejoin="round"/>
        <path d="M252 59H290M252 72H280M252 85H287"/>
        <circle cx="163" cy="76" r="42" stroke-dasharray="2 7" opacity=".25"/>
      </g>''',
    "solartwin": '''
      <g stroke="currentColor" stroke-width="2" fill="none">
        <circle cx="64" cy="49" r="18"/>
        <path d="M64 17V9M64 89V81M32 49H24M104 49H96M41 26L35 20M93 78L87 72M41 72L35 78M93 20L87 26"/>
        <path d="M113 120H299M113 120V24" opacity=".3"/>
        <path d="M120 100C139 100 139 58 158 58S177 93 196 78S215 32 234 46S253 75 272 42S291 30 300 22"/>
        <path d="M120 111C146 111 146 82 172 82S198 99 224 68S266 80 300 52" opacity=".4" stroke-dasharray="5 6"/>
        <path d="M29 117L37 95H88L96 117ZM37 106H88M54 95L51 117M71 95L74 117"/>
      </g>''',
    "lensguard": '''
      <g stroke="currentColor" stroke-width="2" fill="none">
        <path d="M164 17L218 38V75C218 104 196 123 164 139C132 123 110 104 110 75V38Z"/>
        <path d="M164 35L201 49V76C201 95 187 110 164 123C141 110 127 95 127 76V49Z" opacity=".3"/>
        <path d="M142 76L157 91L184 61" stroke-width="3"/>
        <path d="M18 47H63L80 64H109M18 109H63L80 92H109M219 77H291"/>
        <circle cx="18" cy="47" r="5"/><circle cx="18" cy="109" r="5"/><circle cx="296" cy="77" r="5"/>
        <path d="M36 33H63M36 123H63" opacity=".3"/>
      </g>''',
    "devkitcircle": '''
      <g stroke="currentColor" stroke-width="2" fill="none">
        <rect x="39" y="18" width="244" height="124" rx="12"/>
        <path d="M39 43H283" opacity=".4"/>
        <circle cx="54" cy="31" r="2"/><circle cx="66" cy="31" r="2"/><circle cx="78" cy="31" r="2"/>
        <rect x="55" y="58" width="62" height="64" rx="7" opacity=".4"/>
        <rect x="130" y="58" width="62" height="64" rx="7" opacity=".4"/>
        <rect x="205" y="58" width="62" height="64" rx="7" opacity=".4"/>
        <path d="M79 77L67 90L79 103M93 77L105 90L93 103M141 79L151 89L141 99M157 100H176M219 84H253M219 97H253M231 75L226 107M245 75L240 107"/>
      </g>''',
    "shieldcircle": '''
      <g stroke="currentColor" stroke-width="2" fill="none">
        <rect x="29" y="18" width="205" height="124" rx="12"/>
        <path d="M29 43H234M47 66H142M47 87H126M47 108H111" opacity=".5"/>
        <circle cx="44" cy="31" r="2"/><circle cx="56" cy="31" r="2"/><circle cx="68" cy="31" r="2"/>
        <path d="M234 57L276 73V102C276 121 260 136 234 149C208 136 192 121 192 102V73Z" fill="#101D30"/>
        <path d="M216 102L229 115L252 87" stroke-width="3"/>
        <path d="M154 62L158 66L166 58M138 83L142 87L150 79M123 104L127 108L135 100"/>
      </g>''',
    "auctionpulse": '''
      <g stroke="currentColor" stroke-width="2" fill="none">
        <circle cx="164" cy="78" r="58" opacity=".15"/>
        <circle cx="164" cy="78" r="42" opacity=".35"/>
        <path d="M14 78H75L88 57L104 106L122 62L135 78H194L211 45L230 113L245 78H308"/>
        <circle cx="164" cy="78" r="7" fill="#101D30"/>
        <path d="M57 29H109M219 134H273M57 29V42M273 134V121" opacity=".4"/>
        <circle cx="14" cy="78" r="4"/><circle cx="308" cy="78" r="4"/>
      </g>''',
}


def render(project, index, compact):
    slug, name, category, description, accent = project
    width, height = (640, 230) if compact else (1200, 210)
    text_x = 30 if compact else 42
    name_y = 112 if compact else 108
    description_y = 153 if compact else 147
    illustration = "translate(440 106) scale(.62)" if compact else "translate(824 26)"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" fill="none" role="img" aria-labelledby="title desc">
  <title id="title">{escape(name)} — {escape(category.lower())}</title>
  <desc id="desc">{escape(description)}. Conceptual project illustration.</desc>
  <defs>
    <linearGradient id="bg" x2="1" y2="1"><stop stop-color="#0B1220"/><stop offset="1" stop-color="#17283E"/></linearGradient>
    <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#A8C0DA" opacity=".09"/></pattern>
    <clipPath id="frame"><rect width="{width}" height="{height}" rx="14"/></clipPath>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="{width}" height="{height}" fill="url(#bg)"/>
    <rect width="{width}" height="{height}" fill="url(#dots)"/>
    <path d="M1 20V{height - 20}" stroke="{accent}" stroke-width="3"/>
    <g font-family="Consolas, 'DejaVu Sans Mono', monospace" fill="{accent}">
      <text x="{text_x}" y="42" font-size="{'14' if compact else '13'}" letter-spacing="1.4">{index:02d} / {escape(category)}</text>
    </g>
    <text x="{text_x - 2}" y="{name_y}" fill="#F1F5F9" font-family="Arial, 'DejaVu Sans', sans-serif" font-size="{'42' if compact else '46'}" font-weight="700" letter-spacing="-1">{escape(name)}</text>
    <text x="{text_x}" y="{description_y}" fill="#BBD0E6" font-family="Arial, 'DejaVu Sans', sans-serif" font-size="20">{escape(description)}</text>
    <path d="M{text_x} {height - 30}H{text_x + 42}" stroke="{accent}" stroke-width="2"/>
    <g color="{accent}" transform="{illustration}">{DRAWINGS[slug]}
    </g>
    <rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="13.5" stroke="#B5D8EF" stroke-opacity=".14"/>
  </g>
</svg>
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check committed covers without writing files")
    args = parser.parse_args()
    stale = []
    for index, project in enumerate(PROJECTS, 1):
        for compact in (False, True):
            suffix = "-compact" if compact else ""
            path = ROOT / "assets" / "projects" / f"{project[0]}{suffix}.svg"
            content = render(project, index, compact)
            if args.check:
                if not path.exists() or path.read_text(encoding="utf-8") != content:
                    stale.append(str(path.relative_to(ROOT)))
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8", newline="\n")
    if stale:
        parser.exit(1, "Regenerate stale covers:\n" + "\n".join(stale) + "\n")
    print("12 project covers " + ("verified." if args.check else "generated."))


if __name__ == "__main__":
    main()
