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


# Shared project diagrams. Flow is conceptual, not live status.
PROJECT_LAYOUTS = {
    "k8s": [
        "Conceptual Git desired state, reconciliation controller and cluster. Signals illustrate flow, not live status.",
        [
            [
                145,
                210,
                "Git / desired state",
                "M-30 -30 H14 L30 -14 V18 H-30 Z M14 -30 V-14 H30 M-15 -12 V8 M-15 -2 L10 -16 M-15 8 L10 8"
            ],
            [
                455,
                210,
                "Reconcile",
                "M-26 -5 A27 27 0 0 1 21 -20 L30 -20 M30 -20 V-31 M26 5 A27 27 0 0 1 -21 20 L-30 20 M-30 20 V31"
            ],
            [
                300,
                433,
                "Cluster",
                "M0 -30 L25 -16 V12 L0 27 -25 12 V-16 Z M-25 -16 L0 -2 25 -16 M0 -2 V27 M0 -30 V-2"
            ]
        ],
        [
            "M145 210 C240 145 360 145 455 210",
            "M455 210 C455 318 382 368 300 433"
        ],
        "M300 433 C218 368 145 318 145 210"
    ],
    "infra": [
        "Conceptual provisioning, bootstrap and delivery layers. Signals illustrate sequence, not a running cloud environment.",
        [
            [
                300,
                150,
                "Provisioning",
                "M-30 -10 L0 -29 30 -10 0 9 Z M-30 -1 L0 18 30 -1 M-30 8 L0 27 30 8"
            ],
            [
                300,
                313,
                "Bootstrap",
                "M-28 -27 H28 V-6 H-28 Z M-28 0 H28 V21 H-28 Z M-19 -16 H-14 M-19 10 H-14 M4 -16 H19 M4 10 H19"
            ],
            [
                300,
                476,
                "Delivery",
                "M-26 -20 H26 V18 H-26 Z M0 -35 V5 M-12 -7 L0 5 12 -7 M-18 25 H18"
            ]
        ],
        [
            "M300 150 C186 200 186 263 300 313",
            "M300 313 C414 363 414 426 300 476"
        ],
        ""
    ],
    "fastapi": [
        "Conceptual browser interface, API and conversation state. Distinct request and response signals are illustrative, not telemetry.",
        [
            [
                145,
                210,
                "Browser / UI",
                "M-30 -26 H30 V20 H-30 Z M-30 -12 H30 M-21 -19 H-16 M-10 -19 H-5 M-18 -1 H18 M-18 9 H6"
            ],
            [
                455,
                210,
                "API / service",
                "M-12 -25 L-30 -3 -12 19 M12 -25 L30 -3 12 19 M7 -30 L-7 24"
            ],
            [
                300,
                433,
                "State / dialog",
                "M-29 -25 H29 V11 H1 L-14 25 V11 H-29 Z M-18 -12 H18 M-18 -2 H10"
            ]
        ],
        [
            "M145 210 C235 133 365 133 455 210",
            "M455 210 C455 320 382 383 300 433"
        ],
        "M300 433 C218 383 145 320 145 210"
    ]
}

PROJECT_COLORS = ('#69dbff', '#b5a4ff', '#d1a1ff')
PROJECT_SURFACES = ('#294367', '#3d316a', '#432e5f')


def project_core(kind):
    _, nodes, edges, return_edge = PROJECT_LAYOUTS[kind]
    parts = []
    for i, d in enumerate(edges):
        parts.append(f'<path d="{d}" fill="none" stroke="url(#strand)" stroke-width="2" opacity=".62"/><path id="signal-{i+1}" d="{d}" fill="none" stroke="{PROJECT_COLORS[i]}" stroke-width="3" stroke-dasharray="14 440" opacity=".8"/>')
    if return_edge:
        parts.append(f'<path d="{return_edge}" fill="none" stroke="url(#strand)" stroke-width="1.5" opacity=".44" stroke-dasharray="5 8"/>')
        if kind == 'fastapi':
            parts.append(f'<path id="signal-3" d="{return_edge}" fill="none" stroke="#d1a1ff" stroke-width="3" stroke-dasharray="14 440" opacity=".8"/>')
    for i, (x, y, label, icon) in enumerate(nodes):
        c, j = PROJECT_COLORS[i], i+1
        mid = PROJECT_SURFACES[i]
        parts.append(f'<g transform="translate({x} {y})"><defs><radialGradient id="node-{j}-surface" cx=".35" cy=".28" r=".80"><stop stop-color="{c}"/><stop offset=".38" stop-color="{mid}"/><stop offset=".83" stop-color="#131a35"/><stop offset="1" stop-color="{c}"/></radialGradient></defs><circle r="65" fill="{c}" opacity=".09"/><circle id="node-{j}-halo" r="61" fill="none" stroke="{c}" stroke-width="2" opacity=".18"/><circle id="node-{j}-core" r="53" fill="url(#node-{j}-surface)" stroke="{c}" stroke-width="1.5"/><path d="M-44 -20 C-34 -43 -7 -55 20 -44" fill="none" stroke="#eef0ff" stroke-width="1.6" opacity=".5"/><path id="node-{j}-icon" d="{icon}" fill="none" stroke="#eef0ff" stroke-width="2.5"/><text id="node-{j}-label" x="0" y="76" text-anchor="middle" fill="#e1e4ff" font-family="Arial, sans-serif" font-size="15">{escape(label)}</text><circle id="node-{j}-terminal" cx="0" cy="53" r="3" fill="{c}"/></g>')
    return ''.join(parts)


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
        core = project_core(kind)
    canvas = '<rect width="600" height="640" fill="#080c1c"/>' if background else ''
    return canvas + '<ellipse cx="300" cy="320" rx="300" ry="340" fill="url(#glow)"/>' + constellation(600, 640) + orbital + core


def artwork(kind, title):
    description = ('Original orbital line art with luminous blue and violet connections on a deep navy field.'
                   if kind == 'hero' else PROJECT_LAYOUTS[kind][0])
    return shell(600, 640, title, description, field(kind))


def project_artwork(kind, title):
    """Namespace the shared static artwork for its strictly scoped inline projection."""
    if kind not in PROJECT_LAYOUTS:
        raise ValueError('Unknown project artwork')
    prefix = f'project-{kind}-'
    svg = artwork(kind, title).replace('id="', f'id="{prefix}').replace('url(#', f'url(#{prefix}')
    svg = svg.replace('aria-labelledby="title desc"', f'aria-labelledby="{prefix}title {prefix}desc"')
    return svg.replace('<svg ', f'<svg id="{prefix}art" ', 1).replace('viewBox="0 0 600 640"', 'viewBox="0 45 600 540"', 1)


