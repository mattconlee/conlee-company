"""Render The Conlee Company concept site into ../site."""
import json, os, math, re, html
from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup

import brand
from data import CO, OFFICES, UNLICENSED, LEADERS, TIMELINE, PROOF, CERTAINTY, SERVICES, MARKETS
from projects import P, MARKET_NAMES, DOTS
from partners import BIDS, DIVISIONS, TRADES, REGIONS, JOBS, INSIGHTS, ACADEMY

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(SRC), 'site')
META = json.load(open(os.path.join(SRC, 'imgmeta.json')))
MAP = json.load(open(os.path.join(SRC, 'usmap.json')))

OPENS = {'copper-mesa-behavioral': 'Q3 2027', 'hyperscale-dc-b2': 'Q2 2027'}
for p in P:
    p['opens'] = OPENS.get(p['slug'], '')
PBY = {p['slug']: p for p in P}
for _s, _i in zip(SERVICES, ['crew-slab', 'cranes-glass', 'steel-frame', 'mixer', 'rebar-inspect', 'aerial-urban']):
    _s['img2'] = _i
SBY = {s['slug']: s for s in SERVICES}
MBY = {m['slug']: m for m in MARKETS}

# Share of 2025 volume by market (sums to 100)
MIX = [('healthcare', 31), ('education', 18), ('industrial', 17), ('mission-critical', 16), ('government', 9), ('federal', 9)]
MIXROWS = [(MARKET_NAMES[k], v, True) for k, v in MIX]
MSTATS = {
    'education': [('$1.6B', 'of education work in the last ten years'), ('31', 'school districts and universities served')],
    'healthcare': [('46', 'health systems served since 2010'), ('12', 'Certified Healthcare Constructors on staff')],
    'industrial': [('290', 'days from notice to proceed to tool-in on our fastest plant'), ('64,000', 'cubic yards of concrete self-performed on one plant')],
    'government': [('21%', 'average MBE/WBE participation on public work'), ('38', 'cities, counties and states served')],
    'federal': [('41', 'design-build task orders delivered'), ('31%', 'small-business subcontracting, 2025')],
    'mission-critical': [('$400M+', 'of long-lead equipment procurement managed'), ('0', 'unplanned outages on live-facility work since 2023')],
}
MLEADS = {
    'education': [('Luis Herrera', 'Dallas office leader, K-12 and higher education', 'Dallas'), ('Grace Whitman', 'Vice President, Education', 'Indianapolis')],
    'healthcare': [('Laura Brennan', 'EVP, Healthcare & Life Science', 'Nashville'), ('Elena Petrakis', 'Office leader, healthcare and life science', 'Chicago')],
    'industrial': [('Danielle Moore', 'Office leader, advanced manufacturing', 'Atlanta'), ('Kevin Ostrowski', 'Vice President, Industrial', 'Indianapolis')],
    'government': [('Megan Sorensen', 'Office leader, public safety', 'Denver'), ('Robert Haines', 'Office leader, justice and civic', 'Charlotte')],
    'federal': [('Karen Whitlock', 'President, Federal Group', 'Arlington'), ('Daniel Okafor', 'Director, Federal Quality', 'Arlington')],
    'mission-critical': [('Aaron Delgado', 'Office leader, Mission Critical', 'Phoenix'), ('Sanjay Patel', 'Vice President, Mission Critical Operations', 'Charlotte')],
}
POOLS = {'education': ['ed-library', 'ed-campus', 'ed-modern', 'crew-slab', 'aerial-bldg'], 'healthcare': ['hc-or', 'hc-exterior', 'concrete-cols', 'steel-frame', 'aerial-campus'],
         'industrial': ['ind-plant', 'ind-warehouse', 'ind-aerial', 'ind-line', 'mat-foundation'], 'government': ['gov-atrium', 'gov-courthouse', 'facade-gray', 'cranes-glass', 'facade-concrete'],
         'federal': ['fed-hangar', 'fed-brick', 'facade-concrete', 'aerial-bldg', 'crew-slab'], 'mission-critical': ['dc-white', 'dc-corridor', 'dc-hall', 'dc-aerial', 'laydown']}
