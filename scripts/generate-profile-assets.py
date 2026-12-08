#!/usr/bin/env python3
"""Generate all profile artwork using Python's standard library.

Run normally to regenerate or use --check to verify assets without writing.
Illustrations are conceptual, not app screenshots or measured results. The portrait
is embedded byte-for-byte from assets/rizvi.jpeg; no image processing is applied.
"""

import argparse
import base64
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROJECTS = (
    ("orbit", "Orbit", "DOCUMENT INTELLIGENCE", "From documents to grounded answers"),
    ("solartwin", "SolarTwin AI", "SPATIO-TEMPORAL FORECASTING", "Learning across solar microgrids"),
    ("lensguard", "LENSGuard", "APPLIED SECURITY RESEARCH", "Known attacks. Unseen anomalies."),
    ("devkitcircle", "DevKitCircle", "TOOLS FOR DEVELOPERS", "Everyday utilities, in your browser"),
    ("shieldcircle", "ShieldCircle", "WEB SECURITY INSPECTION", "Inspect. Understand. Strengthen."),
    ("auctionpulse", "AuctionPulse", "REAL-TIME SOFTWARE", "Keeping every bid in sync"),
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


THEMES = {
    'light': dict(bg='#F7F5F0', panel='#EFEBE3', ink='#182B3A', muted='#52616B',
                  rule='#D8D1C4', gold='#7A6035', portrait='#FFFFFF'),
    'dark': dict(bg='#101B25', panel='#172733', ink='#F0EEE8', muted='#B1BDC6',
                 rule='#35434C', gold='#DCC292', portrait='#FFFFFF'),
}
SERIF = "Georgia, 'DejaVu Serif', serif"
SANS = "Arial, 'DejaVu Sans', sans-serif"
MONO = "Consolas, 'DejaVu Sans Mono', monospace"


def text(x, y, value, size, color, family=SANS, extra=''):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="{family}" '
            f'font-size="{size}" {extra}>{escape(value)}</text>')


def shell(width, height, theme, title, description, content):
    c = THEMES[theme]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" fill="none" role="img" aria-labelledby="title desc">
  <title id="title">{escape(title)}</title>
  <desc id="desc">{escape(description)}</desc>
  <defs><clipPath id="frame"><rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="16"/></clipPath></defs>
  <g clip-path="url(#frame)">
    <rect width="{width}" height="{height}" fill="{c['bg']}"/>
    {content}
  </g>
  <rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="16" stroke="{c['rule']}"/>
