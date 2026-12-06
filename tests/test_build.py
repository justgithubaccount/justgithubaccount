"""Behavioral contracts for the public projection; run with stdlib unittest."""
import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


class BootstrapTest(unittest.TestCase):
    def test_builder_exists(self):
        self.assertTrue((ROOT / 'scripts/build.py').is_file(), 'deterministic builder is missing')


class BuildTests(unittest.TestCase):
    def setUp(self):
        if not (ROOT / 'scripts/build.py').exists():
            self.skipTest('builder not implemented yet')
        spec = importlib.util.spec_from_file_location('build', ROOT / 'scripts/build.py')
        self.b = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.b)
        self.data = json.loads((ROOT / 'data/public-portfolio.json').read_text())

    def test_repeatable_in_independent_directories(self):
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            self.b.build(self.data, Path(a))
            self.b.build(self.data, Path(b))
            files = lambda p: {str(f.relative_to(p)): f.read_bytes() for f in Path(p).rglob('*') if f.is_file()}
            self.assertEqual(files(a), files(b))
            self.assertIn('site/llms.txt', files(a))

    def test_invalid_manifests_fail_before_writes(self):
        mutations = [
            lambda d: d['projects'][0].update(repository='justgithubaccount/private-project'),
            lambda d: d['projects'][0].update(revision='main'),
            lambda d: d['projects'][0]['evidence'].append('../secret'),
            lambda d: d['projects'][0]['evidence'].append('https://evil.example/'),
            lambda d: d['projects'].append(copy.deepcopy(d['projects'][0])),
            lambda d: d.update(contact='mailto:invented@example.com'),
            lambda d: d['identity'].update(intro='<script>alert(1)</script>'),
            lambda d: d['identity'].update(intro='hidden\x00value'),
            lambda d: d['identity'].update(intro='[injected](https://evil.example)'),
            lambda d: d.update(publication_state='PUBLIC'),
            lambda d: d['upcoming'].update(status='PUBLIC'),
            lambda d: d['upcoming'].update(repository='justgithubaccount/unapproved'),
            lambda d: d['upcoming'].update(description='<script>'),
            lambda d: d['upcoming'].update(id='unreviewed'),
            lambda d: d['projects'][0].update(title='x' * 2000),
            lambda d: d['projects'][0].update(evidence=['README.md?redirect=evil']),
            lambda d: d['projects'][2]['evidence_explanations'].update({'README.md': '<script>'}),
            lambda d: d['projects'][2]['evidence_explanations'].pop('README.md'),
            lambda d: d['projects'][0]['evidence_explanations'].pop('README.md'),
            lambda d: d['projects'][1]['evidence_explanations'].update({'Taskfile.yaml': '<script>'}),
            lambda d: d['projects'][0]['evidence'].append('bad.md'),
        ]
        for mutate in mutations:
            with self.subTest(mutation=mutate), tempfile.TemporaryDirectory() as out:
                d = copy.deepcopy(self.data)
                mutate(d)
                with self.assertRaises(ValueError):
                    self.b.build(d, Path(out))
                self.assertEqual(list(Path(out).iterdir()), [])

    def test_fastapi_evidence_explains_exact_pinned_files(self):
        project = self.data['projects'][2]
        page = self.b.render(self.data)['site/index.html']
        self.assertIn(project['evidence_summary'], page)
        self.assertIn('How to verify: ' + project['verification_note'], page)
        self.assertEqual(set(project['evidence_explanations']), set(project['evidence']))
        for path, note in project['evidence_explanations'].items():
            self.assertIn(self.b.evidence_url(project, path), page)
            self.assertIn(note, page)

    def test_unlinked_context_layer_is_not_a_published_project(self):
        files = self.b.render(self.data)
        html = files['site/index.html']
        self.assertIn('id="context-layer"', html)
        self.assertIn('Coming soon', html)
        self.assertIn('Backstage', html)
        self.assertIn('ContextRoot', html)
        self.assertIn(self.data['upcoming']['boundary'], html)
        self.assertIn('Upcoming engineering question', files['README.md'])
        self.assertIn('Upcoming engineering question', files['site/llms.txt'])
        self.assertEqual(len(self.b.structured(self.data)['@graph'][1]['hasPart']), 3)

    def test_gitops_and_infra_evidence_at_pinned_revisions(self):
        page = self.b.render(self.data)['site/index.html']
        for project in self.data['projects'][:2]:
            self.assertEqual(set(project['evidence_explanations']), set(project['evidence']))
            self.assertIn(project['evidence_summary'], page)
            self.assertIn('How to verify: ' + project['verification_note'], page)
            for path, note in project['evidence_explanations'].items():
                self.assertIn(self.b.evidence_url(project, path), page)
                self.assertIn(note, page)
        self.assertEqual(page.count('Source evidence &amp; project scope'), 3)
        self.assertEqual(len(self.b.structured(self.data)['@graph'][1]['hasPart']), 3)

    def test_vector_assets_are_safe_and_described(self):
        files = self.b.render(self.data)
        svgs = [v for k, v in files.items() if k.endswith('.svg')]
        self.assertGreaterEqual(len(svgs), 5)
        for svg in svgs:
            root = ET.fromstring(svg)
            self.assertIn('viewBox', root.attrib)
            self.assertIsNotNone(root.find('{http://www.w3.org/2000/svg}title'))
            self.assertIsNotNone(root.find('{http://www.w3.org/2000/svg}desc'))
            self.assertFalse(any(x in svg for x in ('<image', 'foreignObject', '<script', 'base64', 'href=', '@font-face')))

    def test_animated_profile_hero_tracks_approved_projects(self):
        files = self.b.render(self.data)
        self.assertIn('src="assets/hero-animated.svg"', files['README.md'])
        self.assertIn('media="(prefers-reduced-motion: reduce)" srcset="assets/hero.svg"', files['README.md'])
        self.assertIn('media="(max-width: 600px)" srcset="assets/hero-compact.svg"', files['README.md'])
        animated = files['assets/hero-animated.svg']
        self.assertEqual(animated.count('<style>'), 1)
        self.assertEqual(sum(f'id="public-node-{i}"' in animated for i in range(1, 7)), 6)
        self.assertIn('prefers-reduced-motion:reduce', animated)
        for label in ('GitOps', 'Cloud', 'Apps', 'Context', 'Agents', 'Ask ChatGPT'):
            self.assertIn(label, animated)
        self.assertEqual(animated.count('>SOON</text>'), 2)
        self.assertNotIn('<a ', animated)
        self.assertEqual(files['assets/hero.svg'], self.b.art.hero(self.data))

    def test_draft_does_not_claim_a_live_website(self):
        d = copy.deepcopy(self.data)
        d['publication_state'] = 'DRAFT'
        files = self.b.render(d)
        self.assertIn('noindex, nofollow', files['site/index.html'])
        self.assertIn('Disallow: /', files['site/robots.txt'])
        self.assertNotIn('](https://justgithubaccount.github.io/)', files['README.md'])
        self.assertIn('publication pending', files['README.md'])

    def test_release_approval_switches_indexing_without_claiming_publication(self):
        d = copy.deepcopy(self.data)
        d['publication_state'] = 'RELEASE_APPROVED'
        files = self.b.render(d)
        self.assertIn('index, follow', files['site/index.html'])
        self.assertIn('Allow: /', files['site/robots.txt'])
        self.assertIn('](https://justgithubaccount.github.io/)', files['README.md'])

    def test_google_verification_only_in_release_homepage(self):
        tag = '<meta name="google-site-verification" content="HzjcRlZNEaPVVaooUK261Btn1C2I0skP08BJ1F79vYE"/>'
        for state in ('DRAFT', 'RELEASE_APPROVED'):
            with self.subTest(state=state):
                d = copy.deepcopy(self.data)
                d['publication_state'] = state
                files = self.b.render(d)
                home = files['site/index.html']
                head = home.split('</head>', 1)[0]
                expected = int(state == 'RELEASE_APPROVED')
                self.assertEqual(head.count(tag), expected)
                self.assertEqual(home.count('google-site-verification'), expected)
                self.assertNotIn('google-site-verification', files['site/orbital-study.html'])
                self.assertNotIn('google-site-verification', files['README.md'])

    def test_check_is_readonly_and_detects_missing_modified_and_stale_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            self.b.build(self.data, out)
            self.assertEqual(self.b.check(self.data, out), [])
            target = out / 'site/index.html'
            target.write_text('tampered')
            (out / 'assets/hero.svg').unlink()
            (out / 'site/stale.txt').write_text('obsolete')
            errors = self.b.check(self.data, out)
            self.assertIn('site/index.html', errors)
            self.assertIn('assets/hero.svg', errors)
            self.assertIn('site/stale.txt', errors)
            self.assertEqual(target.read_text(), 'tampered')

    def test_pages_export_matches_and_has_no_second_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.b.export_pages(self.data, Path(tmp))
            for name, body in self.b.render(self.data).items():
                if name.startswith('site/'):
                    self.assertEqual((Path(tmp) / name[5:]).read_text(), body)
            self.assertFalse((Path(tmp) / 'data/public-portfolio.json').exists())

    def test_site_has_inert_fallback_and_reviewed_local_enhancement(self):
        files = self.b.render(self.data)
        page = files['site/index.html']
        self.assertIn('id="orbital-static-helix"', page)
        self.assertIn('id="orbital-field"', page)
        self.assertIn('aria-labelledby="orbital-title orbital-desc"', page)
        self.assertIn('<script src="assets/orbital.js" defer></script>', page)
        self.assertIn('class="orbital-controls" hidden', page)
        self.assertIn('role="slider"', page)
        self.assertEqual(files['site/assets/orbital.js'], (ROOT / 'templates/orbital.js').read_text())
        info = json.loads(files['site/build-info.json'])
        self.assertIn('assets/orbital.js', info['files'])
        self.assertNotIn('<script', files['README.md'])
        self.assertNotIn('orbital-static-helix', files['assets/hero.svg'])

    def test_historical_orbital_study_preserves_sphere_and_links(self):
        files = self.b.render(self.data)
        study = files['site/orbital-study.html']
        css = files['site/orbital-study.css']
        home = files['site/index.html']
        self.assertIn('href="orbital-study.html"', home)
        self.assertIn('href="index.html"', study)
        self.assertIn('id="orbital-core"', study)
        self.assertIn('transform="translate(171 175) scale(.43)"', study)
        self.assertIn('animation:ecosystem-drift 14s ease-in-out infinite', css)
        self.assertNotIn('ecosystem-drift 14s', files['site/styles.css'])
        self.assertNotIn('id="orbital-core"', home)
        self.assertIn('noindex, nofollow', study)
        for target in ('k8s', 'infra', 'fastapi', 'context-layer', 'agents-preview'):
            self.assertEqual(study.count('href="index.html#' + target + '"'), 2)
        self.assertEqual(study.count('href="' + self.b.h(self.b.ask_ai_url()) + '"'), 2)
        self.assertIn('src="assets/orbital.js" defer', study)
        self.assertEqual(study.count('<script '), 1)
        self.assertNotIn('application/ld+json', study)
        self.assertIn('orbital-study.html', files['site/build-info.json'])
        self.assertIn('orbital-study.css', files['site/build-info.json'])

    def test_project_art_is_shared_and_namespaced(self):
        files = self.b.render(self.data)
        page = files['site/index.html']
        ns = '{http://www.w3.org/2000/svg}'
        for p in self.data['projects']:
            kind = p['id']
            static = self.b.art.artwork(kind, p['category'])
            inline = self.b.art.project_artwork(kind, p['category'])
            self.assertEqual(static, files[f'site/assets/art-{kind}.svg'])
            self.assertIn(inline, page)
            self.assertIn(self.b.art.project_core(kind), files[f'assets/project-{kind}.svg'])
            self.assertIn(self.b.art.project_core(kind), files[f'assets/project-{kind}-compact.svg'])
            root = ET.fromstring(inline)
            self.assertEqual(root.attrib['id'], f'project-{kind}-art')
            self.assertEqual(root.attrib['viewBox'], '0 45 600 540')
            self.assertTrue(all(n.attrib['id'].startswith(f'project-{kind}-')
                                for n in root.iter() if 'id' in n.attrib))
            self.assertEqual(len(root.findall('.//' + ns + 'a')), 0)
            self.assertIn(f'id="project-{kind}-signal-1"', inline)
            self.assertIn(f'id="project-{kind}-node-3-halo"', inline)
            # All three project nodes use the same spherical grammar. The
            # original geometry, links and project-specific icons remain.
            for j in range(1, 4):
                prefix = f'project-{kind}-node-{j}'
                core = root.find('.//' + ns + 'circle[@id="' + prefix + '-core"]')
                halo = root.find('.//' + ns + 'circle[@id="' + prefix + '-halo"]')
                surface = root.find('.//' + ns + 'radialGradient[@id="' + prefix + '-surface"]')
                icon = root.find('.//' + ns + 'path[@id="' + prefix + '-icon"]')
                label = root.find('.//' + ns + 'text[@id="' + prefix + '-label"]')
                self.assertIsNotNone(core)
                self.assertIsNotNone(halo)
                self.assertIsNotNone(surface)
                self.assertIsNotNone(icon)
                self.assertIsNotNone(label)
                self.assertEqual(core.attrib['fill'], 'url(#' + prefix + '-surface)')
                self.assertEqual(core.attrib['r'], '53')
                self.assertEqual(halo.attrib['r'], '61')
                self.assertEqual(label.attrib['y'], '76')
                self.assertIsNone(root.find('.//' + ns + 'rect[@id="' + prefix + '-halo"]'))
        self.assertEqual(len({self.b.art.project_core(p['id']) for p in self.data['projects']}), 3)

    def test_interactive_svg_chatgpt_handoff_is_public_only(self):
        from urllib.parse import parse_qs, urlsplit
        files = self.b.render(self.data)
        page = files['site/index.html']
        inline = ET.fromstring(page[page.index('<svg '):page.index('</svg>') + 6])
        link = inline.find('.//{http://www.w3.org/2000/svg}a[@id="orbital-ai-link"]')
        self.assertIsNotNone(link)
        self.assertEqual(inline.attrib['role'], 'group')
        self.assertEqual(link.attrib['href'], self.b.ask_ai_url())
        self.assertEqual(link.attrib['target'], '_blank')
        self.assertEqual(link.attrib['rel'], 'noopener noreferrer')
        self.assertEqual(link.attrib['tabindex'], '0')
        prompt = parse_qs(urlsplit(link.attrib['href']).query)['q'][0]
        self.assertIn('https://justgithubaccount.github.io/llms.txt', prompt)
        self.assertIn('https://github.com/justgithubaccount', prompt)
        self.assertIn('Не используй память', prompt)
        self.assertNotIn('orbital-ai-link', files['assets/hero.svg'])
        self.assertIn('svg a:hover', files['site/styles.css'])
        self.assertIn('svg a:focus-visible', files['site/styles.css'])
        self.assertIn('animation-play-state:paused', files['site/styles.css'])
        self.assertIn('prefers-reduced-motion:reduce', files['site/styles.css'])

    def test_ecosystem_navigation_and_future_directions(self):
        files = self.b.render(self.data)
        page = files['site/index.html']
        inline = ET.fromstring(page[page.index('<svg '):page.index('</svg>') + 6])
        ns = {'s': 'http://www.w3.org/2000/svg'}
        links = {a.attrib['id']: a.attrib for a in inline.findall('.//s:a', ns)}
        self.assertEqual(len(links), 6)
        for key, target in (('k8s', '#k8s'), ('infra', '#infra'), ('fastapi', '#fastapi'),
                            ('context', '#context-layer'), ('agents', '#agents-preview')):
            self.assertEqual(links[f'orbital-{key}-link']['href'], target)
            self.assertIn(f'id="{target[1:]}"', page)
            self.assertIn(f'href="{target}"', page)
        self.assertIn('coming soon', links['orbital-agents-link']['aria-label'])
        self.assertIn('coming soon', links['orbital-context-link']['aria-label'])
        self.assertIn('not a published implementation', page)
        self.assertIn('ecosystem-mobile-nav', page)
        self.assertIn('Ask ChatGPT about my work', files['README.md'])
        for name in ('assets/hero.svg', 'assets/hero-compact.svg', 'assets/hero-animated.svg'):
            self.assertNotIn('<a ', files[name])
        self.assertEqual(len(self.b.structured(self.data)['@graph'][1]['hasPart']), 3)

    def test_six_nodes_follow_closed_separated_ellipses(self):
        import math
        import re
        files = self.b.render(self.data)
        page = files['site/index.html']
        inline = ET.fromstring(page[page.index('<svg '):page.index('</svg>') + 6])
        ns = {'s': 'http://www.w3.org/2000/svg'}
        css = files['site/styles.css']
        trajectories = {}
        shapes = ((248, 100, 38), (254, 90, -32), (237, 154, 90),
                  (237, 154, 90), (254, 90, -32), (248, 100, 38))
        widths = (82, 76, 68, 88, 84, 124)
        bottoms = (53, 53, 53, 61, 61, 53)
        # The original full-height static braid, not the small sphere crop.
        braid = inline.find('s:g[@id="orbital-static-helix"]', ns)
        self.assertEqual(braid.attrib['transform'], 'translate(0 0)')
        self.assertNotIn('orbital-core-halo', page)
        for i, (rx, ry, tilt) in enumerate(shapes, 1):
            node_id = f'orbital-node-{i}'
            parent = next(g for g in inline.iter()
                          if g.find(f's:g[@id="{node_id}"]', ns) is not None)
            x, y = map(float, re.search(r'translate\(([^)]+)\)', parent.attrib['transform'])[1].split())
            self.assertEqual(parent.find(f's:g[@id="{node_id}"]/s:g', ns).attrib['transform'], 'scale(.86)')
            key = re.search(r'@keyframes ecosystem-orbit-' + str(i) + r'\{((?:[\d.]+%\{[^}]+\})+)\}', css)[1]
            self.assertIn(key, files['assets/hero-animated.svg'])
            samples = re.findall(r'([\d.]+)%\{transform:translate\((-?[\d.]+)px,(-?[\d.]+)px\) scale\(([\d.]+)\);opacity:([\d.]+)\}', key)
            self.assertEqual(len(samples), 73)
            self.assertEqual(samples[0][:3], ('0', '0.00', '0.00'))
            self.assertEqual(samples[-1][:3], ('100', '0.00', '0.00'))
            self.assertEqual(samples[0][3:], samples[-1][3:])
            a = math.radians(tilt)
            trajectory = []
            scales = []
            for _, dx, dy, depth, opacity in samples:
                px, py = x + float(dx), y + float(dy)
                u, v = px - 300, py - 310
                ex = u * math.cos(a) + v * math.sin(a)
                ey = -u * math.sin(a) + v * math.cos(a)
                self.assertAlmostEqual((ex / rx)**2 + (ey / ry)**2, 1, places=3)
                self.assertTrue(.74 <= float(depth) <= 1.04)
                self.assertTrue(.76 <= float(opacity) <= 1)
                scales.append(float(depth))
                s = .86 * float(depth)
                half_width = max(41, widths[i - 1] / 2) * s
                self.assertTrue(35 <= px - half_width and px + half_width <= 565)
                self.assertTrue(35 <= py - 41 * s and py + bottoms[i - 1] * s <= 605)
                radius = max(41, math.hypot(widths[i - 1] / 2, bottoms[i - 1])) * s + 2
                trajectory.append((px, py, radius))
            self.assertGreater(max(scales) - min(scales), .25)
            self.assertGreater(math.dist(trajectory[0][:2], trajectory[36][:2]), 175)
            trajectories[i] = trajectory
        for frame in range(73):
            for i in range(1, 7):
                for j in range(i + 1, 7):
                    a, b = trajectories[i][frame], trajectories[j][frame]
                    self.assertGreater(math.dist(a[:2], b[:2]) - a[2] - b[2], 2.5)
        self.assertIn('56s linear infinite', css)
        self.assertIn('Nodes orbit automatically', page)

    def test_only_inline_hero_has_transparent_background(self):
        files = self.b.render(self.data)
        page = files['site/index.html']
        inline = ET.fromstring(page[page.index('<svg '):page.index('</svg>') + 6])
        ns = {'s': 'http://www.w3.org/2000/svg'}
        backdrop = {'width': '600', 'height': '640', 'fill': '#080c1c'}
        self.assertFalse(any(all(node.get(k) == v for k, v in backdrop.items())
                             for node in inline.findall('.//s:rect', ns)))
        standalone = ET.fromstring(files['site/assets/orbital.svg'])
        self.assertEqual(standalone.find('s:rect', ns).attrib, backdrop)
        # The legacy standalone orbital asset retains its opaque canvas;
        # the new inline ecosystem uses a transparent field.
        self.assertEqual(
            self.b.art.field('hero'),
            '<rect width="600" height="640" fill="#080c1c"/>'
            + self.b.art.field('hero', background=False),
        )
        self.assertIsNotNone(inline.find('s:ellipse[@fill="url(#orbital-glow)"]', ns))
        glow = inline.find('.//s:radialGradient[@id="orbital-glow"]', ns)
        self.assertEqual(list(glow)[-1].attrib['stop-opacity'], '0')
        self.assertIsNotNone(inline.find('s:g[@id="orbital-static-helix"]', ns))

    def test_structured_data_has_only_evidenced_projects(self):
        files = self.b.render(self.data)
        data = json.loads(files['site/structured-data.json'])
        projects = data['@graph'][1]['hasPart']
        self.assertEqual(len(projects), 3)
        self.assertTrue(all(p['@type'] == 'SoftwareSourceCode' for p in projects))
        self.assertNotIn('Offer', json.dumps(data))
        self.assertNotIn('aggregateRating', json.dumps(data))


if __name__ == '__main__':
    unittest.main()