GALLERY = {p['slug']: [i for i in POOLS[p['market']] if i != p['img']][:3] for p in P}
RELATED = {}
for p in P:
    same = [q for q in P if q['market'] == p['market'] and q is not p]
    other = [q for q in P if q['market'] != p['market'] and q['delivery'] == p['delivery'] and q is not p]
    RELATED[p['slug']] = (same + other)[:3]
STATES = sorted([{'ab': s['ab'], 'name': s['name']} for s in MAP['states']], key=lambda s: s['name'])
ADVQ = [
    dict(id='design', q='How far along is the design?', h='The further design has progressed, the more a competitive lump-sum price makes sense.', def_='concept',
         o=[('concept', 'Concept or programming', 'Little or no design yet'), ('dd', 'Schematic to design development', 'Roughly 15 to 60% complete'), ('cd', 'Construction documents', 'Design is essentially complete')]),
    dict(id='priority', q='What matters most to your organization?', h='Every method balances cost, certainty, speed and control differently.', def_='certainty',
         o=[('cost', 'Lowest first cost', 'Competitive price on known scope'), ('certainty', 'Early cost certainty', 'A reliable number before design is done'), ('speed', 'Speed to occupancy', 'Open or produce as soon as possible'), ('control', 'Control of design', 'Direct say over every design decision')]),
    dict(id='proc', q='What do your procurement rules allow?', h='Public owners are bound by statute. Private owners can choose freely.', def_='qbs',
         o=[('lowbid', 'Low-bid award required', 'Public owner without alternative delivery authority'), ('qbs', 'Qualifications-based selection allowed', 'Public owner with CMAR or design-build authority'), ('private', 'Private owner', 'Any method, any selection process')]),
    dict(id='cx', q='How complex is the project?', h='Complexity rewards early builder involvement.', def_='complex',
         o=[('simple', 'Straightforward new building', 'Repeatable type, open site'), ('complex', 'Complex, phased or occupied', 'Hospitals, campuses, renovations'), ('process', 'Process or mission critical', 'Plants, labs, data centers')]),
    dict(id='staff', q='How is your project team staffed?', h='Some methods ask more of the owner\'s project managers than others.', def_='small',
         o=[('large', 'Large, experienced team', 'Comfortable managing design and construction separately'), ('small', 'Lean team', 'Prefers fewer contracts and one point of responsibility'), ('collab', 'Wants a collaborative team', 'Involved in decisions alongside designer and builder')]),
]
for _q in ADVQ:
    _q['def'] = _q.pop('def_')
