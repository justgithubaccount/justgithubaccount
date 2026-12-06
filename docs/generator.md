# Maintaining the public portfolio

`data/public-portfolio.json` is the only editorial input. It is a curated public
projection of three approved code repositories and one unlinked upcoming Context Layer question, never their technical authority.
Templates and `scripts/art.py` define presentation, including the optional local
`templates/orbital.js` enhancement for the website hero. Generated files must not be
edited by hand. Python 3.10+ and its standard library are sufficient; CI uses 3.12.
There are no build-time network calls, package installs or credentials.

```sh
python3 scripts/build.py
python3 -m unittest discover -s tests -v
python3 scripts/build.py --check
python3 scripts/audit.py
python3 scripts/verify_sources.py
python3 -m http.server 8765 --bind 127.0.0.1 --directory site
```

The last verification command makes anonymous, read-only requests to public
GitHub metadata and exact revision URLs. It separates two questions:

- **Mandatory snapshot verification:** the manifest passes the repository/path
  allowlist, current repository identity/public visibility/MIT metadata match,
  the exact pinned commit resolves to that SHA, and every pinned evidence file
  is accessible and nonempty. Missing or changed metadata, a missing/mismatched
  commit, unavailable/empty evidence or an allowlist violation returns exit 1.
  Rate limiting or network failure during these checks also returns exit 1;
  unavailable evidence is not proof and cannot pass the gate.
- **Advisory upstream observation:** after verifying the snapshot, compare the
  default-branch head with the pin. Output `snapshot_status: VERIFIED` independently
  of `upstream_status`: `VERIFIED` means the head equals the pin; `DRIFT_FOUND`
  means it differs; `UNKNOWN` with `main_sha: null` means the branch observation
  was unavailable or malformed. Drift and unknown observations are reported in
  JSON and stderr but do not invalidate a verified snapshot or change the pin.

Exit 0 means every mandatory snapshot check passed, not that every upstream head
is unchanged. CI uses this same contract. An upstream warning calls for a focused
source/copy review; it does not automatically adopt new code or approve publication.
A human must verify that the copy matches the cited snapshot. Never use upstream
`DRIFT_FOUND` or `UNKNOWN` as a substitute for missing pinned evidence.

The builder creates `README.md`, `assets/*.svg` and the complete `site/` directory.
It uses no time, random seed, machine path or Git working-tree state in output.
`--check` is read only and detects missing, changed and stale generated files.
Generation overwrites only named outputs and never deletes files; remove stale
generated files deliberately after reviewing the failing check.

## Source-backed GitOps and infrastructure disclosures

The GitOps and cloud infrastructure evidence disclosures annotate each approved
path with an explanation tied to an exact source SHA. They describe reviewed code
and offline checks, not operational runtime, cluster existence, billable results
or live service availability. Changes to evidence require updating the exact
allowlists, tests and generated projection before separate publication review.

## Exporting to the website repository

After profile review, use an isolated checkout of the exact website repository:

```sh
python3 scripts/build.py --check
python3 scripts/build.py --pages-dir /path/to/justgithubaccount.github.io
python3 scripts/audit.py --site-only --root /path/to/justgithubaccount.github.io
```

This copies exactly the generated website bytes; it neither pushes nor deploys.
The website repository has no second manifest or content templates. Its validation
script is a byte-identical copy of `scripts/audit.py`; copy updates explicitly.
`build-info.json` records the canonical manifest digest, generator-input digest
and per-file hashes (including `assets/orbital.js`). The exact export inventory
is enforced by the audit script. Copy the reviewed `scripts/audit.py` to the
temporary Pages checkout before its standalone audit, and verify byte parity
with the reviewed Profile script; do not leave the previous static-only guard.
Compare the export to the reviewed profile commit before
opening its separate Draft PR. Those hashes detect byte drift; they are not
signatures or operator approval. Record the exact profile source commit in the
website PR description after that commit exists remotely.

## Google Search Console ownership verification

The operator supplied the public HTML verification proof for the URL-prefix
property `https://justgithubaccount.github.io/` on 6 December 2026.
The generator emits the exact `google-site-verification` meta tag in the
main page head for `RELEASE_APPROVED` only. It is intentionally absent from
the `DRAFT` output and the historical Orbital study. This public tag is
not an API key, analytics script, or Google account credential.

