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
<circle cx="300" cy="310" r="245" fill="none" stroke="#424b91" opacity=".22"/>
<path d="M250 92 C453 32 560 390 360 548 C180 650 38 274 250 92 Z" fill="none" stroke="#8272d5" stroke-width="1.25" opacity=".64"/>
<path d="M447 164 C596 273 252 578 104 452 C-14 324 318 58 447 164 Z" fill="none" stroke="#54b2ea" stroke-width="1.35" opacity=".72"/>
<path d="M92 224 C166 78 568 155 472 340 C400 508 7 430 92 224 Z" fill="none" stroke="#9480e7" stroke-width="1.25" opacity=".65"/>
<ellipse cx="300" cy="310" rx="255" ry="130" transform="rotate(32 300 310)" fill="none" stroke="#555aa1" opacity=".33"/>
<ellipse cx="300" cy="310" rx="247" ry="139" transform="rotate(-38 300 310)" fill="none" stroke="#426caa" opacity=".28"/>
<g fill="#a2d9ff">
<circle cx="163" cy="142" r="2.9"/><circle cx="390" cy="137" r="3.1"/><circle cx="446" cy="239" r="2.7"/><circle cx="408" cy="463" r="3"/><circle cx="221" cy="516" r="2.8"/><circle cx="127" cy="362" r="2.5"/>
</g>
<circle cx="300" cy="310" r="158" fill="url(#@P@-core-halo)"/>
<circle cx="300" cy="310" r="108" fill="url(#@P@-core)" stroke="url(#@P@-rim)" stroke-width="2.2"/>
<circle cx="300" cy="310" r="101" fill="none" stroke="#a397ea" opacity=".23"/>
<path d="M207 260 C237 205 292 190 342 209" fill="none" stroke="#d2c4ff" stroke-width="2" opacity=".72"/>
<path d="M398 350 C383 394 339 419 292 417" fill="none" stroke="#a0e7ff" stroke-width="2.5" opacity=".85"/>
</g>
<g id="@P@-static-helix" transform="translate(171 175) scale(.43)">@HELIX@</g>'''
ECOSYSTEM_NODES = (
    ("k8s", "#k8s", "GitOps platform", '''<g transform="translate(250 92)"><g id="@P@-node-1">
<circle id="@P@-node-1-halo" r="41" fill="#9474ec" opacity=".10"/>
<rect id="@P@-node-1-pill" x="16" y="-21" width="104" height="42" rx="21" fill="#11172e" stroke="#8c79c8" stroke-width="1.25"/>
<circle id="@P@-node-1-orb" r="30" fill="url(#@P@-violet)" stroke="#c5adff" stroke-width="1.6"/>
<path d="M-25 -14 C-16 -27 4 -30 16 -23" fill="none" stroke="#f1f2ff" stroke-width="1.5" opacity=".46"/>
<path d="M-9 -10 V10 M-9 1 C4 1 10 -1 10 -8" fill="none" stroke="#f1f2ff" stroke-width="2.5"/><circle cx="-9" cy="-13" r="4" fill="#222750" stroke="#f1f2ff" stroke-width="2.5"/><circle cx="-9" cy="13" r="4" fill="#222750" stroke="#f1f2ff" stroke-width="2.5"/><circle cx="10" cy="-11" r="4" fill="#222750" stroke="#f1f2ff" stroke-width="2.5"/>
<text x="38" y="6" font-family="Arial, sans-serif" font-size="18" font-weight="600" fill="#f1f2ff">GitOps</text>
</g></g>'''),
    ("infra", "#infra", "Cloud infrastructure", '''<g transform="translate(447 164)"><g id="@P@-node-2">
<circle id="@P@-node-2-halo" r="41" fill="#4ba8ff" opacity=".10"/>
<rect id="@P@-node-2-pill" x="16" y="-21" width="96" height="42" rx="21" fill="#11172e" stroke="#649fe2" stroke-width="1.25"/>
<circle id="@P@-node-2-orb" r="30" fill="url(#@P@-blue)" stroke="#8ed2ff" stroke-width="1.6"/>
<path d="M-25 -14 C-16 -27 4 -30 16 -23" fill="none" stroke="#f1f2ff" stroke-width="1.5" opacity=".46"/>
<path d="M-14 10 C-25 9 -23 -6 -11 -7 C-9 -21 10 -21 12 -7 C24 -7 25 10 14 10 Z" fill="none" stroke="#f1f2ff" stroke-width="2.6"/>
<text x="38" y="6" font-family="Arial, sans-serif" font-size="18" font-weight="600" fill="#f1f2ff">Cloud</text>
</g></g>'''),
    ("fastapi", "#fastapi", "Applications and services", '''<g transform="translate(92 224)"><g id="@P@-node-3">
<circle id="@P@-node-3-halo" r="41" fill="#4ba8ff" opacity=".10"/>
<rect id="@P@-node-3-pill" x="16" y="-21" width="85" height="42" rx="21" fill="#11172e" stroke="#649fe2" stroke-width="1.25"/>
<circle id="@P@-node-3-orb" r="30" fill="url(#@P@-blue)" stroke="#8ed2ff" stroke-width="1.6"/>
<path d="M-25 -14 C-16 -27 4 -30 16 -23" fill="none" stroke="#f1f2ff" stroke-width="1.5" opacity=".46"/>
<path d="M-16 -7 L0 -17 16 -7 0 3 Z M-16 0 L0 10 16 0 M-16 7 L0 17 16 7" fill="none" stroke="#f1f2ff" stroke-width="2.5"/>
<text x="38" y="6" font-family="Arial, sans-serif" font-size="18" font-weight="600" fill="#f1f2ff">Apps</text>
</g></g>'''),
    ("context", "#context-layer", "Context Layer, coming soon", '''<g transform="translate(472 340)"><g id="@P@-node-4">