ADVDATA = dict(
    w={'design': {'concept': [0, 3, 2, 3], 'dd': [1, 3, 2, 1], 'cd': [3, 1, 0, 0]},
       'priority': {'cost': [3, 1, 2, 1], 'certainty': [0, 3, 2, 2], 'speed': [0, 2, 3, 2], 'control': [2, 3, 0, 2]},
       'proc': {'lowbid': [3, 0, 0, 0], 'qbs': [1, 3, 2, 3], 'private': [1, 3, 3, 3]},
       'cx': {'simple': [3, 1, 2, 1], 'complex': [0, 3, 1, 2], 'process': [0, 2, 2, 3]},
       'staff': {'large': [3, 2, 1, 1], 'small': [0, 2, 3, 2], 'collab': [0, 3, 1, 3]}},
    order=['dbb', 'cmar', 'db', 'pdb'],
    names={'dbb': 'Design-bid-build (hard bid)', 'cmar': 'CM at-risk', 'db': 'Design-build (lump sum)', 'pdb': 'Progressive design-build'},
    why={'design': {'concept': 'design is early, so you are choosing a team rather than a price', 'dd': 'design is far enough along to price, with room left to shape it', 'cd': 'complete documents can be bid competitively'},
         'priority': {'cost': 'competitive bidding on known scope drives first cost', 'certainty': 'price is committed during design, before documents are complete', 'speed': 'design and construction can overlap', 'control': 'you keep a direct contract with your architect'},
         'proc': {'lowbid': 'it satisfies a low-bid statute', 'qbs': 'your rules allow selection on qualifications', 'private': 'you are free to select on qualifications'},
         'cx': {'simple': 'the scope is straightforward and well defined', 'complex': 'the builder plans phasing and constructability during design', 'process': 'the builder coordinates process systems and long-lead equipment early'},
         'staff': {'large': 'your team can manage separate design and construction contracts', 'small': 'one contract means one point of responsibility', 'collab': 'owner, designer and builder work as one team from the start'}},
    labels={q['id']: {v: t for v, t, d in q['o']} for q in ADVQ},
    qs={q['id']: q['q'] for q in ADVQ},
)
TIMELINES = [
    ('Design-bid-build', [('d', 0, 14, 'Design'), ('p', 14, 17, 'Bid'), ('c', 17, 36, 'Construction')], 36),
    ('CM at-risk', [('d', 0, 12, 'Design'), ('p', 7, 12, 'Early packages'), ('c', 9, 30, 'Construction')], 30),
    ('Progressive design-build', [('d', 0, 11, 'Design'), ('p', 6, 9, 'GMP'), ('c', 8, 28, 'Construction')], 28),
    ('Design-build (lump sum)', [('d', 0, 9, 'Design'), ('p', 2, 5, 'Procure'), ('c', 5, 26, 'Construction')], 26),
]
PQSAMPLE = dict(legal='Northfield Interiors, Inc.', dba='Northfield Drywall & Acoustics', fein='35-1234567', founded='1998', entity='S corporation',
    addr='4410 W. 86th Street', city='Indianapolis', state='IN', zip='46268', cname='Dana Whitcomb', ctitle='Chief Estimator', cemail='estimating@northfield.example',
    cphone='(317) 555-0144', web='https://northfield.example', emps='86', labor='Union',
    trades=['Drywall & ceilings', 'Carpentry & millwork', 'Painting & coatings'], regions=['Midwest'],
    largest='6800000', typical='$1M – $5M', selfpct='85', licenses='IN 0912345, OH 54-1188',
    emr23='0.82', emr24='0.79', emr25='0.74', hrs23='168000', hrs24='182000', hrs25='196000', rec23='2', rec24='2', rec25='1', dart23='1', dart24='1', dart25='0',
    fatal='0', cites='0', program='Yes, updated within 12 months', sname='Luis Ortega', semail='safety@northfield.example',
    rev23='21400000', rev24='23900000', rev25='26200000', backlog='31500000', wc='4800000', stmt='Reviewed', surety='Sample Surety Co.', agent='M. Brooks, (317) 555-0119',
    bsingle='8000000', bagg='20000000', gl_occ='1000000', gl_agg='2000000', umb='10000000', auto='1000000', el='1000000', am='A+', exp='2027-07-01',
    certs=['WBE'], agency='Indiana Department of Administration', certno='WBE-20417', certexp='2028-03-31', appr='Through union affiliation', qa='Yes',
    r1proj='Westfield Middle School addition', r1gc='Hollis Construction', r1contact='Jamie Park, Project Manager', r1phone='(317) 555-0170', r1val='2400000',
    r2proj='Riverbend Medical Office Building', r2gc='Kessler Builders', r2contact='Chris Avery, Superintendent', r2phone='(317) 555-0185', r2val='1900000',
    files={'w9': ['Northfield-W9.pdf'], 'coi': ['Northfield-COI-2026.pdf'], 'emrl': ['EMR-letter-2026.pdf'], 'osha': ['OSHA-300A-2023.pdf', 'OSHA-300A-2024.pdf', 'OSHA-300A-2025.pdf']})
# Safety history (OSHA 300A, all Conlee employees)
SAFETY = [dict(y=2021, emr='0.71', trir=0.94, dart=0.47, hrs='1.7M'), dict(y=2022, emr='0.68', trir=0.86, dart=0.43, hrs='1.9M'),
          dict(y=2023, emr='0.64', trir=0.79, dart=0.39, hrs='2.0M'), dict(y=2024, emr='0.61', trir=0.70, dart=0.35, hrs='2.3M'),
          dict(y=2025, emr='0.58', trir=0.62, dart=0.31, hrs='2.6M')]
VOLUME = [(2021, 0.82), (2022, 0.91), (2023, 0.98), (2024, 1.08), (2025, 1.20)]


def img(name, alt='', sizes='100vw', lazy=True, cls='', pos=None):
    w, h = META[name]
    r = ROOT['v']
    src = f'{r}assets/img/{name}.webp'
    small = f'{r}assets/img/{name}-800.webp'
    st = f' style="object-position:{pos}"' if pos else ''
    ld = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c = f' class="{cls}"' if cls else ''
    return Markup(f'<img src="{src}" srcset="{small} 800w, {src} {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{html.escape(alt)}"{c}{st}{ld}>')


