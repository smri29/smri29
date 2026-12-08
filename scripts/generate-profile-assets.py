#!/usr/bin/env python3
"""Generate local profile artwork and link buttons with Python's standard library.

Use --check to verify outputs without writing. Project visuals are conceptual,
not screenshots or benchmark results. Portrait bytes are embedded unchanged.
"""
import argparse
import base64
import math
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SANS = "Arial, 'DejaVu Sans', sans-serif"
MONO = "Consolas, 'DejaVu Sans Mono', monospace"
TAGLINE = 'Turning complex challenges into dependable software.'
THEMES = {
    'light': dict(bg='#F3F7FB', panel='#FFFFFF', ink='#102B40', muted='#486174',
                  rule='#CDDBE6', accent='#066F7B', soft='#E4EFF5'),
    'dark': dict(bg='#0B1423', panel='#13243A', ink='#F1F7FF', muted='#B1C5D9',
                 rule='#2C4560', accent='#56DED2', soft='#1B304A'),
}
PROJECTS = (
    ('orbit', 'Orbit', 'DOCUMENT INTELLIGENCE', 'Find the answer. Keep the context.', '#066F7B', '#67E8F9'),
    ('solartwin', 'SolarTwin AI', 'SPATIO-TEMPORAL FORECASTING', 'Forecasting across solar microgrids.', '#8A5A13', '#FCD48A'),
    ('lensguard', 'LENSGuard', 'NETWORK INTRUSION DETECTION', 'Two detection paths. One security view.', '#14734F', '#86EFAC'),
    ('devkitcircle', 'DevKitCircle', 'BROWSER-BASED DEVELOPER TOOLS', 'Less tool switching. More building.', '#6D4AB0', '#C4B5FD'),
    ('shieldcircle', 'ShieldCircle', 'WEB SECURITY INSPECTION', 'From security signals to clear guidance.', '#A43A55', '#FDA4AF'),
    ('auctionpulse', 'AuctionPulse', 'REAL-TIME MARKETPLACE', 'Every bid, connected in real time.', '#245EB5', '#93C5FD'),
)
# Name, two-line diagram title, diagram captions, detailed practice, output.
WORKFLOW = (
    ('Business requirements', ('Understand', 'the business'), ('Goals, users, scope', 'Success criteria'), 'Understand business goals, stakeholders, users, constraints, scope, and measurable success criteria.', 'An agreed problem statement and requirements brief.'),
    ('Research', ('Research',), ('Domain & prior work', 'Existing solutions'), 'Study the domain, prior research, existing products, available data, and suitable technologies.', 'Evidence, references, and candidate approaches.'),
    ('Discussions & alignment', ('Discuss', '& align'), ('Stakeholder input', 'Trade-offs & priorities'), 'Discuss assumptions, trade-offs, priorities, and expectations with stakeholders and collaborators.', 'Shared priorities and documented decisions.'),
    ('Analysis & scoping', ('Analyze', '& scope'), ('Feasibility & risks', 'Dependencies & data'), 'Analyze feasibility, risks, dependencies, data quality, acceptance criteria, and delivery scope.', 'A scoped backlog and risk assessment.'),
    ('Architecture & planning', ('Architect', '& plan'), ('System & data design', 'Security & roadmap'), 'Design architecture, interfaces, data flows, access controls, delivery milestones, and the test strategy.', 'An architecture plan and delivery roadmap.'),
    ('Prototyping & validation', ('Prototype', '& validate'), ('Wireframes & PoCs', 'Early user validation'), 'Use wireframes, proof-of-concept implementations, and experiments to validate high-risk assumptions early.', 'A validated direction before full implementation.'),
    ('Development & integration', ('Develop', '& integrate'), ('Code, APIs & models', 'Reviews & integration'), 'Implement software, APIs, models, and integrations in reviewable increments with version control and code review.', 'Working increments with reviewed code.'),
    ('Testing & evaluation', ('Test', '& evaluate'), ('Quality & security', 'Performance & baselines'), 'Run suitable unit, integration, E2E, security, and performance checks; evaluate ML against appropriate baselines.', 'Evidence against acceptance criteria and known limitations.'),
    ('Deployment & release', ('Deploy', '& release'), ('CI/CD & rollout', 'Rollback readiness'), 'Prepare environments, configuration, CI/CD, smoke checks, staged rollout, and rollback procedures.', 'A released system with a recovery path.'),
    ('Feedback & learning', ('Collect', 'feedback'), ('Users & stakeholders', 'Observe real usage'), 'Gather feedback from users and stakeholders and compare observed behavior with the original goals.', 'Validated issues, insights, and improvement opportunities.'),
    ('Updates & iteration', ('Update', '& improve'), ('Prioritize refinements', 'Regression checks'), 'Prioritize improvements, fix defects, refine features or models, and run regression checks before further releases.', 'Incremental improvements tied to evidence.'),
    ('Monitoring & observability', ('Monitor', '& observe'), ('Metrics, logs & alerts', 'Reliability & security'), 'Observe service health, logs, performance, security signals, and model behavior where applicable.', 'Operational visibility and actionable alerts.'),
    ('Documentation & handover', ('Document', '& hand over'), ('Decisions & runbooks', 'Knowledge transfer'), 'Maintain technical decisions, API references, runbooks, deployment notes, and knowledge transfer throughout delivery.', 'Usable documentation and a supported handover.'),
    ('Support & maintenance', ('Support', '& maintain'), ('Incident response', 'Care & continuity'), 'Triage issues, communicate with users, maintain dependencies, address incidents, and feed operational learning into the next cycle.', 'Ongoing support and a continuously improving system.'),
)
BUTTONS = {
    'portfolio': ('Portfolio', 124, False), 'linkedin': ('LinkedIn', 124, False),
    'email': ('Email', 124, True), 'ieee': ('IEEE Xplore', 124, False),
    'github': ('GitHub', 124, False), 'kaggle': ('Kaggle', 124, False),
    'live': ('Live Demo', 124, True), 'source': ('GitHub Code', 124, False),
    'paper': ('Read Paper', 124, False), 'platform': ('CollabCircle', 124, True),
    'facebook': ('Facebook', 124, False), 'instagram': ('Instagram', 124, False),
    'youtube': ('YouTube', 124, False), 'top': ('Back to top', 124, False),
    'nav-experience': ('Experience', 112, False), 'nav-projects': ('Projects', 112, False),
    'nav-research': ('Research', 112, False), 'nav-approach': ('How I work', 112, False),
    'nav-toolkit': ('Toolkit', 112, False), 'nav-connect': ('Contact', 112, False),
    'nav-collabcircle': ('CollabCircle', 112, False),
}


