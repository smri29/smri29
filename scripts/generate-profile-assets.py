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
    'portfolio': ('Portfolio', 140, False), 'linkedin': ('LinkedIn', 140, False),
    'email': ('Email', 140, True), 'ieee': ('IEEE Xplore', 140, False),
    'github': ('GitHub', 140, False), 'kaggle': ('Kaggle', 140, False),
    'live': ('Live Demo', 140, True), 'source': ('GitHub Code', 140, False),
    'paper': ('Read Paper', 140, False), 'platform': ('CollabCircle', 140, True),
    'facebook': ('Facebook', 140, False), 'instagram': ('Instagram', 140, False),
    'youtube': ('YouTube', 140, False), 'top': ('Back to top', 140, False),
    'nav-experience': ('Experience', 122, False), 'nav-projects': ('Projects', 122, False),
    'nav-research': ('Research', 122, False), 'nav-approach': ('How I work', 122, False),
    'nav-toolkit': ('Toolkit', 122, False), 'nav-connect': ('Contact', 122, False),
    'nav-collabcircle': ('CollabCircle', 122, False),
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
    width,height=(640,375) if compact else (1200,300)
    x=30 if compact else 46
    content=f'<circle cx="{width-100}" cy="{height-10}" r="230" fill="{a}" fill-opacity=".05"/>'
    content+=f'<path d="M1 26V{height-26}" stroke="{a}" stroke-width="3"/>'
    content+=text(x,39 if compact else 54,category,12 if compact else 13,a,MONO,'letter-spacing="1.3"')
    content+=text(x-2,99 if compact else 124,name,43 if compact else 53,c['ink'],extra='font-weight="700" letter-spacing="-1.4"')
    content+=text(x,140 if compact else 170,description,20 if compact else 23,c['muted'])
    if not compact:
        content+=f'<path d="M{x} 228H{x+54}" stroke="{a}" stroke-width="2"/>'
    transform='translate(89 168) scale(1.05 .88)' if compact else 'translate(716 45)'
    content+=f'<g transform="{transform}">{illustration(slug,c,a)}</g>'
    return shell(width,height,theme,f'{name} — {category.lower()}',f'{description} Conceptual interface illustration; not an application screenshot.',content)


def render_banner(compact, theme):
    c=THEMES[theme];width,height=(640,580) if compact else (1200,450)
    portrait=base64.b64encode((ROOT/'assets/rizvi.jpeg').read_bytes()).decode('ascii')
    px,py,pw,ph=(456,61,132,167) if compact else (935,80,178,225)
    content=f'''<defs><clipPath id="portrait"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10"/></clipPath>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" stroke="{c['rule']}" stroke-opacity=".19"/></pattern></defs>
    <rect width="{width}" height="{height}" fill="url(#grid)"/>
    <path d="M0 1H{width}" stroke="{c['accent']}" stroke-width="3"/>
    <rect x="{px-10}" y="{py-10}" width="{pw+20}" height="{ph+20}" rx="16" fill="#FFFFFF" stroke="{c['rule']}"/>
    <image x="{px}" y="{py}" width="{pw}" height="{ph}" clip-path="url(#portrait)" href="data:image/jpeg;base64,{portrait}"/>'''
    x=32 if compact else 52
    content+=text(x,37 if compact else 44,'SMRI29 / ENGINEERING · RESEARCH · LEADERSHIP',11 if compact else 12,c['accent'],MONO,'letter-spacing="1.1"')
    if compact:
        content+=text(x-2,110,'Shah Mohammad',46,c['ink'],extra='font-weight="700" letter-spacing="-1.5"')
        content+=text(x-2,168,'Rizvi',46,c['ink'],extra='font-weight="700" letter-spacing="-1.5"')
    else:
        content+=text(x-2,119,'Shah Mohammad Rizvi',54,c['ink'],extra='font-weight="700" letter-spacing="-1.8"')
    start=236 if compact else 180
    for i,(label,color) in enumerate([('Software Engineer',c['ink']),('Applied AI Researcher',c['muted']),('Founder at CollabCircle',c['accent'])]):
        content+=f'<circle cx="{x+3}" cy="{start+i*39-8}" r="3" fill="{color}"/>'
        content+=text(x+18,start+i*39,label,24,color,extra='font-weight="600"' if i==0 else '')
    content+=text(x+18,start+110,'CEO & Lead Architect · CollabCircle',18 if compact else 19,c['muted'])
    if compact:
        content+=text(x,423,'Turning complex challenges',26,c['ink'],extra='font-weight="600"')
        content+=text(x,459,'into dependable software.',26,c['ink'],extra='font-weight="600"')
    else:
        content+=text(x,366,TAGLINE,25,c['ink'],extra='font-weight="600"')
        content+=text(914,345,'RESEARCH / ENGINEERING',12,c['accent'],MONO,'letter-spacing=".7"')
        content+=text(914,367,'CYBERSECURITY',12,c['accent'],MONO,'letter-spacing=".7"')
    line_y=500 if compact else 399
    content+=f'<path d="M{x} {line_y}H{width-x}" stroke="{c["rule"]}"/>'
    content+=text(x,543 if compact else 429,'DHAKA, BANGLADESH',12,c['accent'],MONO,'letter-spacing="1.5"')
    return shell(width,height,theme,'Shah Mohammad Rizvi — Software Engineer, Applied AI Researcher, Founder at CollabCircle',TAGLINE+' Founder, CEO and Lead Architect of CollabCircle.',content)