# A single vector composition is used for the website and Profile image variants.
# Only the inline website version wraps the six nodes in native links.
ECOSYSTEM_FIELD = '''<defs>
<radialGradient id="@P@-violet" cx=".35" cy=".28" r=".85"><stop stop-color="#8e79d7"/><stop offset=".55" stop-color="#39326c"/><stop offset=".88" stop-color="#2a214e"/><stop offset="1" stop-color="#9f88ed"/></radialGradient>
<radialGradient id="@P@-blue" cx=".35" cy=".28" r=".85"><stop stop-color="#579ad3"/><stop offset=".53" stop-color="#244779"/><stop offset=".89" stop-color="#172847"/><stop offset="1" stop-color="#65b7fa"/></radialGradient>
</defs>
<ellipse cx="300" cy="320" rx="300" ry="340" fill="url(#glow)"/>
<g id="@P@-field">
@STARS@
</g>
<circle cx="300" cy="310" r="224" fill="none" stroke="#525caa" opacity=".22"/>
<circle cx="300" cy="310" r="190" fill="none" stroke="#454b8b" opacity=".19" stroke-dasharray="2 12"/>
<ellipse id="@P@-track-1" cx="300" cy="310" rx="254" ry="90" transform="rotate(-32 300 310)" fill="none" stroke="#7f78dc" stroke-width="1" opacity=".29"/>
<ellipse id="@P@-track-2" cx="300" cy="310" rx="248" ry="100" transform="rotate(38 300 310)" fill="none" stroke="#65c6ea" stroke-width="1" opacity=".29"/>
<ellipse id="@P@-track-3" cx="300" cy="310" rx="237" ry="154" transform="rotate(90 300 310)" fill="none" stroke="#7974c9" stroke-width="1" opacity=".29"/>
<g id="@P@-static-helix" transform="translate(0 0)">@HELIX@</g>
<ellipse cx="300" cy="550" rx="95" ry="19" fill="none" stroke="#b39cff" opacity=".55"/>
<ellipse cx="300" cy="550" rx="132" ry="28" fill="none" stroke="#6464b2" opacity=".3"/>
<path d="M300 526 C175 485 240 425 153 399" fill="none" stroke="url(#strand)" opacity=".6"/>
<path d="M300 526 C425 485 360 425 447 399" fill="none" stroke="url(#strand)" opacity=".6"/>
<path d="M515.40 175.40 A254 90 -32 0 1 84.60 444.60" fill="none" stroke="#7f78dc" stroke-width="1.25" opacity=".36"/>
<path d="M495.43 462.68 A248 100 38 0 1 104.57 157.32" fill="none" stroke="#65c6ea" stroke-width="1.25" opacity=".36"/>
<path d="M300.00 547.00 A237 154 90 0 1 300.00 73.00" fill="none" stroke="#7974c9" stroke-width="1.25" opacity=".36"/>'''
ECOSYSTEM_NODES = (
    ("k8s", "#k8s", "GitOps platform", '''<g transform="translate(224.86 152.67)"><g id="@P@-node-1"><g transform="scale(.86)">
<circle id="@P@-node-1-halo" r="41" fill="#9474ec" opacity=".10"/>
<circle id="@P@-node-1-orb" r="30" fill="url(#@P@-violet)" stroke="#c5adff" stroke-width="1.6"/>
<path d="M-25 -14 C-16 -27 4 -30 16 -23" fill="none" stroke="#f1f2ff" stroke-width="1.5" opacity=".46"/>
<path d="M-9 -10 V10 M-9 1 C4 1 10 -1 10 -8" fill="none" stroke="#f1f2ff" stroke-width="2.5"/><circle cx="-9" cy="-13" r="4" fill="#222750" stroke="#f1f2ff" stroke-width="2.5"/><circle cx="-9" cy="13" r="4" fill="#222750" stroke="#f1f2ff" stroke-width="2.5"/><circle cx="10" cy="-11" r="4" fill="#222750" stroke="#f1f2ff" stroke-width="2.5"/>
<rect id="@P@-node-1-pill" x="-41" y="25" width="82" height="28" rx="14" fill="#11172e" stroke="#8c79c8" stroke-width="1.25"/>
<text x="0" y="44" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="600" fill="#f1f2ff">GitOps</text>
</g></g></g>'''),
    ("infra", "#infra", "Cloud infrastructure", '''<g transform="translate(366.40 176.60)"><g id="@P@-node-2"><g transform="scale(.86)">
<circle id="@P@-node-2-halo" r="41" fill="#4ba8ff" opacity=".10"/>
<circle id="@P@-node-2-orb" r="30" fill="url(#@P@-blue)" stroke="#8ed2ff" stroke-width="1.6"/>
<path d="M-25 -14 C-16 -27 4 -30 16 -23" fill="none" stroke="#f1f2ff" stroke-width="1.5" opacity=".46"/>
<path d="M-14 10 C-25 9 -23 -6 -11 -7 C-9 -21 10 -21 12 -7 C24 -7 25 10 14 10 Z" fill="none" stroke="#f1f2ff" stroke-width="2.6"/>
<rect id="@P@-node-2-pill" x="-38" y="25" width="76" height="28" rx="14" fill="#11172e" stroke="#649fe2" stroke-width="1.25"/>
<text x="0" y="44" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="600" fill="#f1f2ff">Cloud</text>
</g></g></g>'''),
    ("fastapi", "#fastapi", "Applications and services", '''<g transform="translate(146.00 310.00)"><g id="@P@-node-3"><g transform="scale(.86)">
<circle id="@P@-node-3-halo" r="41" fill="#4ba8ff" opacity=".10"/>
<circle id="@P@-node-3-orb" r="30" fill="url(#@P@-blue)" stroke="#8ed2ff" stroke-width="1.6"/>
<path d="M-25 -14 C-16 -27 4 -30 16 -23" fill="none" stroke="#f1f2ff" stroke-width="1.5" opacity=".46"/>
<path d="M-16 -7 L0 -17 16 -7 0 3 Z M-16 0 L0 10 16 0 M-16 7 L0 17 16 7" fill="none" stroke="#f1f2ff" stroke-width="2.5"/>
<rect id="@P@-node-3-pill" x="-34" y="25" width="68" height="28" rx="14" fill="#11172e" stroke="#649fe2" stroke-width="1.25"/>
<text x="0" y="44" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="600" fill="#f1f2ff">Apps</text>
</g></g></g>'''),
    ("context", "#context-layer", "Context Layer, coming soon", '''<g transform="translate(454.00 310.00)"><g id="@P@-node-4"><g transform="scale(.86)">
<circle id="@P@-node-4-halo" r="41" fill="#9474ec" opacity=".10"/>
<circle id="@P@-node-4-orb" r="30" fill="url(#@P@-violet)" stroke="#c5adff" stroke-width="1.6"/>
<path d="M-25 -14 C-16 -27 4 -30 16 -23" fill="none" stroke="#f1f2ff" stroke-width="1.5" opacity=".46"/>
<ellipse cx="0" cy="-11" rx="13" ry="5.5" fill="none" stroke="#f1f2ff" stroke-width="2.5"/><path d="M-13 -11 V11 C-13 18 13 18 13 11 V-11 M-13 0 C-13 7 13 7 13 0" fill="none" stroke="#f1f2ff" stroke-width="2.5"/>
<rect id="@P@-node-4-pill" x="-44" y="25" width="88" height="36" rx="14" fill="#11172e" stroke="#8c79c8" stroke-width="1.25"/>
<text x="0" y="41" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="600" fill="#f1f2ff">Context</text>
<text x="0" y="54" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" font-weight="600" fill="#c4b6ff">SOON</text>
</g></g></g>'''),
    ("agents", "#agents-preview", "AI-assisted operations, coming soon", '''<g transform="translate(233.60 443.40)"><g id="@P@-node-5"><g transform="scale(.86)">
<circle id="@P@-node-5-halo" r="41" fill="#9474ec" opacity=".10"/>
<circle id="@P@-node-5-orb" r="30" fill="url(#@P@-violet)" stroke="#c5adff" stroke-width="1.6"/>
<path d="M-25 -14 C-16 -27 4 -30 16 -23" fill="none" stroke="#f1f2ff" stroke-width="1.5" opacity=".46"/>
<path d="M-4 -18 L1 -5 14 0 1 5 -4 18 -9 5 -22 0 -9 -5 Z M14 -15 L17 -8 24 -5 17 -2 14 5 11 -2 4 -5 11 -8 Z" fill="none" stroke="#f1f2ff" stroke-width="2.1"/>
<rect id="@P@-node-5-pill" x="-42" y="25" width="84" height="36" rx="14" fill="#11172e" stroke="#8c79c8" stroke-width="1.25"/>
<text x="0" y="41" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="600" fill="#f1f2ff">Agents</text>
<text x="0" y="54" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" font-weight="600" fill="#c4b6ff">SOON</text>
</g></g></g>'''),
    ("ai", None, "Ask ChatGPT about Jenya using public sources", '''<g transform="translate(375.14 467.33)"><g id="@P@-node-6"><g transform="scale(.86)">
<circle id="@P@-node-6-halo" r="41" fill="#4ba8ff" opacity=".10"/>
<circle id="@P@-node-6-orb" r="30" fill="url(#@P@-blue)" stroke="#8ed2ff" stroke-width="1.6"/>
<path d="M-25 -14 C-16 -27 4 -30 16 -23" fill="none" stroke="#f1f2ff" stroke-width="1.5" opacity=".46"/>
<path d="M-12 -12 H12 C17 -12 19 -8 19 -3 V5 C19 10 15 13 10 13 H-4 L-15 21 V12 C-19 10 -20 7 -20 2 V-3 C-20 -9 -16 -12 -12 -12 Z" fill="none" stroke="#f1f2ff" stroke-width="2.5"/><g fill="#f1f2ff"><circle cx="-9" cy="0" r="2"/><circle cx="0" cy="0" r="2"/><circle cx="9" cy="0" r="2"/></g>
<rect id="@P@-node-6-pill" x="-62" y="25" width="124" height="28" rx="14" fill="#11172e" stroke="#649fe2" stroke-width="1.25"/>
<text x="0" y="44" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="600" fill="#f1f2ff">Ask ChatGPT</text>
</g></g></g>'''),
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
                'Six orbital navigation nodes around the full-height braided identity; Context and Agents are upcoming directions.',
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

# Shared 56-second projected orbits with depth cues; preserve the full-height helix.
# Synchronized phases keep the six independently tilted tracks separated.
HERO_ORBIT_CSS = "#public-node-1,#public-node-2,#public-node-3,#public-node-4,#public-node-5,#public-node-6{transform-box:view-box;transform-origin:0 0}#public-node-1{animation:ecosystem-orbit-1 56s linear infinite}#public-node-2{animation:ecosystem-orbit-2 56s linear infinite}#public-node-3{animation:ecosystem-orbit-3 56s linear infinite}#public-node-4{animation:ecosystem-orbit-4 56s linear infinite}#public-node-5{animation:ecosystem-orbit-5 56s linear infinite}#public-node-6{animation:ecosystem-orbit-6 56s linear infinite}@keyframes ecosystem-orbit-1{0%{transform:translate(0.00px,0.00px) scale(0.7734);opacity:0.7867}1.3889%{transform:translate(16.90px,6.62px) scale(0.7656);opacity:0.7805}2.7778%{transform:translate(34.24px,14.38px) scale(0.7588);opacity:0.7750}4.1667%{transform:translate(51.90px,23.24px) scale(0.7530);opacity:0.7704}5.5556%{transform:translate(69.73px,33.11px) scale(0.7482);opacity:0.7665}6.9444%{transform:translate(87.60px,43.93px) scale(0.7445);opacity:0.7636}8.3333%{transform:translate(105.38px,55.61px) scale(0.7418);opacity:0.7615}9.7222%{transform:translate(122.92px,68.07px) scale(0.7404);opacity:0.7603}11.1111%{transform:translate(140.11px,81.20px) scale(0.7400);opacity:0.7600}12.5%{transform:translate(156.80px,94.92px) scale(0.7408);opacity:0.7607}13.8889%{transform:translate(172.86px,109.11px) scale(0.7428);opacity:0.7622}15.2778%{transform:translate(188.19px,123.66px) scale(0.7458);opacity:0.7646}16.6667%{transform:translate(202.65px,138.48px) scale(0.7500);opacity:0.7680}18.0556%{transform:translate(216.14px,153.43px) scale(0.7552);opacity:0.7721}19.4444%{transform:translate(228.56px,168.42px) scale(0.7614);opacity:0.7771}20.8333%{transform:translate(239.82px,183.32px) scale(0.7686);opacity:0.7829}22.2222%{transform:translate(249.82px,198.02px) scale(0.7768);opacity:0.7894}23.6111%{transform:translate(258.49px,212.42px) scale(0.7858);opacity:0.7966}25%{transform:translate(265.76px,226.39px) scale(0.7956);opacity:0.8045}26.3889%{transform:translate(271.58px,239.84px) scale(0.8061);opacity:0.8129}27.7778%{transform:translate(275.91px,252.66px) scale(0.8173);opacity:0.8218}29.1667%{transform:translate(278.71px,264.76px) scale(0.8290);opacity:0.8312}30.5556%{transform:translate(279.96px,276.04px) scale(0.8412);opacity:0.8409}31.9444%{transform:translate(279.66px,286.41px) scale(0.8537);opacity:0.8510}33.3333%{transform:translate(277.79px,295.80px) scale(0.8665);opacity:0.8612}34.7222%{transform:translate(274.39px,304.14px) scale(0.8795);opacity:0.8716}36.1111%{transform:translate(269.46px,311.36px) scale(0.8926);opacity:0.8821}37.5%{transform:translate(263.06px,317.41px) scale(0.9057);opacity:0.8925}38.8889%{transform:translate(255.23px,322.24px) scale(0.9186);opacity:0.9029}40.2778%{transform:translate(246.03px,325.82px) scale(0.9313);opacity:0.9131}41.6667%{transform:translate(235.52px,328.11px) scale(0.9438);opacity:0.9230}43.0556%{transform:translate(223.80px,329.10px) scale(0.9558);opacity:0.9326}44.4444%{transform:translate(210.94px,328.79px) scale(0.9673);opacity:0.9418}45.8333%{transform:translate(197.06px,327.17px) scale(0.9782);opacity:0.9505}47.2222%{transform:translate(182.24px,324.26px) scale(0.9884);opacity:0.9587}48.6111%{transform:translate(166.61px,320.08px) scale(0.9979);opacity:0.9663}50%{transform:translate(150.28px,314.65px) scale(1.0066);opacity:0.9733}51.3889%{transform:translate(133.38px,308.04px) scale(1.0144);opacity:0.9795}52.7778%{transform:translate(116.04px,300.27px) scale(1.0212);opacity:0.9850}54.1667%{transform:translate(98.38px,291.42px) scale(1.0270);opacity:0.9896}55.5556%{transform:translate(80.55px,281.54px) scale(1.0318);opacity:0.9935}56.9444%{transform:translate(62.68px,270.73px) scale(1.0355);opacity:0.9964}58.3333%{transform:translate(44.90px,259.04px) scale(1.0382);opacity:0.9985}59.7222%{transform:translate(27.36px,246.59px) scale(1.0396);opacity:0.9997}61.1111%{transform:translate(10.17px,233.45px) scale(1.0400);opacity:1.0000}62.5%{transform:translate(-6.52px,219.74px) scale(1.0392);opacity:0.9993}63.8889%{transform:translate(-22.58px,205.55px) scale(1.0372);opacity:0.9978}65.2778%{transform:translate(-37.91px,190.99px) scale(1.0342);opacity:0.9954}66.6667%{transform:translate(-52.37px,176.18px) scale(1.0300);opacity:0.9920}68.0556%{transform:translate(-65.86px,161.22px) scale(1.0248);opacity:0.9879}69.4444%{transform:translate(-78.28px,146.23px) scale(1.0186);opacity:0.9829}70.8333%{transform:translate(-89.54px,131.33px) scale(1.0114);opacity:0.9771}72.2222%{transform:translate(-99.54px,116.63px) scale(1.0032);opacity:0.9706}73.6111%{transform:translate(-108.21px,102.24px) scale(0.9942);opacity:0.9634}75%{transform:translate(-115.48px,88.26px) scale(0.9844);opacity:0.9555}76.3889%{transform:translate(-121.30px,74.81px) scale(0.9739);opacity:0.9471}77.7778%{transform:translate(-125.63px,61.99px) scale(0.9627);opacity:0.9382}79.1667%{transform:translate(-128.43px,49.89px) scale(0.9510);opacity:0.9288}80.5556%{transform:translate(-129.68px,38.62px) scale(0.9388);opacity:0.9191}81.9444%{transform:translate(-129.38px,28.24px) scale(0.9263);opacity:0.9090}83.3333%{transform:translate(-127.51px,18.85px) scale(0.9135);opacity:0.8988}84.7222%{transform:translate(-124.11px,10.51px) scale(0.9005);opacity:0.8884}86.1111%{transform:translate(-119.18px,3.29px) scale(0.8874);opacity:0.8779}87.5%{transform:translate(-112.78px,-2.76px) scale(0.8743);opacity:0.8675}88.8889%{transform:translate(-104.95px,-7.59px) scale(0.8614);opacity:0.8571}90.2778%{transform:translate(-95.75px,-11.16px) scale(0.8487);opacity:0.8469}91.6667%{transform:translate(-85.24px,-13.46px) scale(0.8362);opacity:0.8370}93.0556%{transform:translate(-73.52px,-14.45px) scale(0.8242);opacity:0.8274}94.4444%{transform:translate(-60.66px,-14.13px) scale(0.8127);opacity:0.8182}95.8333%{transform:translate(-46.78px,-12.51px) scale(0.8018);opacity:0.8095}97.2222%{transform:translate(-31.96px,-9.60px) scale(0.7916);opacity:0.8013}98.6111%{transform:translate(-16.33px,-5.42px) scale(0.7821);opacity:0.7937}100%{transform:translate(0.00px,0.00px) scale(0.7734);opacity:0.7867}}@keyframes ecosystem-orbit-2{0%{transform:translate(0.00px,0.00px) scale(0.7601);opacity:0.7761}1.3889%{transform:translate(18.08px,-6.33px) scale(0.7671);opacity:0.7817}2.7778%{transform:translate(35.53px,-11.59px) scale(0.7751);opacity:0.7881}4.1667%{transform:translate(52.19px,-15.75px) scale(0.7839);opacity:0.7951}5.5556%{transform:translate(67.95px,-18.77px) scale(0.7936);opacity:0.8029}6.9444%{transform:translate(82.69px,-20.64px) scale(0.8040);opacity:0.8112}8.3333%{transform:translate(96.30px,-21.33px) scale(0.8150);opacity:0.8200}9.7222%{transform:translate(108.67px,-20.85px) scale(0.8266);opacity:0.8293}11.1111%{transform:translate(119.70px,-19.19px) scale(0.8387);opacity:0.8390}12.5%{transform:translate(129.32px,-16.37px) scale(0.8512);opacity:0.8489}13.8889%{transform:translate(137.45px,-12.41px) scale(0.8640);opacity:0.8592}15.2778%{transform:translate(144.03px,-7.34px) scale(0.8769);opacity:0.8695}16.6667%{transform:translate(149.01px,-1.20px) scale(0.8900);opacity:0.8800}18.0556%{transform:translate(152.34px,5.96px) scale(0.9031);opacity:0.8905}19.4444%{transform:translate(154.01px,14.10px) scale(0.9160);opacity:0.9008}20.8333%{transform:translate(154.01px,23.14px) scale(0.9288);opacity:0.9111}22.2222%{transform:translate(152.33px,33.02px) scale(0.9413);opacity:0.9210}23.6111%{transform:translate(148.98px,43.67px) scale(0.9534);opacity:0.9307}25%{transform:translate(143.99px,54.99px) scale(0.9650);opacity:0.9400}26.3889%{transform:translate(137.41px,66.92px) scale(0.9760);opacity:0.9488}27.7778%{transform:translate(129.27px,79.35px) scale(0.9864);opacity:0.9571}29.1667%{transform:translate(119.64px,92.19px) scale(0.9961);opacity:0.9649}30.5556%{transform:translate(108.59px,105.35px) scale(1.0049);opacity:0.9719}31.9444%{transform:translate(96.22px,118.72px) scale(1.0129);opacity:0.9783}33.3333%{transform:translate(82.61px,132.20px) scale(1.0199);opacity:0.9839}34.7222%{transform:translate(67.86px,145.69px) scale(1.0259);opacity:0.9888}36.1111%{transform:translate(52.09px,159.08px) scale(1.0310);opacity:0.9928}37.5%{transform:translate(35.42px,172.29px) scale(1.0349);opacity:0.9959}38.8889%{transform:translate(17.97px,185.19px) scale(1.0377);opacity:0.9982}40.2778%{transform:translate(-0.11px,197.70px) scale(1.0394);opacity:0.9995}41.6667%{transform:translate(-18.71px,209.72px) scale(1.0400);opacity:1.0000}43.0556%{transform:translate(-37.66px,221.16px) scale(1.0394);opacity:0.9995}44.4444%{transform:translate(-56.84px,231.94px) scale(1.0377);opacity:0.9982}45.8333%{transform:translate(-76.08px,241.96px) scale(1.0349);opacity:0.9959}47.2222%{transform:translate(-95.26px,251.16px) scale(1.0310);opacity:0.9928}48.6111%{transform:translate(-114.21px,259.46px) scale(1.0259);opacity:0.9888}50%{transform:translate(-132.80px,266.80px) scale(1.0199);opacity:0.9839}51.3889%{transform:translate(-150.88px,273.12px) scale(1.0129);opacity:0.9783}52.7778%{transform:translate(-168.32px,278.39px) scale(1.0049);opacity:0.9719}54.1667%{transform:translate(-184.99px,282.54px) scale(0.9961);opacity:0.9649}55.5556%{transform:translate(-200.75px,285.57px) scale(0.9864);opacity:0.9571}56.9444%{transform:translate(-215.49px,287.43px) scale(0.9760);opacity:0.9488}58.3333%{transform:translate(-229.10px,288.13px) scale(0.9650);opacity:0.9400}59.7222%{transform:translate(-241.47px,287.64px) scale(0.9534);opacity:0.9307}61.1111%{transform:translate(-252.50px,285.99px) scale(0.9413);opacity:0.9210}62.5%{transform:translate(-262.12px,283.17px) scale(0.9288);opacity:0.9111}63.8889%{transform:translate(-270.25px,279.21px) scale(0.9160);opacity:0.9008}65.2778%{transform:translate(-276.83px,274.14px) scale(0.9031);opacity:0.8905}66.6667%{transform:translate(-281.80px,268.00px) scale(0.8900);opacity:0.8800}68.0556%{transform:translate(-285.14px,260.83px) scale(0.8769);opacity:0.8695}69.4444%{transform:translate(-286.81px,252.70px) scale(0.8640);opacity:0.8592}70.8333%{transform:translate(-286.81px,243.66px) scale(0.8512);opacity:0.8489}72.2222%{transform:translate(-285.12px,233.78px) scale(0.8387);opacity:0.8390}73.6111%{transform:translate(-281.78px,223.13px) scale(0.8266);opacity:0.8293}75%{transform:translate(-276.79px,211.80px) scale(0.8150);opacity:0.8200}76.3889%{transform:translate(-270.20px,199.88px) scale(0.8040);opacity:0.8112}77.7778%{transform:translate(-262.06px,187.45px) scale(0.7936);opacity:0.8029}79.1667%{transform:translate(-252.44px,174.61px) scale(0.7839);opacity:0.7951}80.5556%{transform:translate(-241.39px,161.45px) scale(0.7751);opacity:0.7881}81.9444%{transform:translate(-229.02px,148.08px) scale(0.7671);opacity:0.7817}83.3333%{transform:translate(-215.40px,134.60px) scale(0.7601);opacity:0.7761}84.7222%{transform:translate(-200.66px,121.11px) scale(0.7541);opacity:0.7712}86.1111%{transform:translate(-184.89px,107.71px) scale(0.7490);opacity:0.7672}87.5%{transform:translate(-168.22px,94.51px) scale(0.7451);opacity:0.7641}88.8889%{transform:translate(-150.77px,81.61px) scale(0.7423);opacity:0.7618}90.2778%{transform:translate(-132.68px,69.10px) scale(0.7406);opacity:0.7605}91.6667%{transform:translate(-114.09px,57.07px) scale(0.7400);opacity:0.7600}93.0556%{transform:translate(-95.14px,45.63px) scale(0.7406);opacity:0.7605}94.4444%{transform:translate(-75.96px,34.86px) scale(0.7423);opacity:0.7618}95.8333%{transform:translate(-56.72px,24.84px) scale(0.7451);opacity:0.7641}97.2222%{transform:translate(-37.54px,15.64px) scale(0.7490);opacity:0.7672}98.6111%{transform:translate(-18.59px,7.34px) scale(0.7541);opacity:0.7712}100%{transform:translate(0.00px,0.00px) scale(0.7601);opacity:0.7761}}@keyframes ecosystem-orbit-3{0%{transform:translate(0.00px,0.00px) scale(1.0400);opacity:1.0000}1.3889%{transform:translate(0.59px,-20.66px) scale(1.0394);opacity:0.9995}2.7778%{transform:translate(2.34px,-41.15px) scale(1.0377);opacity:0.9982}4.1667%{transform:translate(5.25px,-61.34px) scale(1.0349);opacity:0.9959}5.5556%{transform:translate(9.29px,-81.06px) scale(1.0310);opacity:0.9928}6.9444%{transform:translate(14.43px,-100.16px) scale(1.0259);opacity:0.9888}8.3333%{transform:translate(20.63px,-118.50px) scale(1.0199);opacity:0.9839}9.7222%{transform:translate(27.85px,-135.94px) scale(1.0129);opacity:0.9783}11.1111%{transform:translate(36.03px,-152.34px) scale(1.0049);opacity:0.9719}12.5%{transform:translate(45.11px,-167.58px) scale(0.9961);opacity:0.9649}13.8889%{transform:translate(55.01px,-181.55px) scale(0.9864);opacity:0.9571}15.2778%{transform:translate(65.67px,-194.14px) scale(0.9760);opacity:0.9488}16.6667%{transform:translate(77.00px,-205.25px) scale(0.9650);opacity:0.9400}18.0556%{transform:translate(88.92px,-214.79px) scale(0.9534);opacity:0.9307}19.4444%{transform:translate(101.33px,-222.71px) scale(0.9413);opacity:0.9210}20.8333%{transform:translate(114.14px,-228.92px) scale(0.9288);opacity:0.9111}22.2222%{transform:translate(127.26px,-233.40px) scale(0.9160);opacity:0.9008}23.6111%{transform:translate(140.58px,-236.10px) scale(0.9031);opacity:0.8905}25%{transform:translate(154.00px,-237.00px) scale(0.8900);opacity:0.8800}26.3889%{transform:translate(167.42px,-236.10px) scale(0.8769);opacity:0.8695}27.7778%{transform:translate(180.74px,-233.40px) scale(0.8640);opacity:0.8592}29.1667%{transform:translate(193.86px,-228.92px) scale(0.8512);opacity:0.8489}30.5556%{transform:translate(206.67px,-222.71px) scale(0.8387);opacity:0.8390}31.9444%{transform:translate(219.08px,-214.79px) scale(0.8266);opacity:0.8293}33.3333%{transform:translate(231.00px,-205.25px) scale(0.8150);opacity:0.8200}34.7222%{transform:translate(242.33px,-194.14px) scale(0.8040);opacity:0.8112}36.1111%{transform:translate(252.99px,-181.55px) scale(0.7936);opacity:0.8029}37.5%{transform:translate(262.89px,-167.58px) scale(0.7839);opacity:0.7951}38.8889%{transform:translate(271.97px,-152.34px) scale(0.7751);opacity:0.7881}40.2778%{transform:translate(280.15px,-135.94px) scale(0.7671);opacity:0.7817}41.6667%{transform:translate(287.37px,-118.50px) scale(0.7601);opacity:0.7761}43.0556%{transform:translate(293.57px,-100.16px) scale(0.7541);opacity:0.7712}44.4444%{transform:translate(298.71px,-81.06px) scale(0.7490);opacity:0.7672}45.8333%{transform:translate(302.75px,-61.34px) scale(0.7451);opacity:0.7641}47.2222%{transform:translate(305.66px,-41.15px) scale(0.7423);opacity:0.7618}48.6111%{transform:translate(307.41px,-20.66px) scale(0.7406);opacity:0.7605}50%{transform:translate(308.00px,0.00px) scale(0.7400);opacity:0.7600}51.3889%{transform:translate(307.41px,20.66px) scale(0.7406);opacity:0.7605}52.7778%{transform:translate(305.66px,41.15px) scale(0.7423);opacity:0.7618}54.1667%{transform:translate(302.75px,61.34px) scale(0.7451);opacity:0.7641}55.5556%{transform:translate(298.71px,81.06px) scale(0.7490);opacity:0.7672}56.9444%{transform:translate(293.57px,100.16px) scale(0.7541);opacity:0.7712}58.3333%{transform:translate(287.37px,118.50px) scale(0.7601);opacity:0.7761}59.7222%{transform:translate(280.15px,135.94px) scale(0.7671);opacity:0.7817}61.1111%{transform:translate(271.97px,152.34px) scale(0.7751);opacity:0.7881}62.5%{transform:translate(262.89px,167.58px) scale(0.7839);opacity:0.7951}63.8889%{transform:translate(252.99px,181.55px) scale(0.7936);opacity:0.8029}65.2778%{transform:translate(242.33px,194.14px) scale(0.8040);opacity:0.8112}66.6667%{transform:translate(231.00px,205.25px) scale(0.8150);opacity:0.8200}68.0556%{transform:translate(219.08px,214.79px) scale(0.8266);opacity:0.8293}69.4444%{transform:translate(206.67px,222.71px) scale(0.8387);opacity:0.8390}70.8333%{transform:translate(193.86px,228.92px) scale(0.8512);opacity:0.8489}72.2222%{transform:translate(180.74px,233.40px) scale(0.8640);opacity:0.8592}73.6111%{transform:translate(167.42px,236.10px) scale(0.8769);opacity:0.8695}75%{transform:translate(154.00px,237.00px) scale(0.8900);opacity:0.8800}76.3889%{transform:translate(140.58px,236.10px) scale(0.9031);opacity:0.8905}77.7778%{transform:translate(127.26px,233.40px) scale(0.9160);opacity:0.9008}79.1667%{transform:translate(114.14px,228.92px) scale(0.9288);opacity:0.9111}80.5556%{transform:translate(101.33px,222.71px) scale(0.9413);opacity:0.9210}81.9444%{transform:translate(88.92px,214.79px) scale(0.9534);opacity:0.9307}83.3333%{transform:translate(77.00px,205.25px) scale(0.9650);opacity:0.9400}84.7222%{transform:translate(65.67px,194.14px) scale(0.9760);opacity:0.9488}86.1111%{transform:translate(55.01px,181.55px) scale(0.9864);opacity:0.9571}87.5%{transform:translate(45.11px,167.58px) scale(0.9961);opacity:0.9649}88.8889%{transform:translate(36.03px,152.34px) scale(1.0049);opacity:0.9719}90.2778%{transform:translate(27.85px,135.94px) scale(1.0129);opacity:0.9783}91.6667%{transform:translate(20.63px,118.50px) scale(1.0199);opacity:0.9839}93.0556%{transform:translate(14.43px,100.16px) scale(1.0259);opacity:0.9888}94.4444%{transform:translate(9.29px,81.06px) scale(1.0310);opacity:0.9928}95.8333%{transform:translate(5.25px,61.34px) scale(1.0349);opacity:0.9959}97.2222%{transform:translate(2.34px,41.15px) scale(1.0377);opacity:0.9982}98.6111%{transform:translate(0.59px,20.66px) scale(1.0394);opacity:0.9995}100%{transform:translate(0.00px,0.00px) scale(1.0400);opacity:1.0000}}@keyframes ecosystem-orbit-4{0%{transform:translate(0.00px,0.00px) scale(0.7400);opacity:0.7600}1.3889%{transform:translate(-0.59px,20.66px) scale(0.7406);opacity:0.7605}2.7778%{transform:translate(-2.34px,41.15px) scale(0.7423);opacity:0.7618}4.1667%{transform:translate(-5.25px,61.34px) scale(0.7451);opacity:0.7641}5.5556%{transform:translate(-9.29px,81.06px) scale(0.7490);opacity:0.7672}6.9444%{transform:translate(-14.43px,100.16px) scale(0.7541);opacity:0.7712}8.3333%{transform:translate(-20.63px,118.50px) scale(0.7601);opacity:0.7761}9.7222%{transform:translate(-27.85px,135.94px) scale(0.7671);opacity:0.7817}11.1111%{transform:translate(-36.03px,152.34px) scale(0.7751);opacity:0.7881}12.5%{transform:translate(-45.11px,167.58px) scale(0.7839);opacity:0.7951}13.8889%{transform:translate(-55.01px,181.55px) scale(0.7936);opacity:0.8029}15.2778%{transform:translate(-65.67px,194.14px) scale(0.8040);opacity:0.8112}16.6667%{transform:translate(-77.00px,205.25px) scale(0.8150);opacity:0.8200}18.0556%{transform:translate(-88.92px,214.79px) scale(0.8266);opacity:0.8293}19.4444%{transform:translate(-101.33px,222.71px) scale(0.8387);opacity:0.8390}20.8333%{transform:translate(-114.14px,228.92px) scale(0.8512);opacity:0.8489}22.2222%{transform:translate(-127.26px,233.40px) scale(0.8640);opacity:0.8592}23.6111%{transform:translate(-140.58px,236.10px) scale(0.8769);opacity:0.8695}25%{transform:translate(-154.00px,237.00px) scale(0.8900);opacity:0.8800}26.3889%{transform:translate(-167.42px,236.10px) scale(0.9031);opacity:0.8905}27.7778%{transform:translate(-180.74px,233.40px) scale(0.9160);opacity:0.9008}29.1667%{transform:translate(-193.86px,228.92px) scale(0.9288);opacity:0.9111}30.5556%{transform:translate(-206.67px,222.71px) scale(0.9413);opacity:0.9210}31.9444%{transform:translate(-219.08px,214.79px) scale(0.9534);opacity:0.9307}33.3333%{transform:translate(-231.00px,205.25px) scale(0.9650);opacity:0.9400}34.7222%{transform:translate(-242.33px,194.14px) scale(0.9760);opacity:0.9488}36.1111%{transform:translate(-252.99px,181.55px) scale(0.9864);opacity:0.9571}37.5%{transform:translate(-262.89px,167.58px) scale(0.9961);opacity:0.9649}38.8889%{transform:translate(-271.97px,152.34px) scale(1.0049);opacity:0.9719}40.2778%{transform:translate(-280.15px,135.94px) scale(1.0129);opacity:0.9783}41.6667%{transform:translate(-287.37px,118.50px) scale(1.0199);opacity:0.9839}43.0556%{transform:translate(-293.57px,100.16px) scale(1.0259);opacity:0.9888}44.4444%{transform:translate(-298.71px,81.06px) scale(1.0310);opacity:0.9928}45.8333%{transform:translate(-302.75px,61.34px) scale(1.0349);opacity:0.9959}47.2222%{transform:translate(-305.66px,41.15px) scale(1.0377);opacity:0.9982}48.6111%{transform:translate(-307.41px,20.66px) scale(1.0394);opacity:0.9995}50%{transform:translate(-308.00px,0.00px) scale(1.0400);opacity:1.0000}51.3889%{transform:translate(-307.41px,-20.66px) scale(1.0394);opacity:0.9995}52.7778%{transform:translate(-305.66px,-41.15px) scale(1.0377);opacity:0.9982}54.1667%{transform:translate(-302.75px,-61.34px) scale(1.0349);opacity:0.9959}55.5556%{transform:translate(-298.71px,-81.06px) scale(1.0310);opacity:0.9928}56.9444%{transform:translate(-293.57px,-100.16px) scale(1.0259);opacity:0.9888}58.3333%{transform:translate(-287.37px,-118.50px) scale(1.0199);opacity:0.9839}59.7222%{transform:translate(-280.15px,-135.94px) scale(1.0129);opacity:0.9783}61.1111%{transform:translate(-271.97px,-152.34px) scale(1.0049);opacity:0.9719}62.5%{transform:translate(-262.89px,-167.58px) scale(0.9961);opacity:0.9649}63.8889%{transform:translate(-252.99px,-181.55px) scale(0.9864);opacity:0.9571}65.2778%{transform:translate(-242.33px,-194.14px) scale(0.9760);opacity:0.9488}66.6667%{transform:translate(-231.00px,-205.25px) scale(0.9650);opacity:0.9400}68.0556%{transform:translate(-219.08px,-214.79px) scale(0.9534);opacity:0.9307}69.4444%{transform:translate(-206.67px,-222.71px) scale(0.9413);opacity:0.9210}70.8333%{transform:translate(-193.86px,-228.92px) scale(0.9288);opacity:0.9111}72.2222%{transform:translate(-180.74px,-233.40px) scale(0.9160);opacity:0.9008}73.6111%{transform:translate(-167.42px,-236.10px) scale(0.9031);opacity:0.8905}75%{transform:translate(-154.00px,-237.00px) scale(0.8900);opacity:0.8800}76.3889%{transform:translate(-140.58px,-236.10px) scale(0.8769);opacity:0.8695}77.7778%{transform:translate(-127.26px,-233.40px) scale(0.8640);opacity:0.8592}79.1667%{transform:translate(-114.14px,-228.92px) scale(0.8512);opacity:0.8489}80.5556%{transform:translate(-101.33px,-222.71px) scale(0.8387);opacity:0.8390}81.9444%{transform:translate(-88.92px,-214.79px) scale(0.8266);opacity:0.8293}83.3333%{transform:translate(-77.00px,-205.25px) scale(0.8150);opacity:0.8200}84.7222%{transform:translate(-65.67px,-194.14px) scale(0.8040);opacity:0.8112}86.1111%{transform:translate(-55.01px,-181.55px) scale(0.7936);opacity:0.8029}87.5%{transform:translate(-45.11px,-167.58px) scale(0.7839);opacity:0.7951}88.8889%{transform:translate(-36.03px,-152.34px) scale(0.7751);opacity:0.7881}90.2778%{transform:translate(-27.85px,-135.94px) scale(0.7671);opacity:0.7817}91.6667%{transform:translate(-20.63px,-118.50px) scale(0.7601);opacity:0.7761}93.0556%{transform:translate(-14.43px,-100.16px) scale(0.7541);opacity:0.7712}94.4444%{transform:translate(-9.29px,-81.06px) scale(0.7490);opacity:0.7672}95.8333%{transform:translate(-5.25px,-61.34px) scale(0.7451);opacity:0.7641}97.2222%{transform:translate(-2.34px,-41.15px) scale(0.7423);opacity:0.7618}98.6111%{transform:translate(-0.59px,-20.66px) scale(0.7406);opacity:0.7605}100%{transform:translate(0.00px,0.00px) scale(0.7400);opacity:0.7600}}@keyframes ecosystem-orbit-5{0%{transform:translate(0.00px,0.00px) scale(1.0199);opacity:0.9839}1.3889%{transform:translate(-18.08px,6.33px) scale(1.0129);opacity:0.9783}2.7778%{transform:translate(-35.53px,11.59px) scale(1.0049);opacity:0.9719}4.1667%{transform:translate(-52.19px,15.75px) scale(0.9961);opacity:0.9649}5.5556%{transform:translate(-67.95px,18.77px) scale(0.9864);opacity:0.9571}6.9444%{transform:translate(-82.69px,20.64px) scale(0.9760);opacity:0.9488}8.3333%{transform:translate(-96.30px,21.33px) scale(0.9650);opacity:0.9400}9.7222%{transform:translate(-108.67px,20.85px) scale(0.9534);opacity:0.9307}11.1111%{transform:translate(-119.70px,19.19px) scale(0.9413);opacity:0.9210}12.5%{transform:translate(-129.32px,16.37px) scale(0.9288);opacity:0.9111}13.8889%{transform:translate(-137.45px,12.41px) scale(0.9160);opacity:0.9008}15.2778%{transform:translate(-144.03px,7.34px) scale(0.9031);opacity:0.8905}16.6667%{transform:translate(-149.01px,1.20px) scale(0.8900);opacity:0.8800}18.0556%{transform:translate(-152.34px,-5.96px) scale(0.8769);opacity:0.8695}19.4444%{transform:translate(-154.01px,-14.10px) scale(0.8640);opacity:0.8592}20.8333%{transform:translate(-154.01px,-23.14px) scale(0.8512);opacity:0.8489}22.2222%{transform:translate(-152.33px,-33.02px) scale(0.8387);opacity:0.8390}23.6111%{transform:translate(-148.98px,-43.67px) scale(0.8266);opacity:0.8293}25%{transform:translate(-143.99px,-54.99px) scale(0.8150);opacity:0.8200}26.3889%{transform:translate(-137.41px,-66.92px) scale(0.8040);opacity:0.8112}27.7778%{transform:translate(-129.27px,-79.35px) scale(0.7936);opacity:0.8029}29.1667%{transform:translate(-119.64px,-92.19px) scale(0.7839);opacity:0.7951}30.5556%{transform:translate(-108.59px,-105.35px) scale(0.7751);opacity:0.7881}31.9444%{transform:translate(-96.22px,-118.72px) scale(0.7671);opacity:0.7817}33.3333%{transform:translate(-82.61px,-132.20px) scale(0.7601);opacity:0.7761}34.7222%{transform:translate(-67.86px,-145.69px) scale(0.7541);opacity:0.7712}36.1111%{transform:translate(-52.09px,-159.08px) scale(0.7490);opacity:0.7672}37.5%{transform:translate(-35.42px,-172.29px) scale(0.7451);opacity:0.7641}38.8889%{transform:translate(-17.97px,-185.19px) scale(0.7423);opacity:0.7618}40.2778%{transform:translate(0.11px,-197.70px) scale(0.7406);opacity:0.7605}41.6667%{transform:translate(18.71px,-209.72px) scale(0.7400);opacity:0.7600}43.0556%{transform:translate(37.66px,-221.16px) scale(0.7406);opacity:0.7605}44.4444%{transform:translate(56.84px,-231.94px) scale(0.7423);opacity:0.7618}45.8333%{transform:translate(76.08px,-241.96px) scale(0.7451);opacity:0.7641}47.2222%{transform:translate(95.26px,-251.16px) scale(0.7490);opacity:0.7672}48.6111%{transform:translate(114.21px,-259.46px) scale(0.7541);opacity:0.7712}50%{transform:translate(132.80px,-266.80px) scale(0.7601);opacity:0.7761}51.3889%{transform:translate(150.88px,-273.12px) scale(0.7671);opacity:0.7817}52.7778%{transform:translate(168.32px,-278.39px) scale(0.7751);opacity:0.7881}54.1667%{transform:translate(184.99px,-282.54px) scale(0.7839);opacity:0.7951}55.5556%{transform:translate(200.75px,-285.57px) scale(0.7936);opacity:0.8029}56.9444%{transform:translate(215.49px,-287.43px) scale(0.8040);opacity:0.8112}58.3333%{transform:translate(229.10px,-288.13px) scale(0.8150);opacity:0.8200}59.7222%{transform:translate(241.47px,-287.64px) scale(0.8266);opacity:0.8293}61.1111%{transform:translate(252.50px,-285.99px) scale(0.8387);opacity:0.8390}62.5%{transform:translate(262.12px,-283.17px) scale(0.8512);opacity:0.8489}63.8889%{transform:translate(270.25px,-279.21px) scale(0.8640);opacity:0.8592}65.2778%{transform:translate(276.83px,-274.14px) scale(0.8769);opacity:0.8695}66.6667%{transform:translate(281.80px,-268.00px) scale(0.8900);opacity:0.8800}68.0556%{transform:translate(285.14px,-260.83px) scale(0.9031);opacity:0.8905}69.4444%{transform:translate(286.81px,-252.70px) scale(0.9160);opacity:0.9008}70.8333%{transform:translate(286.81px,-243.66px) scale(0.9288);opacity:0.9111}72.2222%{transform:translate(285.12px,-233.78px) scale(0.9413);opacity:0.9210}73.6111%{transform:translate(281.78px,-223.13px) scale(0.9534);opacity:0.9307}75%{transform:translate(276.79px,-211.80px) scale(0.9650);opacity:0.9400}76.3889%{transform:translate(270.20px,-199.88px) scale(0.9760);opacity:0.9488}77.7778%{transform:translate(262.06px,-187.45px) scale(0.9864);opacity:0.9571}79.1667%{transform:translate(252.44px,-174.61px) scale(0.9961);opacity:0.9649}80.5556%{transform:translate(241.39px,-161.45px) scale(1.0049);opacity:0.9719}81.9444%{transform:translate(229.02px,-148.08px) scale(1.0129);opacity:0.9783}83.3333%{transform:translate(215.40px,-134.60px) scale(1.0199);opacity:0.9839}84.7222%{transform:translate(200.66px,-121.11px) scale(1.0259);opacity:0.9888}86.1111%{transform:translate(184.89px,-107.71px) scale(1.0310);opacity:0.9928}87.5%{transform:translate(168.22px,-94.51px) scale(1.0349);opacity:0.9959}88.8889%{transform:translate(150.77px,-81.61px) scale(1.0377);opacity:0.9982}90.2778%{transform:translate(132.68px,-69.10px) scale(1.0394);opacity:0.9995}91.6667%{transform:translate(114.09px,-57.07px) scale(1.0400);opacity:1.0000}93.0556%{transform:translate(95.14px,-45.63px) scale(1.0394);opacity:0.9995}94.4444%{transform:translate(75.96px,-34.86px) scale(1.0377);opacity:0.9982}95.8333%{transform:translate(56.72px,-24.84px) scale(1.0349);opacity:0.9959}97.2222%{transform:translate(37.54px,-15.64px) scale(1.0310);opacity:0.9928}98.6111%{transform:translate(18.59px,-7.34px) scale(1.0259);opacity:0.9888}100%{transform:translate(0.00px,0.00px) scale(1.0199);opacity:0.9839}}@keyframes ecosystem-orbit-6{0%{transform:translate(0.00px,0.00px) scale(1.0066);opacity:0.9733}1.3889%{transform:translate(-16.90px,-6.62px) scale(1.0144);opacity:0.9795}2.7778%{transform:translate(-34.24px,-14.38px) scale(1.0212);opacity:0.9850}4.1667%{transform:translate(-51.90px,-23.24px) scale(1.0270);opacity:0.9896}5.5556%{transform:translate(-69.73px,-33.11px) scale(1.0318);opacity:0.9935}6.9444%{transform:translate(-87.60px,-43.93px) scale(1.0355);opacity:0.9964}8.3333%{transform:translate(-105.38px,-55.61px) scale(1.0382);opacity:0.9985}9.7222%{transform:translate(-122.92px,-68.07px) scale(1.0396);opacity:0.9997}11.1111%{transform:translate(-140.11px,-81.20px) scale(1.0400);opacity:1.0000}12.5%{transform:translate(-156.80px,-94.92px) scale(1.0392);opacity:0.9993}13.8889%{transform:translate(-172.86px,-109.11px) scale(1.0372);opacity:0.9978}15.2778%{transform:translate(-188.19px,-123.66px) scale(1.0342);opacity:0.9954}16.6667%{transform:translate(-202.65px,-138.48px) scale(1.0300);opacity:0.9920}18.0556%{transform:translate(-216.14px,-153.43px) scale(1.0248);opacity:0.9879}19.4444%{transform:translate(-228.56px,-168.42px) scale(1.0186);opacity:0.9829}20.8333%{transform:translate(-239.82px,-183.32px) scale(1.0114);opacity:0.9771}22.2222%{transform:translate(-249.82px,-198.02px) scale(1.0032);opacity:0.9706}23.6111%{transform:translate(-258.49px,-212.42px) scale(0.9942);opacity:0.9634}25%{transform:translate(-265.76px,-226.39px) scale(0.9844);opacity:0.9555}26.3889%{transform:translate(-271.58px,-239.84px) scale(0.9739);opacity:0.9471}27.7778%{transform:translate(-275.91px,-252.66px) scale(0.9627);opacity:0.9382}29.1667%{transform:translate(-278.71px,-264.76px) scale(0.9510);opacity:0.9288}30.5556%{transform:translate(-279.96px,-276.04px) scale(0.9388);opacity:0.9191}31.9444%{transform:translate(-279.66px,-286.41px) scale(0.9263);opacity:0.9090}33.3333%{transform:translate(-277.79px,-295.80px) scale(0.9135);opacity:0.8988}34.7222%{transform:translate(-274.39px,-304.14px) scale(0.9005);opacity:0.8884}36.1111%{transform:translate(-269.46px,-311.36px) scale(0.8874);opacity:0.8779}37.5%{transform:translate(-263.06px,-317.41px) scale(0.8743);opacity:0.8675}38.8889%{transform:translate(-255.23px,-322.24px) scale(0.8614);opacity:0.8571}40.2778%{transform:translate(-246.03px,-325.82px) scale(0.8487);opacity:0.8469}41.6667%{transform:translate(-235.52px,-328.11px) scale(0.8362);opacity:0.8370}43.0556%{transform:translate(-223.80px,-329.10px) scale(0.8242);opacity:0.8274}44.4444%{transform:translate(-210.94px,-328.79px) scale(0.8127);opacity:0.8182}45.8333%{transform:translate(-197.06px,-327.17px) scale(0.8018);opacity:0.8095}47.2222%{transform:translate(-182.24px,-324.26px) scale(0.7916);opacity:0.8013}48.6111%{transform:translate(-166.61px,-320.08px) scale(0.7821);opacity:0.7937}50%{transform:translate(-150.28px,-314.65px) scale(0.7734);opacity:0.7867}51.3889%{transform:translate(-133.38px,-308.04px) scale(0.7656);opacity:0.7805}52.7778%{transform:translate(-116.04px,-300.27px) scale(0.7588);opacity:0.7750}54.1667%{transform:translate(-98.38px,-291.42px) scale(0.7530);opacity:0.7704}55.5556%{transform:translate(-80.55px,-281.54px) scale(0.7482);opacity:0.7665}56.9444%{transform:translate(-62.68px,-270.73px) scale(0.7445);opacity:0.7636}58.3333%{transform:translate(-44.90px,-259.04px) scale(0.7418);opacity:0.7615}59.7222%{transform:translate(-27.36px,-246.59px) scale(0.7404);opacity:0.7603}61.1111%{transform:translate(-10.17px,-233.45px) scale(0.7400);opacity:0.7600}62.5%{transform:translate(6.52px,-219.74px) scale(0.7408);opacity:0.7607}63.8889%{transform:translate(22.58px,-205.55px) scale(0.7428);opacity:0.7622}65.2778%{transform:translate(37.91px,-190.99px) scale(0.7458);opacity:0.7646}66.6667%{transform:translate(52.37px,-176.18px) scale(0.7500);opacity:0.7680}68.0556%{transform:translate(65.86px,-161.22px) scale(0.7552);opacity:0.7721}69.4444%{transform:translate(78.28px,-146.23px) scale(0.7614);opacity:0.7771}70.8333%{transform:translate(89.54px,-131.33px) scale(0.7686);opacity:0.7829}72.2222%{transform:translate(99.54px,-116.63px) scale(0.7768);opacity:0.7894}73.6111%{transform:translate(108.21px,-102.24px) scale(0.7858);opacity:0.7966}75%{transform:translate(115.48px,-88.26px) scale(0.7956);opacity:0.8045}76.3889%{transform:translate(121.30px,-74.81px) scale(0.8061);opacity:0.8129}77.7778%{transform:translate(125.63px,-61.99px) scale(0.8173);opacity:0.8218}79.1667%{transform:translate(128.43px,-49.89px) scale(0.8290);opacity:0.8312}80.5556%{transform:translate(129.68px,-38.62px) scale(0.8412);opacity:0.8409}81.9444%{transform:translate(129.38px,-28.24px) scale(0.8537);opacity:0.8510}83.3333%{transform:translate(127.51px,-18.85px) scale(0.8665);opacity:0.8612}84.7222%{transform:translate(124.11px,-10.51px) scale(0.8795);opacity:0.8716}86.1111%{transform:translate(119.18px,-3.29px) scale(0.8926);opacity:0.8821}87.5%{transform:translate(112.78px,2.76px) scale(0.9057);opacity:0.8925}88.8889%{transform:translate(104.95px,7.59px) scale(0.9186);opacity:0.9029}90.2778%{transform:translate(95.75px,11.16px) scale(0.9313);opacity:0.9131}91.6667%{transform:translate(85.24px,13.46px) scale(0.9438);opacity:0.9230}93.0556%{transform:translate(73.52px,14.45px) scale(0.9558);opacity:0.9326}94.4444%{transform:translate(60.66px,14.13px) scale(0.9673);opacity:0.9418}95.8333%{transform:translate(46.78px,12.51px) scale(0.9782);opacity:0.9505}97.2222%{transform:translate(31.96px,9.60px) scale(0.9884);opacity:0.9587}98.6111%{transform:translate(16.33px,5.42px) scale(0.9979);opacity:0.9663}100%{transform:translate(0.00px,0.00px) scale(1.0066);opacity:0.9733}}@media(prefers-reduced-motion:reduce){#public-node-1,#public-node-2,#public-node-3,#public-node-4,#public-node-5,#public-node-6{animation:none!important}}"


def animated_hero(data):
    return hero(data).replace('</svg>', '<style>' + HERO_ORBIT_CSS + '</style></svg>')