OFF_LABEL = {'ind': (12, 4, 'start'), 'chi': (-12, -6, 'end'), 'nsh': (-12, 14, 'end'), 'atl': (0, 22, 'middle'), 'clt': (12, 4, 'start'),
             'dca': (12, 4, 'start'), 'dal': (12, 4, 'start'), 'den': (12, 4, 'start'), 'phx': (12, 4, 'start')}


def usmap(mode='full', mid='map'):
    """Inline SVG map. mode: full (projects + offices), offices, licenses."""
    pts = MAP['pts']
    role = 'group' if mode == 'full' else 'img'
    out = [f'<svg class="usmap usmap-{mode}" viewBox="0 0 975 610" role="{role}" aria-labelledby="{mid}-t" data-map>']
    if mode == 'licenses':
        out.append(f'<title id="{mid}-t">Map of the United States showing the 46 states and DC where The Conlee Company holds an active general contractor license. Not licensed: Alaska, Hawaii, Maine and Vermont.</title>')
    else:
        out.append(f'<title id="{mid}-t">Map of The Conlee Company\'s nine offices and selected project locations across the United States.</title>')
    out.append('<g class="m-st">')
    for s in MAP['states']:
        cls = 'nolic' if s['ab'] in UNLICENSED else 'lic'
        out.append(f'<path class="{cls}" data-st="{s["ab"]}" d="{s["d"]}"><title>{s["name"]}{" (not licensed)" if cls == "nolic" else ""}</title></path>')
    out.append('</g>')
    out.append(f'<path class="m-bd" d="{MAP["borders"]}"/>')
    if mode == 'full':
        out.append('<g class="m-dots">')
        for i, d in enumerate(DOTS):
            x, y = pts.get(f'd_{i}', [None, None])
            if x is None:
                continue
            out.append(f'<circle class="dot" data-m="{d[4]}" cx="{x}" cy="{y}" r="4" data-tip="{d[0]}, {d[1]}" data-sub="Completed project · {MARKET_NAMES[d[4]]}"/>')
        out.append('</g><g class="m-feat">')
        for p in P:
            x, y = pts[f'p_{p["slug"]}']
            out.append(f'<a href="{ROOT["v"]}projects/{p["slug"]}.html" data-m="{p["market"]}" data-tip="{html.escape(p["name"])}" data-sub="{html.escape(p["city"] + ", " + p["st"] + " · " + MARKET_NAMES[p["market"]])}" aria-label="{html.escape(p["name"])}, {p["city"]}, {p["st"]}">'
                       f'<circle class="feat" cx="{x}" cy="{y}" r="7"/></a>')
        out.append('</g>')
    if mode in ('full', 'offices'):
        out.append('<g class="m-off">')
        for o in OFFICES:
            x, y = pts[f'o_{o["id"]}']
            dx, dy, anc = OFF_LABEL[o['id']]
            sz = 13 if o.get('hq') else 10
            out.append(f'<g class="off{" hq" if o.get("hq") else ""}" data-o="{o["id"]}"><rect x="{x - sz / 2:.1f}" y="{y - sz / 2:.1f}" width="{sz}" height="{sz}" rx="1.5"/>'
                       f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anc}">{o["city"]}</text><title>{o["label"]} office</title></g>')
        out.append('</g>')
    out.append('</svg>')
    return Markup(''.join(out))


def _ticks(mv, n=4):
    raw = mv / n
    mag = 10 ** math.floor(math.log10(raw))
    step = min([s * mag for s in (1, 2, 2.5, 5, 10) if s * mag >= raw])
    top = step * math.ceil(mv / step)
    return [round(step * i, 6) for i in range(int(round(top / step)) + 1)], top