The standalone export audit independently pins its SHA-256, rejects missing,
duplicate, substituted, misplaced, and unexpected verification tags even if
the file inventory is rehashed, and preserves the existing publication gates.
Keep the tag across later exports; changes or removal require explicit
operator review. Never edit the generated Pages HTML independently.

After separately authorized source and Pages merges and deployment, check the
live home page for the exact tag. The operator must then click Verify in Search
Console, submit `sitemap.xml`, and use URL Inspection for the main page.
A successful CI, deployment or tag presence does not establish Google ownership
verification, crawl completion, search indexing or ranking.

## Upcoming directions

The manifest `upcoming` entry is a public-facing editorial placeholder, with a strict
`COMING_SOON` status and no repository, source SHA or runtime claim. It is rendered
on the profile README, website and text overview but remains outside the three
`SoftwareSourceCode` records and the pinned-source verifier. Additional directions
require a new review; this is not a fixed limit of four engineering topics.

## Publication gate

The checked-in manifest is `RELEASE_APPROVED` as an operator-authorized
**release-review candidate**, following acceptance of V1 content and design.
This switches the generated HTML to `index, follow`, `robots.txt` to `Allow: /`
and the Profile README link to the intended root Pages URL. It does **not**
create a deployment, prove the root URL is live or authorize a merge.

The generator's `DRAFT` mode remains supported and tested separately: it emits
`noindex, nofollow`, `Disallow: /` and a publication-pending README link.
Canonical/sitemap URLs in either mode identify the intended site, not its
runtime status. Continue using the local HTTP preview before publication.

Merge, Pages configuration/reactivation, actual publication and final public
content/rights/source checks require **separate explicit operator release
authorization**, followed by live root-URL and rendered GitHub profile checks.
There is deliberately no Pages deploy workflow, privileged cross-repository token,
merge automation or runtime dependency. Enabling Pages and merging remain
separate operator decisions. Verify the final live root URL before recording
publication state at its owner.

Do not add clients, performance numbers, prices, offers, contacts, logos or new
source repositories without their own evidence and explicit publication review.
The generic focus section describes the public code; it is not a sellable offer.

## Visual QA recipe

Serve `site/` locally and inspect widths 320, 390, 768, 1024 and 1440px. Verify
anchor navigation, all three evidence disclosures, keyboard focus and the text
overview. Scroll through the whole page so lazy images load before full-page
screenshots. Check the README through GitHub's Markdown renderer, then view it
at mobile and desktop widths on both light and dark surrounds. A local GitHub
Markdown preview does not prove the special profile or GitHub image proxy is live.

The website intentionally uses the dark art direction in either OS theme. Standalone SVGs
have their own opaque backgrounds and system fonts; no web fonts, external
resources, raster payloads or vendor emblems are used. The website has one
optional local script; Original Profile SVG assets remain static. Optional generated `assets/hero-animated.svg` animates the six labeled ecosystem nodes along complete elliptical paths. The `<picture>` fallback selects the original static hero when reduced motion is requested and the existing compact hero on mobile. No JavaScript or external resources are used in the README.

The decorative two-ring header mark rotates independently in CSS, one linear
turn every 16 seconds from its existing -35° resting orientation. It starts on
page load, including without JavaScript. Reduced motion disables it and restores
the resting mark. Hero Play/Pause and Static artwork do not affect the header.

## Connected ecosystem hero preview

The inline hero and the desktop/compact Profile artwork share one generated
vector composition: the original full-height braid and six understated orbital nodes.
GitOps, Cloud and Apps navigate to existing pinned project sections. Context
and Agents are explicitly marked SOON; Agents points to a small local
exploratory-direction note, not a fourth source project or a runtime claim.
The AI node retains the exact previously pinned public-source ChatGPT prompt.
The mobile layout supplies larger HTML navigation targets; the README image
cannot provide individually clickable SVG links, so it has a separate Markdown
AI handoff. No new repository, source pin, private context or remote asset is
introduced.