def text(x, y, value, size, color, family=SANS, extra=''):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="{family}" font-size="{size}" {extra}>{escape(value)}</text>'


def shell(width, height, theme, title, description, content):
    c = THEMES[theme]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" fill="none" role="img" aria-labelledby="title desc">
  <title id="title">{escape(title)}</title>
  <desc id="desc">{escape(description)}</desc>
  <defs><clipPath id="frame"><rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="18"/></clipPath></defs>
  <g clip-path="url(#frame)"><rect width="{width}" height="{height}" fill="{c['bg']}"/>{content}</g>
  <rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="18" stroke="{c['rule']}"/>
</svg>
'''


def illustration(slug, c, a):
    # Each illustration is a distinct conceptual interface, with no invented metrics.
    body = ''
    if slug == 'orbit':
        body += f'<rect x="18" y="47" width="107" height="142" rx="10" fill="{c["soft"]}"/>'
        for y in (66, 103, 140):
            body += f'<rect x="30" y="{y}" width="18" height="23" rx="3" stroke="{a}"/><path d="M57 {y+6}H108M57 {y+15}H94" stroke="{c["muted"]}"/>'
        body += f'<path d="M139 115H180M172 107L180 115L172 123" stroke="{a}" stroke-width="2"/>'
        body += f'<rect x="196" y="54" width="224" height="51" rx="12" fill="{a}" fill-opacity=".13"/>'
        body += text(211, 84, 'Ask your documents', 18, a)
        body += f'<path d="M198 127H401M198 145H380M198 163H397" stroke="{c["muted"]}" stroke-opacity=".65" stroke-width="3"/>'
        body += f'<rect x="198" y="179" width="76" height="13" rx="6.5" fill="{a}" fill-opacity=".3"/>'
    elif slug == 'solartwin':
        body += f'<circle cx="60" cy="75" r="17" stroke="{a}" stroke-width="2"/>'
        for i in range(8):
            angle=i*math.pi/4
            x1,y1=60+24*math.cos(angle),75+24*math.sin(angle)
            x2,y2=60+31*math.cos(angle),75+31*math.sin(angle)
            body += f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{a}" stroke-width="2"/>'
        body += f'<path d="M25 174L37 134H100L111 174ZM31 154H106M57 134L52 174M80 134L85 174" stroke="{a}" stroke-width="2"/>'
        body += f'<path d="M143 182H418M143 182V55M143 143H418M143 104H418M143 65H418" stroke="{c["rule"]}"/>'
        body += f'<path d="M151 164C177 164 169 113 195 113S216 151 239 126S259 78 283 92S306 128 328 93S350 113 370 78S396 86 414 54" stroke="{a}" stroke-width="3"/>'
        body += f'<path d="M151 175C198 175 196 149 234 149S270 124 306 135S365 110 414 108" stroke="{a}" stroke-opacity=".4" stroke-dasharray="5 6" stroke-width="2"/>'
    elif slug == 'lensguard':
        for y,label in [(53,'CNN / known attacks'),(128,'VAE / anomalies')]:
            body += f'<rect x="20" y="{y}" width="206" height="53" rx="12" fill="{a}" fill-opacity=".1" stroke="{a}" stroke-opacity=".45"/>'
            body += text(35,y+32,label,18,a)
        body += f'<path d="M237 80H264V117H291M237 155H264V117" stroke="{a}" stroke-width="2"/>'
        body += f'<path d="M348 53L402 75V117C402 147 380 168 348 187C316 168 294 147 294 117V75Z" fill="{a}" fill-opacity=".08" stroke="{a}" stroke-width="2"/>'
        body += f'<path d="M324 117L341 134L373 98" stroke="{a}" stroke-width="3"/>'
    elif slug == 'devkitcircle':
        for i,label in enumerate(('{ }','Aa','>_','#','01','/ /')):
            x=22+(i%3)*139;y=49+(i//3)*77
            body += f'<rect x="{x}" y="{y}" width="117" height="61" rx="11" fill="{a}" fill-opacity=".08" stroke="{c["rule"]}"/>'
            body += text(x+58.5,y+39,label,26,a,MONO,'text-anchor="middle"')
    elif slug == 'shieldcircle':
        for y,label in [(59,'Inspect'),(106,'Evidence'),(153,'Guidance')]:
            body += f'<rect x="22" y="{y}" width="285" height="34" rx="8" fill="{c["soft"]}"/>'
            body += text(37,y+23,label,18,c['ink'])
            body += f'<path d="M267 {y+16}L274 {y+23}L289 {y+9}" stroke="{a}" stroke-width="2"/>'
        body += f'<circle cx="362" cy="111" r="35" stroke="{a}" stroke-width="2"/><path d="M386 137L411 164" stroke="{a}" stroke-width="4"/>'
        body += f'<path d="M347 111L358 122L378 101" stroke="{a}" stroke-width="3"/>'
    else:
        body += text(22,68,'Live bidding',20,c['ink'],extra='font-weight="700"')
        body += f'<circle cx="394" cy="61" r="5" fill="{a}"/>'
        body += f'<path d="M23 109H83L96 88L110 131L126 98L139 109H210L226 80L244 138L259 109H418" stroke="{a}" stroke-width="2.5"/>'
        for i,w in enumerate((150,118,176)):
            y=153+i*15
            body += f'<circle cx="30" cy="{y}" r="5" fill="{a}" fill-opacity=".7"/><rect x="47" y="{y-3}" width="{w}" height="6" rx="3" fill="{a}" fill-opacity=".25"/>'
    title = {'orbit':'Retrieval workspace','solartwin':'Forecast workspace','lensguard':'Detection pipeline','devkitcircle':'Developer workspace','shieldcircle':'Inspection workspace','auctionpulse':'Live auction workspace'}[slug]
    frame=f'<rect width="440" height="210" rx="16" fill="{c["panel"]}" stroke="{c["rule"]}"/><path d="M0 32H440" stroke="{c["rule"]}"/>'
    for x in (17,29,41):frame+=f'<circle cx="{x}" cy="16" r="3" fill="{a}" fill-opacity=".65"/>'
    frame+=text(65,21,title,12,c['muted'],MONO)
    return frame+body


def render_project(project, index, compact, theme):
    slug,name,category,description,light,dark=project
    c=THEMES[theme];a=dark if theme=='dark' else light
    width,height=(640,190) if compact else (1200,210)
    x=26 if compact else 40
    content=f'<circle cx="{width-90}" cy="{height}" r="180" fill="{a}" fill-opacity=".05"/>'
    content+=f'<path d="M1 20V{height-20}" stroke="{a}" stroke-width="3"/>'
    content+=text(x,27 if compact else 36,category,9 if compact else 11,a,MONO,'letter-spacing=".8"')
    content+=text(x-1,77 if compact else 97,name,31 if compact else 43,c['ink'],extra='font-weight="700" letter-spacing="-.8"')
    content+=text(x,115 if compact else 139,description,14 if compact else 19,c['muted'])
    content+=f'<path d="M{x} {153 if compact else 174}H{x+42}" stroke="{a}" stroke-width="2"/>'
    transform='translate(365 34) scale(.57)' if compact else 'translate(814 27) scale(.76)'
    content+=f'<g transform="{transform}">{illustration(slug,c,a)}</g>'
    return shell(width,height,theme,f'{name} — {category.lower()}',f'{description} Conceptual interface illustration; not an application screenshot.',content)


def render_banner(compact, theme):
    c=THEMES[theme];width,height=(640,280) if compact else (1200,300)
    portrait=base64.b64encode((ROOT/'assets/rizvi.jpeg').read_bytes()).decode('ascii')
    px,py,pw,ph=(490,34,100,126) if compact else (977,37,150,189)
    content=f'''<defs><clipPath id="portrait"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="8"/></clipPath>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" stroke="{c['rule']}" stroke-opacity=".14"/></pattern></defs>
    <rect width="{width}" height="{height}" fill="url(#grid)"/>
    <path d="M0 1H{width}" stroke="{c['accent']}" stroke-width="3"/>
    <rect x="{px-7}" y="{py-7}" width="{pw+14}" height="{ph+14}" rx="12" fill="#FFFFFF" stroke="{c['rule']}"/>
    <image x="{px}" y="{py}" width="{pw}" height="{ph}" clip-path="url(#portrait)" href="data:image/jpeg;base64,{portrait}"/>'''
    x=28 if compact else 42
    content+=text(x,21 if compact else 29,'SMRI29 / ENGINEERING · RESEARCH · LEADERSHIP',9 if compact else 11,c['accent'],MONO,'letter-spacing=".8"')
    content+=text(x-1,62 if compact else 86,'Shah Mohammad Rizvi',31 if compact else 47,c['ink'],extra='font-weight="700" letter-spacing="-1"')
    start=101 if compact else 127
    for i,(label,color) in enumerate([('Software Engineer',c['ink']),('Applied AI Researcher',c['muted']),('Founder at CollabCircle',c['accent'])]):
        content+=text(x,start+i*(23 if compact else 27),label,18 if compact else 23,color,extra='font-weight="600"' if i==0 else '')
    content+=text(x,174 if compact else 211,'CEO & Lead Architect · CollabCircle',15 if compact else 18,c['muted'])
    if compact:
        content+=text(x,214,'Turning complex challenges into',19,c['ink'],extra='font-weight="600"')
        content+=text(x,239,'dependable software.',19,c['ink'],extra='font-weight="600"')
    else:content+=text(x,254,TAGLINE,23,c['ink'],extra='font-weight="600"')
    content+=text(x,266 if compact else 284,'DHAKA, BANGLADESH',9 if compact else 10,c['accent'],MONO,'letter-spacing="1.1"')
    return shell(width,height,theme,'Shah Mohammad Rizvi — Software Engineer, Applied AI Researcher, Founder at CollabCircle',TAGLINE+' Founder, CEO and Lead Architect of CollabCircle.',content)


def render_connect(compact, theme):
    c=THEMES[theme];width,height=(640,110) if compact else (1200,96)
    x=28 if compact else 36
    content=text(x,42 if compact else 59,'Have a challenge in mind?',26 if compact else 31,c['ink'],extra='font-weight="700" letter-spacing="-.6"')
    content+=text(x if compact else 760,81 if compact else 58,'smri29.ml@gmail.com',22 if compact else 24,c['accent'])
    return shell(width,height,theme,'Contact Shah Mohammad Rizvi: smri29.ml@gmail.com','Email address: smri29.ml@gmail.com. Discuss software, applied AI, research, and cybersecurity.',content)


def render_approach(compact, theme):
    c=THEMES[theme];cols=2 if compact else 3
    width,height=(640,490) if compact else (1200,400)
    margin=24 if compact else 32;gap=22 if compact else 24
    node_w=(width-2*margin-gap*(cols-1))/cols
    node_h=106 if compact else 108;row_pitch=126 if compact else 136;top=74 if compact else 78
    phases=[('Discover',('Business requirements','Research'),'01–02'),
            ('Align & plan',('Discussions · Analysis','Architecture'),'03–05'),
            ('Prototype & build',('Prototyping','Development'),'06–07'),
            ('Validate & release',('Testing & evaluation','Deployment'),'08–09'),
            ('Learn & improve',('Feedback · Updates','Monitoring'),'10–12'),
            ('Sustain',('Documentation','Support'),'13–14')]
    content=f'<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10Z" fill="{c["accent"]}"/></marker></defs>'
    content+=text(margin,25,'14 STAGES / 6 CONNECTED PHASES',10 if compact else 12,c['accent'],MONO,'letter-spacing=".8"')
    content+=text(margin,53,'From business goals to ongoing support',22 if compact else 28,c['ink'],extra='font-weight="700"')
    positions=[]
    for i in range(len(phases)):
        row=i//cols;col=i%cols
        if row%2:col=cols-1-col
        positions.append((margin+col*(node_w+gap),top+row*row_pitch))
    for i,(x,y) in enumerate(positions[:-1]):
        nx,ny=positions[i+1]
        if ny==y:
            forward=nx>x
            x1=x+node_w+2 if forward else x-2;x2=nx-4 if forward else nx+node_w+4
            path=f'M{x1} {y+node_h/2}H{x2}'
        else:path=f'M{x+node_w/2} {y+node_h+3}V{ny-4}'
        content+=f'<path d="{path}" stroke="{c["accent"]}" stroke-width="1.5" marker-end="url(#arrow)"/>'
    for (title,captions,numbers),(x,y) in zip(phases,positions):
        content+=f'<rect x="{x}" y="{y}" width="{node_w}" height="{node_h}" rx="11" fill="{c["panel"]}" stroke="{c["rule"]}"/>'
        content+=text(x+15,y+18,numbers,10,c['accent'],MONO)
        content+=text(x+15,y+46,title,22 if compact else 25,c['ink'],extra='font-weight="700"')
        for j,line in enumerate(captions):content+=text(x+15,y+72+j*21,line,17 if compact else 19,c['muted'])
    lx,ly=positions[-1];fx,fy=positions[0]
    loop_y=height-45
    content+=f'<path d="M{lx+node_w/2} {ly+node_h+2}V{loop_y}H12V{top-13}H{fx+node_w/2}V{fy-4}" stroke="{c["accent"]}" stroke-opacity=".4" stroke-width="1.3" stroke-dasharray="4 5" marker-end="url(#arrow)"/>'
    content+=text(margin,height-14,'Continuous feedback · Security · Quality · Documentation',12 if compact else 16,c['muted'])
    return shell(width,height,theme,'How I work — 14 stages grouped into six phases',' → '.join(s[0] for s in WORKFLOW)+'. All fourteen stages are detailed in the README. Testing, security, documentation, and communication are continuous.',content)


def render_button(key, theme):
    label,width,primary=BUTTONS[key];c=THEMES[theme]
    fill=c['accent'] if primary else c['panel']
    ink=('#062A30' if theme=='dark' else '#FFFFFF') if primary else c['ink']
    rule=c['accent'] if primary else c['rule']
    content=f'<rect x=".75" y=".75" width="{width-1.5}" height="30.5" rx="8" fill="{fill}" stroke="{rule}" stroke-width="1.5"/>'
    content+=text(12,21,label,12 if key.startswith('nav-') else 13,ink,extra='font-weight="600"')
    if key=='top':path=f'M{width-22} 22V10M{width-27} 15L{width-22} 10L{width-17} 15'
    elif key.startswith('nav-'):path=f'M{width-23} 11L{width-18} 16L{width-23} 21'
    else:path=f'M{width-24} 20L{width-16} 12M{width-24} 12H{width-16}V20'
    content+=f'<path d="{path}" stroke="{ink}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="32" viewBox="0 0 {width} 32" fill="none" role="img" aria-labelledby="title"><title id="title">{escape(label)}</title>{content}</svg>\n'


def outputs():
    for theme in THEMES:
        dark='-dark' if theme=='dark' else ''
        for key in BUTTONS:yield f'assets/buttons/{key}{dark}.svg',render_button(key,theme)
        for compact in (False,True):
            suffix=('-compact' if compact else '')+dark
            for index,project in enumerate(PROJECTS,1):yield f'assets/projects/{project[0]}{suffix}.svg',render_project(project,index,compact,theme)
            for name,render in [('banner',render_banner),('connect',render_connect),('approach',render_approach)]:yield f'assets/{name}{suffix}.svg',render(compact,theme)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true',help='Verify generated assets without writing')
    args=parser.parse_args();stale=[];count=0
    for filename,content in outputs():
        count+=1;path=ROOT/filename
        if args.check:
            if not path.exists() or path.read_text(encoding='utf-8')!=content:stale.append(filename)
        else:
            path.parent.mkdir(parents=True,exist_ok=True);path.write_text(content,encoding='utf-8',newline='\n')
    if stale:parser.exit(1,'Regenerate stale assets:\n'+'\n'.join(stale)+'\n')
    print(f'{count} profile assets '+('verified.' if args.check else 'generated.'))


if __name__=='__main__':main()