def bar_chart(rows, unit='', ref=None, ref_label='', cid='c', fmt='{:.2f}', max_v=None, label_w=None, axfmt=None):
    """Horizontal single-series bars in HTML, so text stays legible at every width.
    rows: [(label, value, highlight)]"""
    mv = max_v or max([r[1] for r in rows] + ([ref] if ref else []))
    ticks, top = _ticks(mv)
    axf = axfmt or ('{:g}' + unit)
    lw = label_w or 120
    o = [f'<div class="hb" style="--lw:{lw}px;--n:{len(ticks) - 1}" role="img" aria-label="{html.escape(ref_label)}">']
    for r in rows:
        lab, v, hi = r[:3]
        vl = r[3] if len(r) > 3 else fmt.format(v) + unit
        w = v / top * 100
        o.append(f'<div class="hb-row"><span class="hb-l">{html.escape(lab)}</span><span class="hb-t">'
                 f'<span class="bar{" hi" if hi else ""}" style="--w:{w:.2f}%" data-tip="{html.escape(lab)}" data-val="{html.escape(vl)}"><i></i></span>'
                 f'<span class="hb-v" style="--w:{w:.2f}%">{html.escape(vl)}</span></span></div>')
    o.append('<div class="hb-row hb-ax" aria-hidden="true"><span class="hb-l"></span><span class="hb-t">')
    for t in ticks:
        o.append(f'<span style="left:{t / top * 100:.2f}%">{axf.format(t)}</span>')
    o.append('</span></div></div>')
    return Markup(''.join(o))


def vbar_chart(rows, cid, title, fmt='{:.2f}', unit='', ref=None, ref_label='', max_v=None, axfmt=None):
    """Vertical single-series bars (years) in HTML. Last bar highlighted."""
    mv = max_v or max([r[1] for r in rows] + ([ref] if ref else []))
    ticks, top = _ticks(mv)
    axf = axfmt or fmt
    o = [f'<div class="vb" role="img" aria-label="{html.escape(title)}"><div class="vb-plot">']
    for t in ticks:
        o.append(f'<span class="vb-g" style="bottom:{t / top * 100:.2f}%"><em>{axf.format(t)}</em></span>')
    if ref:
        o.append(f'<span class="vb-ref" style="bottom:{ref / top * 100:.2f}%"><em>{html.escape(ref_label)}</em></span>')
    o.append('<div class="vb-cols">')
    n = len(rows)
    for i, (lab, v) in enumerate(rows):
        h = v / top * 100
        o.append(f'<div class="vb-c"><span class="bar{" hi" if i == n - 1 else ""}" style="--h:{h:.2f}%" data-tip="{lab}" data-val="{fmt.format(v)}{unit}"><b>{fmt.format(v)}{unit}</b><i></i></span><span class="vb-x">{lab}</span></div>')
    o.append('</div></div></div>')
    return Markup(''.join(o))


ROOT = {'v': ''}


def logo_at(kind, x, y, w, text_fill, mark_fill):
    mark, td, lw, lh = brand.lockup(kind)
    h = w * lh / lw
    return Markup(f'<svg x="{x}" y="{y}" width="{w}" height="{h:.2f}" viewBox="0 0 {lw:.1f} {lh:.1f}" aria-hidden="true"><path fill="{mark_fill}" d="{mark}"/><path fill="{text_fill}" d="{td}"/></svg>')


def mark_at(x, y, h, fill):
    w = h * brand.MW / brand.MH
    return Markup(f'<svg x="{x}" y="{y}" width="{w:.2f}" height="{h}" viewBox="0 0 {brand.MW} {brand.MH}" aria-hidden="true"><path fill="{fill}" d="{brand.channel_d()}"/></svg>')


def _routes():
    offs = {o['id']: dict(label=o['label'], city=o['city'], st=o['st'], addr=o['addr'], zip=o['zip'], phone=o['phone'], lead=o['lead'], focus=o['focus'], staff=o['staff']) for o in OFFICES}
    st = {}
    for s in MAP['states']:
        cx, cy = s['c']
        best = min(OFFICES, key=lambda o: (MAP['pts'][f"o_{o['id']}"][0] - cx) ** 2 + (MAP['pts'][f"o_{o['id']}"][1] - cy) ** 2)
        st[s['ab']] = best['id']
    names = {s['ab']: s['name'] for s in MAP['states']}
    return dict(offices=offs, st=st, names=names, unlicensed=sorted(UNLICENSED))


OFFROUTE = _routes()
NEXTBID = sorted(BIDS, key=lambda b: b['due'])[0]

env = Environment(loader=FileSystemLoader(os.path.join(SRC, 'templates')), autoescape=select_autoescape(['html']),
                  trim_blocks=True, lstrip_blocks=True)