The six icon nodes follow three differently tilted, eccentric ellipses on a
slow 56-second CSS cycle. Projected depth changes node scale and opacity; a
subtle foreground arc contrasts with the rear orbit line. The original tall
braid, pedestal and glow are retained instead of enclosing them in a sphere.
Compact labels remain readable, including the two SOON markers. Synchronized
phases maintain clearance between node silhouettes. Website and desktop README
share sampled trajectories; website hover/focus pauses the nodes. SVG links
receive pointer input before the underlying helix slider. Helix Play/Pause
remains independent; Static artwork stops both forms of hero motion. Reduced
motion and no-JS website fallback remain stationary. The compact README is static.
The audit now checks five exact local SVG fragment targets and one exact AI
URL, plus actual fragment existence; standalone SVGs still reject links.
No change to the pinned executable script is needed for the full CSS orbits.
This preview changes no Pages deployment; visual acceptance and release are
separate. Desktop and mobile browser regression tests should be run on the
exact candidate before publication.

## Public-source ChatGPT handoff experiment

A single link is drawn **inside the inline SVG on the website hero**. Hover
and keyboard focus highlight the linked node with CSS; touch can activate the
same link. The SVG is a native link, not a JavaScript click handler. When users
prefer reduced motion, the link remains visible without the pulse. The existing
helix slider, drag, Play/Pause, and static fallback are unchanged.

The destination is a prefilled public-source research request at chatgpt.com.
It cites GitHub, Pages and llms.txt and explicitly asks for evidence-backed claims.
The link **does not grant access** to private SELF/Notion/app data and cannot
guarantee the ChatGPT account ignores its own connected context. A visitor may
need to send the prefilled prompt; this URL format is an experimental deep link.

A strict exception in audit.py allows one exact outbound AI link within the
inline website SVG, pinned by ASK_AI_URL_SHA256 independently from export
hashes. Standalone SVG assets and GitHub README images stay noninteractive,
because SVG links embedded via img cannot be clicked. Any prompt edit must
review and update the independent URL digest and rerun negative security tests.
No executable scripts, tracking or extra external resources are added.
This Draft PR changes no Pages repository and requires separate visual,
accessibility and publication approval.

## Interactive orbital hero

`PUBLIC_PORTFOLIO_INTERACTIVE_ORBITAL_V1` adds progressive enhancement only to
Pages HTML. The builder embeds a complete, described static SVG with a transparent
canvas so its radial glow blends into the page gradient. Standalone Profile and
website image assets keep their opaque backgrounds. JavaScript
adds separate front/back strand paths using a variable phase, retains the
original paths for fallback, and moves only the orbital field by at most six
horizontal and four vertical SVG units. Frames are requested only during input,
parallax settling or explicitly started rotation. There is no hero motion on load,
momentum, external resource or API.

Click/tap the central helix or use **Play** to start a restrained phase rotation
(18° per second, based on frame timestamps); repeat to **Pause** at the exact
current angle. The compact button also supports Enter/Space. Nothing starts
automatically. A pointer press freezes the phase; horizontal movement of at least
8px selects manual dragging instead of toggling Play. Vertical touch gestures
continue scrolling and never start rotation.

Drag the central helix horizontally, focus it with Tab/click and immediately use
arrow keys (15° steps), or tap the two rotation buttons once. No Enter activation
is needed for the slider. Home resets the orientation; End selects 359°.
The control exposes a name, current angle and instructions to accessibility
APIs. Arrow handlers are local to that focused control. Manual input stops Play;
release/cancel leaves manual rotation stopped. Leaving the controls with keyboard
focus, losing window focus or hiding the tab also stops Play. Returning never
resumes it without another explicit action. Hidden/idle states schedule no
continuing frames; long frame delays are capped to avoid a sudden jump.
The **Static artwork** toggle restores the original SVG and disables hero motion.
Reduced motion, missing input support, unavailable/disabled JavaScript and
initialization or interaction errors keep the static artwork. The OS motion
preference is also respected if it changes while the page is open.

Security remains fail closed: only one exact
`<script src="assets/orbital.js" defer></script>` is accepted alongside JSON-LD.
The audit independently pins its SHA-256 in `ORBITAL_JS_SHA256`, so rehashing the
export metadata alone cannot admit changed executable bytes. Any script edit
requires inspecting the entire script, updating that literal digest in the same
review, regenerating `site/`, and rerunning the negative tests. The digest is a
review boundary, not a signature or proof of independent approval. Inline SVG
uses the same static element/attribute/paint guard as Profile SVG assets.

