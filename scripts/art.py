"""Original static vector constructions. No tracing, raster data or remote resources."""
from html import escape
import math

BG = '#080c1c'
WHITE = '#f1f2ff'
MUTED = '#bdc3df'


def shell(width, height, title, description, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>
<defs>
<linearGradient id="strand" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#69dbff"/><stop offset=".5" stop-color="#777bff"/><stop offset="1" stop-color="#d1a1ff"/></linearGradient>
<radialGradient id="glow"><stop stop-color="#6555cc" stop-opacity=".28"/><stop offset="1" stop-color="#080c1c" stop-opacity="0"/></radialGradient>
<linearGradient id="panel" x2="1" y2="1"><stop stop-color="#182541"/><stop offset="1" stop-color="#11142c"/></linearGradient>
</defs>
{body}
</svg>
'''


def path(points):
    return 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in points)


def helix(cx=300, top=105, height=450, amplitude=65):
    # A new parametric braid: two waves joined by ribs, inside an orbital field.
    parts = []
    for i in range(33):
        y = top + i * height / 32
        x = amplitude * math.sin(i * math.pi / 8)
        parts.append(f'<path d="M{cx-x:.2f},{y:.2f} L{cx+x:.2f},{y:.2f}" stroke="#aba4ff" stroke-width="1" opacity=".38"/>')
    for sign in (-1, 1):
        pts = [(cx + sign * amplitude * math.sin(i * math.pi / 32), top + i * height / 128) for i in range(129)]
        parts.append(f'<path d="{path(pts)}" stroke="url(#strand)" stroke-width="3" fill="none"/>')
    return ''.join(parts)


def constellation(width, height):
    # Fixed arithmetic instead of random state: bytes are stable across builds.
    return ''.join(f'<circle cx="{(i*137+29)%width}" cy="{(i*89+41)%height}" r="{1 if i%4 else 1.7}" fill="#9fafff" opacity="{.15+(i%5)*.1:.2f}"/>' for i in range(48))


def field(kind='k8s', *, background=True):
    orbital = '''<circle cx="300" cy="310" r="224" fill="none" stroke="#525caa" opacity=".25"/>
<circle cx="300" cy="310" r="190" fill="none" stroke="#454b8b" opacity=".28" stroke-dasharray="2 12"/>
<ellipse cx="300" cy="310" rx="265" ry="95" transform="rotate(-32 300 310)" fill="none" stroke="#7f78dc" opacity=".32"/>
<ellipse cx="300" cy="310" rx="259" ry="102" transform="rotate(38 300 310)" fill="none" stroke="#65c6ea" opacity=".22"/>
'''
    if kind == 'hero':
        core = helix(300, 92, 434, 62)
        core += '<ellipse cx="300" cy="550" rx="95" ry="19" fill="none" stroke="#b39cff" opacity=".55"/>'
        core += '<ellipse cx="300" cy="550" rx="132" ry="28" fill="none" stroke="#6464b2" opacity=".3"/>'
        for sign in (-1, 1):
            core += f'<path d="M300 526 C{300+sign*125} 485 {300+sign*60} 425 {300+sign*147} 399" fill="none" stroke="url(#strand)" opacity=".6"/>'
    else:
        # Open, connected panels reinterpret the graph reference without vendor marks.
        centers = {'k8s': [(155, 210), (390, 185), (300, 405)], 'infra': [(150, 225), (340, 310), (430, 430)], 'fastapi': [(165, 210), (360, 230), (270, 420)]}[kind]
        core = ''
        for a, b in zip(centers, centers[1:] + centers[:1]):
            core += f'<path d="M{a[0]} {a[1]} L{b[0]} {b[1]}" stroke="url(#strand)" stroke-width="1.5" opacity=".65"/>'
        for i, (x, y) in enumerate(centers):
            core += f'<rect x="{x-58}" y="{y-40}" width="116" height="80" rx="10" fill="url(#panel)" stroke="url(#strand)"/>'
            if kind == 'fastapi':
                core += f'<path d="M{x-30} {y-9} h60 M{x-30} {y+5} h43 M{x-30} {y+19} h24" stroke="#b5b6ef" stroke-width="2"/>'
            elif kind == 'infra':
                core += f'<path d="M{x-28} {y+10} l28 -25 28 25 -28 16 z M{x-28} {y-2} l28 17 28 -17" fill="none" stroke="#b5b6ef" stroke-width="2"/>'
            else:
                core += f'<circle cx="{x}" cy="{y}" r="20" fill="none" stroke="#b5b6ef"/><path d="M{x-9} {y} h18 M{x} {y-9} v18" stroke="#b5b6ef"/>'
            core += f'<circle cx="{x}" cy="{y+40}" r="3" fill="#8bdcff"/>'
    canvas = '<rect width="600" height="640" fill="#080c1c"/>' if background else ''
    return canvas + '<ellipse cx="300" cy="320" rx="300" ry="340" fill="url(#glow)"/>' + constellation(600, 640) + orbital + core


def artwork(kind, title):
    return shell(600, 640, title, 'Original orbital line art with luminous blue and violet connections on a deep navy field.', field(kind))


# A single vector composition is used for the website and Profile image variants.
# Only the inline website version wraps the six nodes in native links.
ECOSYSTEM_FIELD = '''<defs>
<radialGradient id="@P@-core-halo"><stop stop-color="#a684ff" stop-opacity=".36"/><stop offset=".67" stop-color="#5a55df" stop-opacity=".13"/><stop offset="1" stop-color="#080c1c" stop-opacity="0"/></radialGradient>
<radialGradient id="@P@-core" cx=".40" cy=".35" r=".72"><stop stop-color="#222b64"/><stop offset=".57" stop-color="#101732"/><stop offset=".82" stop-color="#393176"/><stop offset=".96" stop-color="#8f80e2"/><stop offset="1" stop-color="#cbc0ff"/></radialGradient>
<linearGradient id="@P@-rim" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#e0cfff"/><stop offset=".42" stop-color="#7468cf"/><stop offset="1" stop-color="#72d8ff"/></linearGradient>
<radialGradient id="@P@-violet" cx=".35" cy=".28" r=".85"><stop stop-color="#8e79d7"/><stop offset=".55" stop-color="#39326c"/><stop offset=".88" stop-color="#2a214e"/><stop offset="1" stop-color="#9f88ed"/></radialGradient>
<radialGradient id="@P@-blue" cx=".35" cy=".28" r=".85"><stop stop-color="#579ad3"/><stop offset=".53" stop-color="#244779"/><stop offset=".89" stop-color="#172847"/><stop offset="1" stop-color="#65b7fa"/></radialGradient>
</defs>
<ellipse cx="300" cy="320" rx="300" ry="320" fill="url(#glow)"/>
<g id="@P@-field">
@STARS@
</g>
<circle cx="300" cy="310" r="245" fill="none" stroke="#424b91" opacity=".22"/>
<ellipse id="@P@-track-1" cx="300" cy="310" rx="226" ry="190" transform="rotate(-30 300 310)" fill="none" stroke="#8272d5" stroke-width="1.25" opacity=".64"/>
<ellipse id="@P@-track-2" cx="300" cy="310" rx="226" ry="190" transform="rotate(30 300 310)" fill="none" stroke="#54b2ea" stroke-width="1.35" opacity=".72"/>
<ellipse id="@P@-track-3" cx="300" cy="310" rx="226" ry="190" transform="rotate(90 300 310)" fill="none" stroke="#9480e7" stroke-width="1.25" opacity=".65"/>
<g fill="#a2d9ff">
<circle cx="163" cy="142" r="2.9"/><circle cx="390" cy="137" r="3.1"/><circle cx="446" cy="239" r="2.7"/><circle cx="408" cy="463" r="3"/><circle cx="221" cy="516" r="2.8"/><circle cx="127" cy="362" r="2.5"/>
</g>
<circle cx="300" cy="310" r="158" fill="url(#@P@-core-halo)"/>
<circle cx="300" cy="310" r="108" fill="url(#@P@-core)" stroke="url(#@P@-rim)" stroke-width="2.2"/>
<circle cx="300" cy="310" r="101" fill="none" stroke="#a397ea" opacity=".23"/>
<path d="M207 260 C237 205 292 190 342 209" fill="none" stroke="#d2c4ff" stroke-width="2" opacity=".72"/>
<path d="M398 350 C383 394 339 419 292 417" fill="none" stroke="#a0e7ff" stroke-width="2.5" opacity=".85"/>
<g id="@P@-static-helix" transform="translate(171 175) scale(.43)">@HELIX@</g>'''
ECOSYSTEM_NODES = (
    ("k8s", "#k8s", "GitOps platform", '''<g transform="translate(277.67 116.73)"><g id="@P@-node-1">
<circle id="@P@-node-1-halo" r="41" fill="#9474ec" opacity=".10"/>
<circle id="@P@-node-1-orb" r="30" fill="url(#@P@-violet)" stroke="#c5adff" stroke-width="1.6"/>
<path d="M-25 -14 C-16 -27 4 -30 16 -23" fill="none" stroke="#f1f2ff" stroke-width="1.5" opacity=".46"/>
<path d="M-9 -10 V10 M-9 1 C4 1 10 -1 10 -8" fill="none" stroke="#f1f2ff" stroke-width="2.5"/><circle cx="-9" cy="-13" r="4" fill="#222750" stroke="#f1f2ff" stroke-width="2.5"/><circle cx="-9" cy="13" r="4" fill="#222750" stroke="#f1f2ff" stroke-width="2.5"/><circle cx="10" cy="-11" r="4" fill="#222750" stroke="#f1f2ff" stroke-width="2.5"/>
<rect id="@P@-node-1-pill" x="-41" y="25" width="82" height="28" rx="14" fill="#11172e" stroke="#8c79c8" stroke-width="1.25"/>
<text x="0" y="44" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="600" fill="#f1f2ff">GitOps</text>
</g></g>'''),
    ("infra", "#infra", "Cloud infrastructure", '''<g transform="translate(456.21 194.03)"><g id="@P@-node-2">
<circle id="@P@-node-2-halo" r="41" fill="#4ba8ff" opacity=".10"/>
<circle id="@P@-node-2-orb" r="30" fill="url(#@P@-blue)" stroke="#8ed2ff" stroke-width="1.6"/>
<path d="M-25 -14 C-16 -27 4 -30 16 -23" fill="none" stroke="#f1f2ff" stroke-width="1.5" opacity=".46"/>
<path d="M-14 10 C-25 9 -23 -6 -11 -7 C-9 -21 10 -21 12 -7 C24 -7 25 10 14 10 Z" fill="none" stroke="#f1f2ff" stroke-width="2.6"/>
<rect id="@P@-node-2-pill" x="-38" y="25" width="76" height="28" rx="14" fill="#11172e" stroke="#649fe2" stroke-width="1.25"/>
<text x="0" y="44" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="600" fill="#f1f2ff">Cloud</text>
</g></g>'''),
    ("fastapi", "#fastapi", "Applications and services", '''<g transform="translate(121.46 232.70)"><g id="@P@-node-3">
<circle id="@P@-node-3-halo" r="41" fill="#4ba8ff" opacity=".10"/>
<circle id="@P@-node-3-orb" r="30" fill="url(#@P@-blue)" stroke="#8ed2ff" stroke-width="1.6"/>
<path d="M-25 -14 C-16 -27 4 -30 16 -23" fill="none" stroke="#f1f2ff" stroke-width="1.5" opacity=".46"/>
<path d="M-16 -7 L0 -17 16 -7 0 3 Z M-16 0 L0 10 16 0 M-16 7 L0 17 16 7" fill="none" stroke="#f1f2ff" stroke-width="2.5"/>
<rect id="@P@-node-3-pill" x="-34" y="25" width="68" height="28" rx="14" fill="#11172e" stroke="#649fe2" stroke-width="1.25"/>
<text x="0" y="44" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="600" fill="#f1f2ff">Apps</text>
</g></g>'''),
    ("context", "#context-layer", "Context Layer, coming soon", '''<g transform="translate(478.54 387.30)"><g id="@P@-node-4">
<circle id="@P@-node-4-halo" r="41" fill="#9474ec" opacity=".10"/>
<circle id="@P@-node-4-orb" r="30" fill="url(#@P@-violet)" stroke="#c5adff" stroke-width="1.6"/>
<path d="M-25 -14 C-16 -27 4 -30 16 -23" fill="none" stroke="#f1f2ff" stroke-width="1.5" opacity=".46"/>
<ellipse cx="0" cy="-11" rx="13" ry="5.5" fill="none" stroke="#f1f2ff" stroke-width="2.5"/><path d="M-13 -11 V11 C-13 18 13 18 13 11 V-11 M-13 0 C-13 7 13 7 13 0" fill="none" stroke="#f1f2ff" stroke-width="2.5"/>
<rect id="@P@-node-4-pill" x="-44" y="25" width="88" height="36" rx="14" fill="#11172e" stroke="#8c79c8" stroke-width="1.25"/>
<text x="0" y="41" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="600" fill="#f1f2ff">Context</text>
<text x="0" y="54" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" font-weight="600" fill="#c4b6ff">SOON</text>
</g></g>'''),
    ("agents", "#agents-preview", "AI-assisted operations, coming soon", '''<g transform="translate(143.79 425.97)"><g id="@P@-node-5">
<circle id="@P@-node-5-halo" r="41" fill="#9474ec" opacity=".10"/>
<circle id="@P@-node-5-orb" r="30" fill="url(#@P@-violet)" stroke="#c5adff" stroke-width="1.6"/>
<path d="M-25 -14 C-16 -27 4 -30 16 -23" fill="none" stroke="#f1f2ff" stroke-width="1.5" opacity=".46"/>
<path d="M-4 -18 L1 -5 14 0 1 5 -4 18 -9 5 -22 0 -9 -5 Z M14 -15 L17 -8 24 -5 17 -2 14 5 11 -2 4 -5 11 -8 Z" fill="none" stroke="#f1f2ff" stroke-width="2.1"/>
<rect id="@P@-node-5-pill" x="-42" y="25" width="84" height="36" rx="14" fill="#11172e" stroke="#8c79c8" stroke-width="1.25"/>
<text x="0" y="41" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="600" fill="#f1f2ff">Agents</text>
<text x="0" y="54" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" font-weight="600" fill="#c4b6ff">SOON</text>
</g></g>'''),
    ("ai", None, "Ask ChatGPT about Jenya using public sources", '''<g transform="translate(322.33 503.27)"><g id="@P@-node-6">
<circle id="@P@-node-6-halo" r="41" fill="#4ba8ff" opacity=".10"/>
<circle id="@P@-node-6-orb" r="30" fill="url(#@P@-blue)" stroke="#8ed2ff" stroke-width="1.6"/>
<path d="M-25 -14 C-16 -27 4 -30 16 -23" fill="none" stroke="#f1f2ff" stroke-width="1.5" opacity=".46"/>
<path d="M-12 -12 H12 C17 -12 19 -8 19 -3 V5 C19 10 15 13 10 13 H-4 L-15 21 V12 C-19 10 -20 7 -20 2 V-3 C-20 -9 -16 -12 -12 -12 Z" fill="none" stroke="#f1f2ff" stroke-width="2.5"/><g fill="#f1f2ff"><circle cx="-9" cy="0" r="2"/><circle cx="0" cy="0" r="2"/><circle cx="9" cy="0" r="2"/></g>
<rect id="@P@-node-6-pill" x="-62" y="25" width="124" height="28" rx="14" fill="#11172e" stroke="#649fe2" stroke-width="1.25"/>
<text x="0" y="44" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="600" fill="#f1f2ff">Ask ChatGPT</text>
</g></g>'''),
)


def ecosystem_body(prefix, ask_url=None):
    body = (ECOSYSTEM_FIELD.replace('@P@', prefix)
            .replace('@STARS@', constellation(600, 640))
            .replace('@HELIX@', helix(300, 92, 434, 62)))
    for ident, target, label, art in ECOSYSTEM_NODES:
        node = art.replace('@P@', prefix)
        if ask_url is not None:
            href = (f'href="{escape(ask_url, quote=True)}" target="_blank" rel="noopener noreferrer"'
                    if ident == 'ai' else f'href="{target}"')
            node = f'<a id="orbital-{ident}-link" {href} tabindex="0" aria-label="{escape(label, quote=True)}">{node}</a>'
        body += '\n' + node
    return body


def interactive_artwork(ask_url):
    svg = shell(600, 640, 'Connected engineering ecosystem',
                'Six orbital navigation nodes surrounding the braided core; Context and Agents are upcoming directions.',
                ecosystem_body('orbital', ask_url))
    for name in ('title', 'desc', 'strand', 'glow', 'panel'):
        svg = svg.replace(f'id="{name}"', f'id="orbital-{name}"').replace(f'#{name})', f'#orbital-{name})')
    return svg.replace('aria-labelledby="title desc"', 'aria-labelledby="orbital-title orbital-desc"').replace('role="img"', 'role="group"', 1)


def hero(data):
    name = escape(data['identity']['name'])
    lines = data['identity']['headline'].split('. ')
    headline = ''.join(f'<text x="48" y="{169+n*74}"' + (' fill="#c4b6ff"' if n == 2 else '') + f'>{escape(line.rstrip(".") + ".")}</text>' for n, line in enumerate(lines))
    return shell(1280, 480, data['identity']['headline'], 'Jenya: connected engineering ecosystem. Context and Agents are upcoming directions.', f'''
<rect width="1280" height="480" rx="16" fill="{BG}"/>
<g transform="translate(810 9) scale(.72)">{ecosystem_body('public')}</g>
<path d="M48 59 h34" stroke="#92b5ff" stroke-width="2"/>
<text x="96" y="66" font-family="Arial, sans-serif" font-size="22" fill="{MUTED}">{name} / justgithubaccount</text>
<g font-family="Arial, sans-serif" font-size="66" font-weight="600" fill="{WHITE}">
{headline}</g>
<text x="48" y="405" font-family="Arial, sans-serif" font-size="22" fill="{MUTED}">Interfaces · Networks · Services</text>''')


def compact_hero(data):
    lines = data['identity']['headline'].split('. ')
    headline = ''.join(f'<text x="32" y="{130+n*64}"' + (' fill="#c4b6ff"' if n == 2 else '') + f'>{escape(line.rstrip(".") + ".")}</text>' for n, line in enumerate(lines))
    return shell(640, 840, data['identity']['headline'], 'Connected engineering ecosystem; upcoming directions are marked soon.', f'''
<rect width="640" height="840" rx="14" fill="{BG}"/>
<text x="32" y="54" font-family="Arial, sans-serif" font-size="21" fill="{MUTED}">{escape(data['identity']['name'])} / justgithubaccount</text>
<g font-family="Arial, sans-serif" font-size="54" font-weight="600" fill="{WHITE}">{headline}</g>
<g transform="translate(70 278) scale(.83)">{ecosystem_body('public')}</g>
<text x="32" y="822" font-family="Arial, sans-serif" font-size="21" fill="{MUTED}">Interfaces · Networks · Services</text>''')


def compact_card(project, index):
    return shell(640, 320, project['title'], project['category'] + '. Public source code; engineering lab.', f'''
<rect x="1" y="1" width="638" height="318" rx="12" fill="{BG}" stroke="#363a5a"/>
<g transform="translate(460 130) scale(.28)">{field(project['id'])}</g>
<text x="28" y="53" fill="#a9c8ff" font-family="Arial, sans-serif" font-size="22">0{index} / {escape(project['category'])}</text>
<text x="28" y="118" fill="{WHITE}" font-family="Arial, sans-serif" font-size="35" font-weight="600">{escape(project['title'])}</text>
<text x="28" y="174" fill="{MUTED}" font-family="Arial, sans-serif" font-size="21">{escape(' · '.join(project['tags']))}</text>
<path d="M28 261 h26 m-7 -7 7 7 -7 7" fill="none" stroke="#c4b6ff" stroke-width="2"/>
<text x="70" y="268" fill="#c4b6ff" font-family="Arial, sans-serif" font-size="21">Explore the repository</text>''')


def card(project, index):
    return shell(1040, 280, project['title'], project['category'] + '. Public source code; engineering lab.', f'''
<rect x="1" y="1" width="1038" height="278" rx="12" fill="{BG}" stroke="#363a5a"/>
<g transform="translate(752 -16) scale(.48)">{field(project['id'])}</g>
<text x="38" y="57" fill="#a9c8ff" font-family="Arial, sans-serif" font-size="19">0{index} / {escape(project['category'])}</text>
<text x="38" y="124" fill="{WHITE}" font-family="Arial, sans-serif" font-size="40" font-weight="600">{escape(project['title'])}</text>
<text x="38" y="176" fill="{MUTED}" font-family="Arial, sans-serif" font-size="21">{escape(' · '.join(project['tags']))}</text>
<path d="M38 220 h26 m-7 -7 7 7 -7 7" fill="none" stroke="#c4b6ff" stroke-width="2"/>
<text x="80" y="227" fill="#c4b6ff" font-family="Arial, sans-serif" font-size="19">Explore the public repository</text>''')

# Sampled closed elliptical paths, shared with the website stylesheet.
# Six synchronized phases retain 60-degree angular separation at all times.
HERO_ORBIT_CSS = "#public-node-1{animation:ecosystem-orbit-1 22s linear infinite}#public-node-2{animation:ecosystem-orbit-2 22s linear infinite}#public-node-3{animation:ecosystem-orbit-3 22s linear infinite}#public-node-4{animation:ecosystem-orbit-4 22s linear infinite}#public-node-5{animation:ecosystem-orbit-5 22s linear infinite}#public-node-6{animation:ecosystem-orbit-6 22s linear infinite}@keyframes ecosystem-orbit-1{0%{transform:translate(0.00px,0.00px)}1.3889%{transform:translate(18.95px,-3.61px)}2.7778%{transform:translate(37.92px,-5.73px)}4.1667%{transform:translate(56.77px,-6.33px)}5.5556%{transform:translate(75.36px,-5.41px)}6.9444%{transform:translate(93.55px,-2.98px)}8.3333%{transform:translate(111.20px,0.94px)}9.7222%{transform:translate(128.17px,6.33px)}11.1111%{transform:translate(144.33px,13.14px)}12.5%{transform:translate(159.57px,21.32px)}13.8889%{transform:translate(173.76px,30.81px)}15.2778%{transform:translate(186.79px,41.53px)}16.6667%{transform:translate(198.58px,53.41px)}18.0556%{transform:translate(209.03px,66.36px)}19.4444%{transform:translate(218.05px,80.27px)}20.8333%{transform:translate(225.59px,95.04px)}22.2222%{transform:translate(231.57px,110.56px)}23.6111%{transform:translate(235.97px,126.71px)}25%{transform:translate(238.74px,143.36px)}26.3889%{transform:translate(239.86px,160.40px)}27.7778%{transform:translate(239.33px,177.68px)}29.1667%{transform:translate(237.15px,195.08px)}30.5556%{transform:translate(233.33px,212.47px)}31.9444%{transform:translate(227.90px,229.72px)}33.3333%{transform:translate(220.91px,246.68px)}34.7222%{transform:translate(212.41px,263.24px)}36.1111%{transform:translate(202.46px,279.27px)}37.5%{transform:translate(191.14px,294.64px)}38.8889%{transform:translate(178.54px,309.24px)}40.2778%{transform:translate(164.75px,322.96px)}41.6667%{transform:translate(149.87px,335.69px)}43.0556%{transform:translate(134.03px,347.34px)}44.4444%{transform:translate(117.33px,357.81px)}45.8333%{transform:translate(99.91px,367.04px)}47.2222%{transform:translate(81.90px,374.94px)}48.6111%{transform:translate(63.44px,381.45px)}50%{transform:translate(44.66px,386.54px)}51.3889%{transform:translate(25.71px,390.15px)}52.7778%{transform:translate(6.74px,392.27px)}54.1667%{transform:translate(-12.11px,392.87px)}55.5556%{transform:translate(-30.70px,391.95px)}56.9444%{transform:translate(-48.89px,389.52px)}58.3333%{transform:translate(-66.54px,385.60px)}59.7222%{transform:translate(-83.51px,380.21px)}61.1111%{transform:translate(-99.67px,373.40px)}62.5%{transform:translate(-114.91px,365.22px)}63.8889%{transform:translate(-129.10px,355.73px)}65.2778%{transform:translate(-142.13px,345.01px)}66.6667%{transform:translate(-153.92px,333.13px)}68.0556%{transform:translate(-164.37px,320.18px)}69.4444%{transform:translate(-173.39px,306.27px)}70.8333%{transform:translate(-180.93px,291.50px)}72.2222%{transform:translate(-186.91px,275.98px)}73.6111%{transform:translate(-191.31px,259.83px)}75%{transform:translate(-194.08px,243.18px)}76.3889%{transform:translate(-195.20px,226.14px)}77.7778%{transform:translate(-194.67px,208.86px)}79.1667%{transform:translate(-192.49px,191.45px)}80.5556%{transform:translate(-188.67px,174.07px)}81.9444%{transform:translate(-183.24px,156.82px)}83.3333%{transform:translate(-176.25px,139.86px)}84.7222%{transform:translate(-167.75px,123.30px)}86.1111%{transform:translate(-157.80px,107.27px)}87.5%{transform:translate(-146.48px,91.90px)}88.8889%{transform:translate(-133.88px,77.30px)}90.2778%{transform:translate(-120.09px,63.58px)}91.6667%{transform:translate(-105.21px,50.85px)}93.0556%{transform:translate(-89.37px,39.20px)}94.4444%{transform:translate(-72.67px,28.73px)}95.8333%{transform:translate(-55.25px,19.50px)}97.2222%{transform:translate(-37.24px,11.60px)}98.6111%{transform:translate(-18.78px,5.09px)}100%{transform:translate(0.00px,0.00px)}}@keyframes ecosystem-orbit-2{0%{transform:translate(0.00px,0.00px)}1.3889%{transform:translate(12.60px,14.60px)}2.7778%{transform:translate(23.92px,29.97px)}4.1667%{transform:translate(33.87px,46.00px)}5.5556%{transform:translate(42.37px,62.56px)}6.9444%{transform:translate(49.36px,79.53px)}8.3333%{transform:translate(54.78px,96.77px)}9.7222%{transform:translate(58.60px,114.16px)}11.1111%{transform:translate(60.79px,131.56px)}12.5%{transform:translate(61.32px,148.85px)}13.8889%{transform:translate(60.20px,165.88px)}15.2778%{transform:translate(57.43px,182.54px)}16.6667%{transform:translate(53.03px,198.68px)}18.0556%{transform:translate(47.05px,214.20px)}19.4444%{transform:translate(39.51px,228.97px)}20.8333%{transform:translate(30.49px,242.88px)}22.2222%{transform:translate(20.04px,255.83px)}23.6111%{transform:translate(8.25px,267.71px)}25%{transform:translate(-4.79px,278.44px)}26.3889%{transform:translate(-18.98px,287.93px)}27.7778%{transform:translate(-34.21px,296.11px)}29.1667%{transform:translate(-50.38px,302.92px)}30.5556%{transform:translate(-67.34px,308.30px)}31.9444%{transform:translate(-84.99px,312.23px)}33.3333%{transform:translate(-103.18px,314.66px)}34.7222%{transform:translate(-121.77px,315.57px)}36.1111%{transform:translate(-140.62px,314.97px)}37.5%{transform:translate(-159.60px,312.86px)}38.8889%{transform:translate(-178.54px,309.24px)}40.2778%{transform:translate(-197.32px,304.16px)}41.6667%{transform:translate(-215.78px,297.64px)}43.0556%{transform:translate(-233.79px,289.74px)}44.4444%{transform:translate(-251.21px,280.52px)}45.8333%{transform:translate(-267.91px,270.04px)}47.2222%{transform:translate(-283.76px,258.40px)}48.6111%{transform:translate(-298.63px,245.66px)}50%{transform:translate(-312.42px,231.95px)}51.3889%{transform:translate(-325.03px,217.35px)}52.7778%{transform:translate(-336.34px,201.97px)}54.1667%{transform:translate(-346.29px,185.95px)}55.5556%{transform:translate(-354.79px,169.39px)}56.9444%{transform:translate(-361.78px,152.42px)}58.3333%{transform:translate(-367.21px,135.18px)}59.7222%{transform:translate(-371.03px,117.79px)}61.1111%{transform:translate(-373.21px,100.38px)}62.5%{transform:translate(-373.74px,83.10px)}63.8889%{transform:translate(-372.62px,66.07px)}65.2778%{transform:translate(-369.85px,49.41px)}66.6667%{transform:translate(-365.46px,33.26px)}68.0556%{transform:translate(-359.47px,17.74px)}69.4444%{transform:translate(-351.93px,2.97px)}70.8333%{transform:translate(-342.91px,-10.94px)}72.2222%{transform:translate(-332.46px,-23.88px)}73.6111%{transform:translate(-320.68px,-35.76px)}75%{transform:translate(-307.64px,-46.49px)}76.3889%{transform:translate(-293.45px,-55.98px)}77.7778%{transform:translate(-278.21px,-64.16px)}79.1667%{transform:translate(-262.05px,-70.97px)}80.5556%{transform:translate(-245.08px,-76.36px)}81.9444%{transform:translate(-227.43px,-80.28px)}83.3333%{transform:translate(-209.24px,-82.71px)}84.7222%{transform:translate(-190.65px,-83.63px)}86.1111%{transform:translate(-171.80px,-83.03px)}87.5%{transform:translate(-152.83px,-80.91px)}88.8889%{transform:translate(-133.88px,-77.30px)}90.2778%{transform:translate(-115.11px,-72.21px)}91.6667%{transform:translate(-96.64px,-65.69px)}93.0556%{transform:translate(-78.63px,-57.79px)}94.4444%{transform:translate(-61.21px,-48.57px)}95.8333%{transform:translate(-44.51px,-38.10px)}97.2222%{transform:translate(-28.67px,-26.45px)}98.6111%{transform:translate(-13.79px,-13.72px)}100%{transform:translate(0.00px,0.00px)}}@keyframes ecosystem-orbit-3{0%{transform:translate(0.00px,0.00px)}1.3889%{transform:translate(6.34px,-18.22px)}2.7778%{transform:translate(14.00px,-35.70px)}4.1667%{transform:translate(22.90px,-52.33px)}5.5556%{transform:translate(32.99px,-67.97px)}6.9444%{transform:translate(44.19px,-82.51px)}8.3333%{transform:translate(56.41px,-95.83px)}9.7222%{transform:translate(69.56px,-107.83px)}11.1111%{transform:translate(83.54px,-118.43px)}12.5%{transform:translate(98.24px,-127.53px)}13.8889%{transform:translate(113.56px,-135.07px)}15.2778%{transform:translate(129.37px,-141.00px)}16.6667%{transform:translate(145.55px,-145.27px)}18.0556%{transform:translate(161.98px,-147.84px)}19.4444%{transform:translate(178.54px,-148.70px)}20.8333%{transform:translate(195.10px,-147.84px)}22.2222%{transform:translate(211.53px,-145.27px)}23.6111%{transform:translate(227.72px,-141.00px)}25%{transform:translate(243.53px,-135.07px)}26.3889%{transform:translate(258.84px,-127.53px)}27.7778%{transform:translate(273.54px,-118.43px)}29.1667%{transform:translate(287.52px,-107.83px)}30.5556%{transform:translate(300.67px,-95.83px)}31.9444%{transform:translate(312.89px,-82.51px)}33.3333%{transform:translate(324.09px,-67.97px)}34.7222%{transform:translate(334.18px,-52.33px)}36.1111%{transform:translate(343.09px,-35.70px)}37.5%{transform:translate(350.74px,-18.22px)}38.8889%{transform:translate(357.08px,0.00px)}40.2778%{transform:translate(362.07px,18.80px)}41.6667%{transform:translate(365.66px,38.05px)}43.0556%{transform:translate(367.82px,57.60px)}44.4444%{transform:translate(368.54px,77.30px)}45.8333%{transform:translate(367.82px,96.99px)}47.2222%{transform:translate(365.66px,116.54px)}48.6111%{transform:translate(362.07px,135.79px)}50%{transform:translate(357.08px,154.59px)}51.3889%{transform:translate(350.74px,172.81px)}52.7778%{transform:translate(343.09px,190.30px)}54.1667%{transform:translate(334.18px,206.92px)}55.5556%{transform:translate(324.09px,222.57px)}56.9444%{transform:translate(312.89px,237.10px)}58.3333%{transform:translate(300.67px,250.42px)}59.7222%{transform:translate(287.52px,262.42px)}61.1111%{transform:translate(273.54px,273.02px)}62.5%{transform:translate(258.84px,282.12px)}63.8889%{transform:translate(243.53px,289.67px)}65.2778%{transform:translate(227.72px,295.60px)}66.6667%{transform:translate(211.53px,299.86px)}68.0556%{transform:translate(195.10px,302.44px)}69.4444%{transform:translate(178.54px,303.30px)}70.8333%{transform:translate(161.98px,302.44px)}72.2222%{transform:translate(145.55px,299.86px)}73.6111%{transform:translate(129.37px,295.60px)}75%{transform:translate(113.56px,289.67px)}76.3889%{transform:translate(98.24px,282.12px)}77.7778%{transform:translate(83.54px,273.02px)}79.1667%{transform:translate(69.56px,262.42px)}80.5556%{transform:translate(56.41px,250.42px)}81.9444%{transform:translate(44.19px,237.10px)}83.3333%{transform:translate(32.99px,222.57px)}84.7222%{transform:translate(22.90px,206.92px)}86.1111%{transform:translate(14.00px,190.30px)}87.5%{transform:translate(6.34px,172.81px)}88.8889%{transform:translate(0.00px,154.59px)}90.2778%{transform:translate(-4.98px,135.79px)}91.6667%{transform:translate(-8.57px,116.54px)}93.0556%{transform:translate(-10.74px,96.99px)}94.4444%{transform:translate(-11.46px,77.30px)}95.8333%{transform:translate(-10.74px,57.60px)}97.2222%{transform:translate(-8.57px,38.05px)}98.6111%{transform:translate(-4.98px,18.80px)}100%{transform:translate(0.00px,0.00px)}}@keyframes ecosystem-orbit-4{0%{transform:translate(0.00px,0.00px)}1.3889%{transform:translate(-6.34px,18.22px)}2.7778%{transform:translate(-14.00px,35.70px)}4.1667%{transform:translate(-22.90px,52.33px)}5.5556%{transform:translate(-32.99px,67.97px)}6.9444%{transform:translate(-44.19px,82.51px)}8.3333%{transform:translate(-56.41px,95.83px)}9.7222%{transform:translate(-69.56px,107.83px)}11.1111%{transform:translate(-83.54px,118.43px)}12.5%{transform:translate(-98.24px,127.53px)}13.8889%{transform:translate(-113.56px,135.07px)}15.2778%{transform:translate(-129.37px,141.00px)}16.6667%{transform:translate(-145.55px,145.27px)}18.0556%{transform:translate(-161.98px,147.84px)}19.4444%{transform:translate(-178.54px,148.70px)}20.8333%{transform:translate(-195.10px,147.84px)}22.2222%{transform:translate(-211.53px,145.27px)}23.6111%{transform:translate(-227.72px,141.00px)}25%{transform:translate(-243.53px,135.07px)}26.3889%{transform:translate(-258.84px,127.53px)}27.7778%{transform:translate(-273.54px,118.43px)}29.1667%{transform:translate(-287.52px,107.83px)}30.5556%{transform:translate(-300.67px,95.83px)}31.9444%{transform:translate(-312.89px,82.51px)}33.3333%{transform:translate(-324.09px,67.97px)}34.7222%{transform:translate(-334.18px,52.33px)}36.1111%{transform:translate(-343.09px,35.70px)}37.5%{transform:translate(-350.74px,18.22px)}38.8889%{transform:translate(-357.08px,0.00px)}40.2778%{transform:translate(-362.07px,-18.80px)}41.6667%{transform:translate(-365.66px,-38.05px)}43.0556%{transform:translate(-367.82px,-57.60px)}44.4444%{transform:translate(-368.54px,-77.30px)}45.8333%{transform:translate(-367.82px,-96.99px)}47.2222%{transform:translate(-365.66px,-116.54px)}48.6111%{transform:translate(-362.07px,-135.79px)}50%{transform:translate(-357.08px,-154.59px)}51.3889%{transform:translate(-350.74px,-172.81px)}52.7778%{transform:translate(-343.09px,-190.30px)}54.1667%{transform:translate(-334.18px,-206.92px)}55.5556%{transform:translate(-324.09px,-222.57px)}56.9444%{transform:translate(-312.89px,-237.10px)}58.3333%{transform:translate(-300.67px,-250.42px)}59.7222%{transform:translate(-287.52px,-262.42px)}61.1111%{transform:translate(-273.54px,-273.02px)}62.5%{transform:translate(-258.84px,-282.12px)}63.8889%{transform:translate(-243.53px,-289.67px)}65.2778%{transform:translate(-227.72px,-295.60px)}66.6667%{transform:translate(-211.53px,-299.86px)}68.0556%{transform:translate(-195.10px,-302.44px)}69.4444%{transform:translate(-178.54px,-303.30px)}70.8333%{transform:translate(-161.98px,-302.44px)}72.2222%{transform:translate(-145.55px,-299.86px)}73.6111%{transform:translate(-129.37px,-295.60px)}75%{transform:translate(-113.56px,-289.67px)}76.3889%{transform:translate(-98.24px,-282.12px)}77.7778%{transform:translate(-83.54px,-273.02px)}79.1667%{transform:translate(-69.56px,-262.42px)}80.5556%{transform:translate(-56.41px,-250.42px)}81.9444%{transform:translate(-44.19px,-237.10px)}83.3333%{transform:translate(-32.99px,-222.57px)}84.7222%{transform:translate(-22.90px,-206.92px)}86.1111%{transform:translate(-14.00px,-190.30px)}87.5%{transform:translate(-6.34px,-172.81px)}88.8889%{transform:translate(0.00px,-154.59px)}90.2778%{transform:translate(4.98px,-135.79px)}91.6667%{transform:translate(8.57px,-116.54px)}93.0556%{transform:translate(10.74px,-96.99px)}94.4444%{transform:translate(11.46px,-77.30px)}95.8333%{transform:translate(10.74px,-57.60px)}97.2222%{transform:translate(8.57px,-38.05px)}98.6111%{transform:translate(4.98px,-18.80px)}100%{transform:translate(0.00px,0.00px)}}@keyframes ecosystem-orbit-5{0%{transform:translate(0.00px,0.00px)}1.3889%{transform:translate(-12.60px,-14.60px)}2.7778%{transform:translate(-23.92px,-29.97px)}4.1667%{transform:translate(-33.87px,-46.00px)}5.5556%{transform:translate(-42.37px,-62.56px)}6.9444%{transform:translate(-49.36px,-79.53px)}8.3333%{transform:translate(-54.78px,-96.77px)}9.7222%{transform:translate(-58.60px,-114.16px)}11.1111%{transform:translate(-60.79px,-131.56px)}12.5%{transform:translate(-61.32px,-148.85px)}13.8889%{transform:translate(-60.20px,-165.88px)}15.2778%{transform:translate(-57.43px,-182.54px)}16.6667%{transform:translate(-53.03px,-198.68px)}18.0556%{transform:translate(-47.05px,-214.20px)}19.4444%{transform:translate(-39.51px,-228.97px)}20.8333%{transform:translate(-30.49px,-242.88px)}22.2222%{transform:translate(-20.04px,-255.83px)}23.6111%{transform:translate(-8.25px,-267.71px)}25%{transform:translate(4.79px,-278.44px)}26.3889%{transform:translate(18.98px,-287.93px)}27.7778%{transform:translate(34.21px,-296.11px)}29.1667%{transform:translate(50.38px,-302.92px)}30.5556%{transform:translate(67.34px,-308.30px)}31.9444%{transform:translate(84.99px,-312.23px)}33.3333%{transform:translate(103.18px,-314.66px)}34.7222%{transform:translate(121.77px,-315.57px)}36.1111%{transform:translate(140.62px,-314.97px)}37.5%{transform:translate(159.60px,-312.86px)}38.8889%{transform:translate(178.54px,-309.24px)}40.2778%{transform:translate(197.32px,-304.16px)}41.6667%{transform:translate(215.78px,-297.64px)}43.0556%{transform:translate(233.79px,-289.74px)}44.4444%{transform:translate(251.21px,-280.52px)}45.8333%{transform:translate(267.91px,-270.04px)}47.2222%{transform:translate(283.76px,-258.40px)}48.6111%{transform:translate(298.63px,-245.66px)}50%{transform:translate(312.42px,-231.95px)}51.3889%{transform:translate(325.03px,-217.35px)}52.7778%{transform:translate(336.34px,-201.97px)}54.1667%{transform:translate(346.29px,-185.95px)}55.5556%{transform:translate(354.79px,-169.39px)}56.9444%{transform:translate(361.78px,-152.42px)}58.3333%{transform:translate(367.21px,-135.18px)}59.7222%{transform:translate(371.03px,-117.79px)}61.1111%{transform:translate(373.21px,-100.38px)}62.5%{transform:translate(373.74px,-83.10px)}63.8889%{transform:translate(372.62px,-66.07px)}65.2778%{transform:translate(369.85px,-49.41px)}66.6667%{transform:translate(365.46px,-33.26px)}68.0556%{transform:translate(359.47px,-17.74px)}69.4444%{transform:translate(351.93px,-2.97px)}70.8333%{transform:translate(342.91px,10.94px)}72.2222%{transform:translate(332.46px,23.88px)}73.6111%{transform:translate(320.68px,35.76px)}75%{transform:translate(307.64px,46.49px)}76.3889%{transform:translate(293.45px,55.98px)}77.7778%{transform:translate(278.21px,64.16px)}79.1667%{transform:translate(262.05px,70.97px)}80.5556%{transform:translate(245.08px,76.36px)}81.9444%{transform:translate(227.43px,80.28px)}83.3333%{transform:translate(209.24px,82.71px)}84.7222%{transform:translate(190.65px,83.63px)}86.1111%{transform:translate(171.80px,83.03px)}87.5%{transform:translate(152.83px,80.91px)}88.8889%{transform:translate(133.88px,77.30px)}90.2778%{transform:translate(115.11px,72.21px)}91.6667%{transform:translate(96.64px,65.69px)}93.0556%{transform:translate(78.63px,57.79px)}94.4444%{transform:translate(61.21px,48.57px)}95.8333%{transform:translate(44.51px,38.10px)}97.2222%{transform:translate(28.67px,26.45px)}98.6111%{transform:translate(13.79px,13.72px)}100%{transform:translate(0.00px,0.00px)}}@keyframes ecosystem-orbit-6{0%{transform:translate(0.00px,0.00px)}1.3889%{transform:translate(-18.95px,3.61px)}2.7778%{transform:translate(-37.92px,5.73px)}4.1667%{transform:translate(-56.77px,6.33px)}5.5556%{transform:translate(-75.36px,5.41px)}6.9444%{transform:translate(-93.55px,2.98px)}8.3333%{transform:translate(-111.20px,-0.94px)}9.7222%{transform:translate(-128.17px,-6.33px)}11.1111%{transform:translate(-144.33px,-13.14px)}12.5%{transform:translate(-159.57px,-21.32px)}13.8889%{transform:translate(-173.76px,-30.81px)}15.2778%{transform:translate(-186.79px,-41.53px)}16.6667%{transform:translate(-198.58px,-53.41px)}18.0556%{transform:translate(-209.03px,-66.36px)}19.4444%{transform:translate(-218.05px,-80.27px)}20.8333%{transform:translate(-225.59px,-95.04px)}22.2222%{transform:translate(-231.57px,-110.56px)}23.6111%{transform:translate(-235.97px,-126.71px)}25%{transform:translate(-238.74px,-143.36px)}26.3889%{transform:translate(-239.86px,-160.40px)}27.7778%{transform:translate(-239.33px,-177.68px)}29.1667%{transform:translate(-237.15px,-195.08px)}30.5556%{transform:translate(-233.33px,-212.47px)}31.9444%{transform:translate(-227.90px,-229.72px)}33.3333%{transform:translate(-220.91px,-246.68px)}34.7222%{transform:translate(-212.41px,-263.24px)}36.1111%{transform:translate(-202.46px,-279.27px)}37.5%{transform:translate(-191.14px,-294.64px)}38.8889%{transform:translate(-178.54px,-309.24px)}40.2778%{transform:translate(-164.75px,-322.96px)}41.6667%{transform:translate(-149.87px,-335.69px)}43.0556%{transform:translate(-134.03px,-347.34px)}44.4444%{transform:translate(-117.33px,-357.81px)}45.8333%{transform:translate(-99.91px,-367.04px)}47.2222%{transform:translate(-81.90px,-374.94px)}48.6111%{transform:translate(-63.44px,-381.45px)}50%{transform:translate(-44.66px,-386.54px)}51.3889%{transform:translate(-25.71px,-390.15px)}52.7778%{transform:translate(-6.74px,-392.27px)}54.1667%{transform:translate(12.11px,-392.87px)}55.5556%{transform:translate(30.70px,-391.95px)}56.9444%{transform:translate(48.89px,-389.52px)}58.3333%{transform:translate(66.54px,-385.60px)}59.7222%{transform:translate(83.51px,-380.21px)}61.1111%{transform:translate(99.67px,-373.40px)}62.5%{transform:translate(114.91px,-365.22px)}63.8889%{transform:translate(129.10px,-355.73px)}65.2778%{transform:translate(142.13px,-345.01px)}66.6667%{transform:translate(153.92px,-333.13px)}68.0556%{transform:translate(164.37px,-320.18px)}69.4444%{transform:translate(173.39px,-306.27px)}70.8333%{transform:translate(180.93px,-291.50px)}72.2222%{transform:translate(186.91px,-275.98px)}73.6111%{transform:translate(191.31px,-259.83px)}75%{transform:translate(194.08px,-243.18px)}76.3889%{transform:translate(195.20px,-226.14px)}77.7778%{transform:translate(194.67px,-208.86px)}79.1667%{transform:translate(192.49px,-191.45px)}80.5556%{transform:translate(188.67px,-174.07px)}81.9444%{transform:translate(183.24px,-156.82px)}83.3333%{transform:translate(176.25px,-139.86px)}84.7222%{transform:translate(167.75px,-123.30px)}86.1111%{transform:translate(157.80px,-107.27px)}87.5%{transform:translate(146.48px,-91.90px)}88.8889%{transform:translate(133.88px,-77.30px)}90.2778%{transform:translate(120.09px,-63.58px)}91.6667%{transform:translate(105.21px,-50.85px)}93.0556%{transform:translate(89.37px,-39.20px)}94.4444%{transform:translate(72.67px,-28.73px)}95.8333%{transform:translate(55.25px,-19.50px)}97.2222%{transform:translate(37.24px,-11.60px)}98.6111%{transform:translate(18.78px,-5.09px)}100%{transform:translate(0.00px,0.00px)}}@media(prefers-reduced-motion:reduce){#public-node-1,#public-node-2,#public-node-3,#public-node-4,#public-node-5,#public-node-6{animation:none!important}}"


def animated_hero(data):
    return hero(data).replace('</svg>', '<style>' + HERO_ORBIT_CSS + '</style></svg>')