env.globals.update(CO=CO, OFFICES=OFFICES, UNLICENSED=sorted(UNLICENSED), LEADERS=LEADERS, TIMELINE=TIMELINE, PROOF=PROOF,
                   CERTAINTY=CERTAINTY, SERVICES=SERVICES, MARKETS=MARKETS, P=P, PBY=PBY, SBY=SBY, MBY=MBY,
                   MARKET_NAMES=MARKET_NAMES, BIDS=BIDS, DIVISIONS=DIVISIONS, TRADES=TRADES, REGIONS=REGIONS, JOBS=JOBS,
                   INSIGHTS=INSIGHTS, ACADEMY=ACADEMY, MIX=MIX, MIXROWS=MIXROWS, GALLERY=GALLERY, STATES=STATES, ADVQ=ADVQ, PQSAMPLE=PQSAMPLE, ADVDATA=ADVDATA, TIMELINES=TIMELINES, RELATED=RELATED, MSTATS=MSTATS, MLEADS=MLEADS, SAFETY=SAFETY, VOLUME=VOLUME,
                   img=img, usmap=usmap, bar_chart=bar_chart, vbar_chart=vbar_chart,
                   logo_full=brand.inline('full'), logo_short=brand.inline('short'), mark_d=brand.channel_d(),
                   logo_at=logo_at, mark_at=mark_at, OFFROUTE=OFFROUTE, NEXTBID=NEXTBID, brand_dims=dict(full=brand.lockup('full')[2:], short=brand.lockup('short')[2:]),
                   tojson=lambda o: Markup(json.dumps(o, ensure_ascii=False).replace('</', '<\\/')))

import datetime as _dt


def fmt_date(iso, with_time=False):
    d = _dt.datetime.fromisoformat(iso)
    s = d.strftime('%a, %b ') + str(d.day)
    if with_time:
        h = d.hour % 12 or 12
        s += f', {h}:{d.minute:02d} {"a.m." if d.hour < 12 else "p.m."}'
    return s


env.filters['date'] = fmt_date
env.filters['zip'] = lambda a, b: list(zip(a, b))
env.filters['money'] = lambda v: f'${v:,.0f}M'

PAGES = []


def page(path, tpl, title, desc, search=None, **ctx):
    PAGES.append((path, tpl, title, desc, search or desc, ctx))


T = ' | The Conlee Company'
page('index.html', 'index.html', 'The Conlee Company | National general contractor and construction manager',
     'The Conlee Company is a national general contractor and construction manager building hospitals, schools, plants, data centers and public buildings in 46 states.',
     'Home page of The Conlee Company, a fictional national commercial general contractor: markets, services, projects, safety record, national map and bids due.', nav='home', bodycls='home')
page('services.html', 'services.html', 'Services' + T, 'Preconstruction, CM at-risk, design-build, general contracting, self-perform construction and VDC from a national general contractor.', nav='services')
for s in SERVICES:
    page(f'services/{s["slug"]}.html', 'service.html', s['name'] + T, s['short'], f'{s["name"]} service page: how Conlee delivers it, deliverables, metrics, projects and FAQs.', nav='services', s=s)
page('markets.html', 'markets.html', 'Markets' + T, 'Education, healthcare, industrial, government, federal and mission critical construction.', nav='markets')
for m in MARKETS:
    page(f'markets/{m["slug"]}.html', 'market.html', f'{m["name"]} construction' + T, m['short'], f'{m["name"]} market page: what the work demands, building types, credentials and projects.', nav='markets', m=m)
page('projects.html', 'projects.html', 'Projects' + T, 'Explore Conlee projects by market, delivery method, region and status.', 'Project explorer with filters by market, delivery method, region and status, and a map view.', nav='projects')
for p in P:
    page(f'projects/{p["slug"]}.html', 'project.html', p['name'] + T, p['summary'], f'Case study: {p["name"]}, {p["city"]}, {p["st"]}. {p["delivery"]}, ${p["value"]}M.', nav='projects', p=p)
page('qualifications.html', 'qualifications.html', 'Qualifications Room' + T, 'Safety record, bonding, insurance, licensing, financial strength, key personnel and experience, ready for your RFQ.',
     'Qualifications Room for owners: EMR, TRIR, DART, bonding capacity, insurance, licenses, financials, leadership and a custom statement of qualifications builder.', nav='quals')