</svg>
'''


def render_project(project, index, compact, theme):
    slug, name, category, description = project
    c = THEMES[theme]
    width, height = (640, 250) if compact else (1200, 230)
    x = 30 if compact else 44
    art = 'translate(438 102) scale(.61)' if compact else 'translate(828 40)'
    # A shared ink palette makes the six illustrations feel like one collection.
    drawing = DRAWINGS[slug].replace('#101D30', c['panel'])
    panel = (f'<path d="M812 0H1200V230H812Z" fill="{c["panel"]}"/>'
             f'<path d="M812 26V204" stroke="{c["rule"]}"/>') if not compact else ''
    content = panel
    content += text(x, 39, f'{index:02d} / SELECTED WORK', 13, c['gold'], MONO, 'letter-spacing="1.6"')
    content += text(x-2, 112, name, 44 if compact else 54, c['ink'], SERIF, 'letter-spacing="-.8"')
    content += text(x, 153 if compact else 154, description, 20, c['muted'])
    content += text(x, 218 if compact else 201, category, 12 if compact else 13, c['gold'], MONO, 'letter-spacing="1"')
    content += f'<g color="{c["gold"]}" transform="{art}">{drawing}</g>'
    if not compact:
        content += f'<path d="M1141 27H1165V51M1165 27L1141 51" stroke="{c["gold"]}" stroke-width="1.5"/>'
    return shell(width, height, theme, f'{name} — {category.lower()}',
                 f'{description}. Conceptual project illustration.', content)


def render_banner(compact, theme):
    c = THEMES[theme]
    width, height = (640, 480) if compact else (1200, 430)
    x = 32 if compact else 54
    portrait = base64.b64encode((ROOT / 'assets/rizvi.jpeg').read_bytes()).decode('ascii')
    px, py, pw, ph = (456, 68, 132, 167) if compact else (932, 69, 180, 227)
    content = f'''<defs><clipPath id="portrait"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="8"/></clipPath></defs>
    <path d="M0 1H{width}" stroke="{c['gold']}" stroke-width="3"/>
    <rect x="{px-10}" y="{py-10}" width="{pw+20}" height="{ph+20}" rx="13" fill="{c['portrait']}" stroke="{c['rule']}"/>
    <image x="{px}" y="{py}" width="{pw}" height="{ph}" clip-path="url(#portrait)" href="data:image/jpeg;base64,{portrait}"/>
    '''
    if not compact:
        content += f'<path d="M816 44V386" stroke="{c["rule"]}"/>'
        content += f'<path d="M858 354H1148M858 366H1080" stroke="{c["rule"]}"/>'
        content += text(868, 332, 'RESEARCH / ENGINEERING', 13, c['gold'], MONO, 'letter-spacing="1.3"')
    content += text(x, 43 if compact else 49, 'SMRI29 / SOFTWARE + APPLIED AI', 12 if compact else 13, c['gold'], MONO, 'letter-spacing="1.5"')
    content += text(x-3, 136 if compact else 145, 'Shah Mohammad', 46 if compact else 65, c['ink'], SERIF, 'letter-spacing="-1.8"')
    content += text(x-3, 225 if compact else 233, 'Rizvi.', 83 if compact else 94, c['ink'], SERIF, 'letter-spacing="-2"')
    if compact:
        content += text(x, 283, 'Software Engineer', 24, c['muted'])
        content += text(x, 316, 'Applied AI Researcher', 24, c['muted'])
        content += text(x, 374, 'Research, shaped into software.', 24, c['ink'], SERIF)
    else:
        content += text(x, 282, 'Software Engineer · Applied AI Researcher', 24, c['muted'])
        content += text(x, 339, 'Research, shaped into software.', 30, c['ink'], SERIF)
    line_y = 408 if compact else 371
    content += f'<path d="M{x} {line_y}H{width-x}" stroke="{c["rule"]}"/>'
    content += text(x, 446 if compact else 402, 'DHAKA, BANGLADESH', 13, c['gold'], MONO, 'letter-spacing="1.6"')
    if not compact:
        content += text(888, 402, 'BUILD WITH INTENTION.', 12, c['muted'], MONO, 'letter-spacing="1.2"')
    return shell(width, height, theme, 'Shah Mohammad Rizvi — Software Engineer and Applied AI Researcher',
                 'Research, shaped into software. Portrait of Shah Mohammad Rizvi, based in Dhaka, Bangladesh.', content)


def render_connect(compact, theme):
    c = THEMES[theme]
    width, height = (640, 240) if compact else (1200, 200)
    x = 32 if compact else 44
    content = text(x, 38, 'A CONVERSATION CAN BE A START.', 12, c['gold'], MONO, 'letter-spacing="1.3"')
    content += text(x-2, 99 if compact else 100, "Let's build" if compact else "Let's build something useful.", 40 if compact else 43, c['ink'], SERIF)
    if compact:
        content += text(x-2, 145, 'something useful.', 40, c['ink'], SERIF)
        content += text(x, 201, 'Projects, research, and useful ideas.', 21, c['muted'])
    else:
        content += text(x, 147, 'Projects, research, and useful ideas. I would love to hear yours.', 21, c['muted'])
    cx, cy = (554, 114) if compact else (1105, 103)
    content += f'<circle cx="{cx}" cy="{cy}" r="28" stroke="{c["rule"]}"/>'
    content += f'<path d="M{cx-10} {cy+10}L{cx+10} {cy-10}M{cx-10} {cy-10}H{cx+10}V{cy+10}" stroke="{c["gold"]}" stroke-width="1.7"/>'
    return shell(width, height, theme, "Let's build something useful.",
                 'Email Shah Mohammad Rizvi to discuss projects, research, and useful ideas.', content)


def render_approach(compact, theme):
    c = THEMES[theme]
    width, height = (640, 370) if compact else (1200, 210)
    steps = [('Frame', 'Problem & constraints'), ('Build', 'Data, models & systems'),
             ('Evaluate', 'Baselines & error analysis'), ('Deliver', 'Test, deploy & improve')]
    content = ''
    for i, (name, caption) in enumerate(steps):
        x = 32 + (i % 2) * 304 if compact else 36 + i * 295
        y = 37 + (i // 2) * 176 if compact else 39
        content += text(x, y, f'0{i+1}', 13, c['gold'], MONO, 'letter-spacing="2"')
        content += text(x-1, y+53, name, 34, c['ink'], SERIF)
        content += text(x, y+86, caption, 17 if compact else 18, c['muted'])
        content += f'<path d="M{x} {y+112}H{x+48}" stroke="{c["gold"]}" stroke-width="1.5"/>'
        if i < 3 and not compact:
            content += f'<path d="M{x+260} 47V164" stroke="{c["rule"]}"/>'
    return shell(width, height, theme, 'Frame. Build. Evaluate. Deliver.',
                 'Start with the problem and constraints, build the system, evaluate against baselines, then test, deploy, and improve.', content)


def outputs():
    for theme in THEMES:
        for compact in (False, True):
            suffix = ('-compact' if compact else '') + ('-dark' if theme == 'dark' else '')
            for index, project in enumerate(PROJECTS, 1):
                yield f'assets/projects/{project[0]}{suffix}.svg', render_project(project, index, compact, theme)
            for name, render in [('banner', render_banner), ('connect', render_connect), ('approach', render_approach)]:
                yield f'assets/{name}{suffix}.svg', render(compact, theme)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Verify all generated assets without writing')
    args = parser.parse_args()
    stale = []
    count = 0
    for filename, content in outputs():
        count += 1
        path = ROOT / filename
        if args.check:
            if not path.exists() or path.read_text(encoding='utf-8') != content:
                stale.append(filename)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding='utf-8', newline='\n')
    if stale:
        parser.exit(1, 'Regenerate stale assets:\n' + '\n'.join(stale) + '\n')
    print(f'{count} profile assets ' + ('verified.' if args.check else 'generated.'))


if __name__ == '__main__':
    main()