### Repeating browser regression checks

Use an existing Node/Playwright and Chrome installation. This optional QA runner
is separate from the standard-library build and Python CI; it does not install
packages or browsers. With Playwright resolvable by Node:

```sh
QA_DIR=/tmp/orbital-browser-qa node tests/browser_orbital.cjs
```

If necessary, set `PLAYWRIGHT_MODULE` to the existing Playwright module path.
`BROWSER_CHANNEL` defaults to `chrome`. The runner creates its own temporary
loopback HTTP server, closes it and its browser contexts, and stores screenshots,
an accessibility snapshot, a desktop interaction recording and `results.json`
in `QA_DIR` (or a temporary directory). Keep these QA artifacts outside Git and
outside the exported product.

The suite covers desktop 1440×1024 and 1280×720; touch 390×844 and 320×844;
hover, bounded parallax, reversible drag, release/leave/cancel, click-vs-drag,
opt-in Play/Pause, Enter/Space, immediate arrows after Tab/click focus, tap
alternatives, native vertical touch scrolling, static mode, dynamic
reduced motion, no JavaScript, unsupported input and injected failures. It
checks console/network health, same-origin-only resources, page identity,
responsive overflow, navigation and disclosures, and idle frame scheduling.
The clock/visibility case injects rAF timestamps and a visibility event to verify
equal rotation at 20/60Hz, stall limits and hidden-state cancellation. It tests
the lifecycle handler deterministically, not the browser's native tab UI.
Recorded timing is a local observation, not an FPS or field-performance claim.
Visual inspection and assistive-technology review remain separate from these
assertions; operator visual acceptance is still required.

Stage 1 stops at the Profile Draft PR. Under this same task, export to Pages
only after the operator separately approves/merges the source revision. No
browser test, script digest or CI pass authorizes merge or publication.

## Project visual language

The three project illustrations use the shared project layout renderer in
`scripts/art.py`. Git desired state/reconciliation/cluster, provisioning/bootstrap/
delivery and UI/API/dialog state have different pictograms and paths, but share
the same static orbital field, spherical node geometry and palette. Each node has a radial-gradient core, a halo, its own pictogram, and a label outside the sphere. Motion illustrates
conceptual flow, not runtime status or telemetry. Standalone Profile SVGs and the
exported static art remain inert. The three website SVGs have distinct scoped IDs
and no links; the inline hero retains its original link contract. The audited
export inventory is unchanged.

Local CSS sequences the node brightness, pictogram, terminal, halo and outgoing signal (18/21/24 seconds). The reconciliation pictogram rotates only during its own phase. The
independent IntersectionObserver in the reviewed local script pauses offscreen
cards and hidden documents without scheduling animation frames. Reduced motion,
no JavaScript or unavailable IntersectionObserver leaves a static illustration.
The inline viewBox crops only peripheral background, not the meaningful nodes.
The browser suite samples the three spherical core brightness phases and icon styles, checks all three diagrams on desktop and mobile, including hidden/offscreen pause, reduced motion and disabled JS. The accepted hero is not regenerated
with changed geometry. This is a draft preview, not authorization to publish.

## Historical orbital study

`templates/orbital-study.html` preserves the first sphere composition (public
commit `11ab628f8aeb79103bf86ae80c6aa20428812a45`, 5 December 2026).
`templates/orbital-study.css` preserves that revision's original styles and
14-second opt-in node drift. The two files are a historical visual snapshot,
not a second editorial manifest. The same reviewed `assets/orbital.js` powers
the original helix controls; no additional JavaScript or remote assets are
introduced. Only the identity and existing reviewed AI link are substituted by
the generator. The five SVG/mobile navigation links target the main profile
sections, and the footer links to the study. The study is deliberately noindex
and does not change the main canonical, sitemap or public-source metadata.

Preview locally at `/orbital-study.html` using the existing HTTP server. The
main page retains its accepted full-height helix and 56-second orbit. Export
and audit require both study files and verify exact cross-page targets. Browser
QA remains separate from the deterministic build and static audit.