def render_connect(compact, theme):
    c=THEMES[theme];width,height=(640,230) if compact else (1200,195)
    x=32 if compact else 46
    content=text(x,37,'LET\'S BUILD SOMETHING THAT MATTERS.',12,c['accent'],MONO,'letter-spacing="1.1"')
    content+=text(x,98 if compact else 100,'Have a challenge in mind?',34 if compact else 40,c['ink'],extra='font-weight="700" letter-spacing="-.8"')
    content+=text(x,151 if compact else 149,'smri29.ml@gmail.com',26 if compact else 27,c['accent'])
    if compact:content+=text(x,194,'Software · Applied AI · Research · Security',18,c['muted'])
    return shell(width,height,theme,'Contact Shah Mohammad Rizvi: smri29.ml@gmail.com','Email address: smri29.ml@gmail.com. Discuss software, applied AI, research, and cybersecurity.',content)


def render_approach(compact, theme):
    c=THEMES[theme];cols=2 if compact else 4
    width,height=(640,1630) if compact else (1200,1010)
    margin=28 if compact else 38;gap=26 if compact else 30
    node_w=(width-2*margin-gap*(cols-1))/cols
    node_h=158 if compact else 156;row_pitch=196 if compact else 205
    top=113 if compact else 123
    content=f'<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="{c["accent"]}"/></marker></defs>'
    content+=text(margin,40,'FROM REQUIREMENTS TO CONTINUOUS SUPPORT',12 if compact else 14,c['accent'],MONO,'letter-spacing="1"')
    content+=text(margin,81,'A continuous delivery & learning cycle',24 if compact else 32,c['ink'],extra='font-weight="700"')
    positions=[]
    for i in range(len(WORKFLOW)):
        row=i//cols;col=i%cols
        if row%2:col=cols-1-col
        positions.append((margin+col*(node_w+gap),top+row*row_pitch))
    for i,(x,y) in enumerate(positions[:-1]):
        nx,ny=positions[i+1]
        if ny==y:
            forward=nx>x
            x1=x+node_w+3 if forward else x-3;x2=nx-5 if forward else nx+node_w+5
            path=f'M{x1} {y+node_h/2}H{x2}'
        else:path=f'M{x+node_w/2} {y+node_h+4}V{ny-6}'
        content+=f'<path d="{path}" stroke="{c["accent"]}" stroke-width="1.8" marker-end="url(#arrow)"/>'
    for i,((name,title,captions,_,output),(x,y)) in enumerate(zip(WORKFLOW,positions)):
        content+=f'<rect x="{x}" y="{y}" width="{node_w}" height="{node_h}" rx="13" fill="{c["panel"]}" stroke="{c["rule"]}"/>'
        content+=text(x+17,y+27,f'{i+1:02d}',15,c['accent'],MONO,'letter-spacing="1"')
        for j,line in enumerate(title):content+=text(x+17,y+61+j*29,line,26 if compact else 25,c['ink'],extra='font-weight="700"')
        for j,line in enumerate(captions):content+=text(x+17,y+121+j*23,line,19,c['muted'])
    lx,ly=positions[-1]
    fx,fy=positions[0]
    loop_y=height-115 if compact else height-109
    content+=f'<path d="M{lx+node_w/2} {ly+node_h+4}V{loop_y}H{14 if compact else 18}V{top-19}H{fx+node_w/2}V{fy-6}" stroke="{c["accent"]}" stroke-opacity=".45" stroke-width="1.5" stroke-dasharray="5 6" marker-end="url(#arrow)"/>'
    footer=height-79
    content+=f'<path d="M{margin} {footer-24}H{width-margin}" stroke="{c["rule"]}"/>'
    content+=text(margin,footer,'FEEDBACK + MONITORING → NEXT ITERATION',12 if compact else 14,c['accent'],MONO,'letter-spacing=".5"')
    content+=text(margin,footer+31,'Security, quality, documentation & communication throughout.',16 if compact else 20,c['muted'])
    if not compact:
        # The final row leaves room for a visible loop annotation instead of empty cells.
        content+=text(67,top+3*row_pitch+68,'Learn. Refine. Repeat.',25,c['accent'],extra='font-weight="700"')
        content+=text(67,top+3*row_pitch+106,'Return to requirements when needs change.',17,c['muted'])
    return shell(width,height,theme,'How I work — a 14-stage delivery and improvement cycle',' → '.join(s[0] for s in WORKFLOW)+'. Testing, security, documentation, and communication are continuous.',content)


def render_button(key, theme):
    label,width,primary=BUTTONS[key];c=THEMES[theme]
    fill=c['accent'] if primary else c['panel']
    ink=('#062A30' if theme=='dark' else '#FFFFFF') if primary else c['ink']
    rule=c['accent'] if primary else c['rule']
    content=f'<rect x=".75" y=".75" width="{width-1.5}" height="38.5" rx="10" fill="{fill}" stroke="{rule}" stroke-width="1.5"/>'
    content+=text(14,25,label,13 if key.startswith('nav-') else 14,ink,extra='font-weight="600"')
    # Links retain normal anchor semantics; this is only their visible button face.
    if key=='top':path=f'M{width-24} 26V14M{width-29} 19L{width-24} 14L{width-19} 19'
    elif key.startswith('nav-'):path=f'M{width-26} 16L{width-21} 21L{width-26} 26'
    else:path=f'M{width-28} 25L{width-18} 15M{width-28} 15H{width-18}V25'
    content+=f'<path d="{path}" stroke="{ink}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="40" viewBox="0 0 {width} 40" fill="none" role="img" aria-labelledby="title"><title id="title">{escape(label)}</title>{content}</svg>\n'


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