page('soq.html', 'soq.html', 'Statement of Qualifications' + T, 'A tailored, printable statement of qualifications.', 'Printable statement of qualifications that can be tailored by market and project selection.', nav='quals', bodycls='soq-page', nocta=True)
page('delivery-methods.html', 'delivery.html', 'Delivery Method Advisor' + T, 'Compare CM at-risk, design-build, progressive design-build and design-bid-build, and see which fits your project.',
     'Interactive Delivery Method Advisor scoring CMAR, design-build, progressive design-build and hard bid against five project questions.', nav='services')
page('safety.html', 'safety.html', 'Safety' + T, 'A 0.58 EMR, a 0.62 TRIR and a program built to prevent serious injuries and fatalities.', nav='company')
page('about.html', 'about.html', 'About' + T, 'Founded in 1962 and employee-owned since 2009. 1,150 people in nine offices.', 'About Conlee: history timeline, employee ownership, leadership team.', nav='company')
page('locations.html', 'locations.html', 'Locations' + T, 'Nine offices and active general contractor licenses in 46 states and DC.', nav='company')
page('careers.html', 'careers.html', 'Careers' + T, 'Build your career with an employee-owned national general contractor.', 'Careers page with open positions filter and application form.', nav='company')
page('trade-partners.html', 'partners.html', 'Trade partners' + T, 'How to work with Conlee: prequalification, bidding, payment terms, safety requirements and the Conlee Builders Academy.', nav='partners')
page('bids.html', 'bids.html', 'Bid board' + T, 'Open bid packages, pre-bid meetings and due dates for prequalified trade partners.', 'Bid board with filters, countdowns, calendar files and intent-to-bid for open bid packages.', nav='partners')
page('prequalification.html', 'prequal.html', 'Trade partner prequalification' + T, 'Apply to become a prequalified Conlee trade partner. Save your progress and finish later.',
     'Eight-step subcontractor prequalification application with save and resume, TRIR and DART calculator, uploads and review.', nav='partners')
page('insights.html', 'insights.html', 'Insights' + T, 'Field notes on delivery, cost, safety and risk from Conlee leaders.', nav='company')
for a in INSIGHTS:
    page(f'insights/{a["slug"]}.html', 'insight.html', a['t'] + T, a['d'], f'Article: {a["t"]}', nav='company', a=a)
page('contact.html', 'contact.html', 'Start a project' + T, 'Tell us about your project and we will connect you with the nearest Conlee office within one business day.',
     'Contact page with a start-a-project form that routes to the nearest office, plus contacts for trade partners, careers and media.', nav='contact')
page('legal.html', 'legal.html', 'Privacy, terms and accessibility' + T, 'How this site handles your information, the terms for using it, and our accessibility commitment.',
     'Privacy policy, terms of use and accessibility statement (WCAG 2.2 AA), with a button to clear data saved on this device.', nav='company')
page('404.html', '404.html', 'Page not found' + T, 'The page you requested could not be found.', 'Branded 404 page with links to the most-used sections.', absroot=True)
page('brand.html', 'brand.html', 'Brand standards' + T, 'The Conlee identity: logo, mark, color, typography and applications.',
     'Brand standards page: logo files, the steel-channel mark, color palette, Mona Sans typography and applications such as the jobsite sign and hard hat.', nav='company')


def asset_versions():
    import hashlib
    v = {}
    for k, rel in (('css', 'assets/css/site.css'), ('js', 'assets/js/site.js')):
        with open(os.path.join(OUT, rel), 'rb') as f:
            v[k] = hashlib.md5(f.read()).hexdigest()[:8]
    env.globals['ASSETV'] = v


def build():
    asset_versions()
    for path, tpl, title, desc, search, ctx in PAGES:
        depth = path.count('/')
        ROOT['v'] = '/' if ctx.get('absroot') else '../' * depth
        t = env.get_template(tpl)
        out = t.render(root=ROOT['v'], title=title, desc=desc, search=search, path=path, **ctx)
        out = re.sub(r'\n\s*\n+', '\n', out)
        fp = os.path.join(OUT, path)
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        with open(fp, 'w') as f:
            f.write(out)
    print(f'built {len(PAGES)} pages')


if __name__ == '__main__':
    build()