<circle id="@P@-node-4-halo" r="41" fill="#9474ec" opacity=".10"/>
<rect id="@P@-node-4-pill" x="16" y="-21" width="109" height="42" rx="21" fill="#11172e" stroke="#8c79c8" stroke-width="1.25"/>
<circle id="@P@-node-4-orb" r="30" fill="url(#@P@-violet)" stroke="#c5adff" stroke-width="1.6"/>
<path d="M-25 -14 C-16 -27 4 -30 16 -23" fill="none" stroke="#f1f2ff" stroke-width="1.5" opacity=".46"/>
<ellipse cx="0" cy="-11" rx="13" ry="5.5" fill="none" stroke="#f1f2ff" stroke-width="2.5"/><path d="M-13 -11 V11 C-13 18 13 18 13 11 V-11 M-13 0 C-13 7 13 7 13 0" fill="none" stroke="#f1f2ff" stroke-width="2.5"/>
<text x="38" y="-1" font-family="Arial, sans-serif" font-size="18" font-weight="600" fill="#f1f2ff">Context</text>
<text x="38" y="13" font-family="Arial, sans-serif" font-size="10" font-weight="600" fill="#c4b6ff">SOON</text>
</g></g>'''),
    ("agents", "#agents-preview", "AI-assisted operations, coming soon", '''<g transform="translate(104 452)"><g id="@P@-node-5">
<circle id="@P@-node-5-halo" r="41" fill="#9474ec" opacity=".10"/>
<rect id="@P@-node-5-pill" x="16" y="-21" width="106" height="42" rx="21" fill="#11172e" stroke="#8c79c8" stroke-width="1.25"/>
<circle id="@P@-node-5-orb" r="30" fill="url(#@P@-violet)" stroke="#c5adff" stroke-width="1.6"/>
<path d="M-25 -14 C-16 -27 4 -30 16 -23" fill="none" stroke="#f1f2ff" stroke-width="1.5" opacity=".46"/>
<path d="M-4 -18 L1 -5 14 0 1 5 -4 18 -9 5 -22 0 -9 -5 Z M14 -15 L17 -8 24 -5 17 -2 14 5 11 -2 4 -5 11 -8 Z" fill="none" stroke="#f1f2ff" stroke-width="2.1"/>
<text x="38" y="-1" font-family="Arial, sans-serif" font-size="18" font-weight="600" fill="#f1f2ff">Agents</text>
<text x="38" y="13" font-family="Arial, sans-serif" font-size="10" font-weight="600" fill="#c4b6ff">SOON</text>
</g></g>'''),
    ("ai", None, "Ask ChatGPT about Jenya using public sources", '''<g transform="translate(360 548)"><g id="@P@-node-6">
<circle id="@P@-node-6-halo" r="41" fill="#4ba8ff" opacity=".10"/>
<rect id="@P@-node-6-pill" x="16" y="-21" width="174" height="42" rx="21" fill="#11172e" stroke="#649fe2" stroke-width="1.25"/>
<circle id="@P@-node-6-orb" r="30" fill="url(#@P@-blue)" stroke="#8ed2ff" stroke-width="1.6"/>
<path d="M-25 -14 C-16 -27 4 -30 16 -23" fill="none" stroke="#f1f2ff" stroke-width="1.5" opacity=".46"/>
<path d="M-12 -12 H12 C17 -12 19 -8 19 -3 V5 C19 10 15 13 10 13 H-4 L-15 21 V12 C-19 10 -20 7 -20 2 V-3 C-20 -9 -16 -12 -12 -12 Z" fill="none" stroke="#f1f2ff" stroke-width="2.5"/><g fill="#f1f2ff"><circle cx="-9" cy="0" r="2"/><circle cx="0" cy="0" r="2"/><circle cx="9" cy="0" r="2"/></g>
<text x="38" y="6" font-family="Arial, sans-serif" font-size="18" font-weight="600" fill="#f1f2ff">Ask ChatGPT</text>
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

# The animated desktop Profile uses the same composition and a bounded drift.
HERO_ORBIT_CSS = "#public-node-1,#public-node-2,#public-node-3,#public-node-4,#public-node-5,#public-node-6{animation:ecosystem-orbit 14s ease-in-out infinite}#public-node-1{animation-delay:-0s}#public-node-2{animation-delay:-2s}#public-node-3{animation-delay:-4s}#public-node-4{animation-delay:-6s}#public-node-5{animation-delay:-8s}#public-node-6{animation-delay:-10s}@keyframes ecosystem-orbit{0%,100%{transform:translate(0px,0px)}25%{transform:translate(6px,-7px)}50%{transform:translate(0px,-12px)}75%{transform:translate(-6px,-7px)}}@media(prefers-reduced-motion:reduce){#public-node-1,#public-node-2,#public-node-3,#public-node-4,#public-node-5,#public-node-6{animation:none!important}}"


def animated_hero(data):
    return hero(data).replace('</svg>', '<style>' + HERO_ORBIT_CSS + '</style></svg>')
