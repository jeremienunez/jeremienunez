#!/usr/bin/env python3
"""Generate the profile sky from public GitHub data. Python 3.11+, no packages."""
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from html import escape
import json
import math
import os
from pathlib import Path
import random
import re
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlencode, urlsplit
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OWNER = "jeremienunez"
API = "https://api.github.com"
DAYS = 30


def get(path, **params):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-galaxy"}
    if token := os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + token
    url = API + path + ("?" + urlencode(params) if params else "")
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        return json.load(response), response.headers.get("Link", "")


def commits(path, since):
    """One result per page makes the last page number the exact count."""
    page = 1
    while True:
        try:
            records, links = get(path + "/commits", author=OWNER, since=since,
                                 page=page, per_page=1)
        except HTTPError as exc:
            if exc.code == 409 and b"Git Repository is empty" in exc.read():
                return 0
            raise
        last = re.search(r'<([^>]+)>; rel="last"', links)
        if last:
            return int(parse_qs(urlsplit(last[1]).query)["page"][0])
        if 'rel="next"' not in links:
            return page - 1 + len(records)
        page += 1


def survey():
    since = (datetime.now(timezone.utc) - timedelta(days=DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    repos = []
    page = 1
    while True:
        items, links = get(f"/users/{OWNER}/repos", type="owner", sort="full_name",
                           per_page=100, page=page)
        for repo in items:
            if (repo.get("private") is not False or repo.get("visibility") != "public"
                    or repo["owner"]["login"].lower() != OWNER):
                continue
            name = repo["name"]
            if not re.fullmatch(r"[a-zA-Z0-9._-]+", name) or name in (".", ".."):
                raise ValueError("Invalid repository name")
            path = f"/repos/{OWNER}/{name}"
            languages, _ = get(path + "/languages")
            stack = sorted(languages, key=lambda k: (-languages[k], k))[:3]
            # Linguist excludes the graphics and prose that make up this profile.
            if name == OWNER:
                stack = ["Markdown", "SVG", "Python"]
            repos.append(dict(name=name, fork=repo["fork"], tech=stack,
                              commits=commits(path, since)))
        if 'rel="next"' not in links:
            break
        page += 1
    names = {r["name"] for r in repos}
    if OWNER not in names or len(names) != len(repos):
        raise RuntimeError("Incomplete or inconsistent sky survey")
    return repos


# Fixed positions keep the chart familiar across updates. New worlds join the outer rows.
ORDER = [
    "agent_loop", "vision-lab", "intention1.0",
    "vo-ip-agent-conversationnel", "thalamus-usecase-ssa-",
    "golddy", "tacosGPU", OWNER,
    "echotrack-frontend", "echo-track-backend",
    "agent-classifier", "advanced-voice-agents-SDK", "zoo-arcadia-app2",
]
LABELS = {
    "advanced-voice-agents-SDK": "Voice SDK", "vo-ip-agent-conversationnel": "VoIP",
    "vision-lab": "Vision Lab", "thalamus-usecase-ssa-": "Thalamus",
    "agent-classifier": "Classifier", "echotrack-frontend": "Echo / UI",
    "echo-track-backend": "Echo / API", "zoo-arcadia-app2": "Arcadia",
    "intention1.0": "Intention", OWNER: "Profile", "agent_loop": "Agent Loop",
    "self-operating-computer": "Self Operating", "UI-TARS-matformer": "UI-TARS",
    "AI-Scientist-v2": "AI Scientist",
}
CODES = {
    "Python": "PY", "Rust": "RS", "JavaScript": "JS", "TypeScript": "TS",
    "Gherkin": "GHK", "Jupyter Notebook": "NB", "PLpgSQL": "PG", "Jinja": "J2",
    "Markdown": "MD", "HTML": "HT", "Shell": "SH", "Dockerfile": "DK",
    "Makefile": "MK", "Procfile": "PR", "BibTeX Style": "BIB", "CMake": "CM",
}
PALETTE = ("#b1ceff", "#ffba83", "#aaeee5", "#89dbff", "#dfc0ff", "#ffc9ae",
           "#d7ff70", "#c5e1ff", "#b6c0ff", "#8ce0d4", "#ffa89a", "#ffe4a8", "#a3c8ff")
FONT = "DejaVu Sans Mono, Liberation Mono, Consolas, monospace"
INK = "#050811"
LIME = "#d7ff70"


def label(name):
    return LABELS.get(name, name if len(name) < 15 else name[:13] + "…")


def code(tech):
    return CODES.get(tech, tech.upper()[:3])


def svg(w, h, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}" font-family="{FONT}" text-anchor="middle">\n'
            f'<title>{escape(title)}</title>\n{body}\n</svg>\n')


def glow(x, y, radius, color, strength, key):
    return (f'<radialGradient id="{key}"><stop stop-color="{color}" stop-opacity="{strength}"/>'
            f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>'
            f'<circle cx="{x}" cy="{y}" r="{radius}" fill="url(#{key})"/>')


def stardust():
    """Two inclined arms. Generate once, then clip to each local coordinate system."""
    rng = random.Random("Andromeda")
    for _ in range(6200):
        r = rng.uniform(45, 942)
        theta = 2.15 * math.log(r / 270) + rng.choice((0, math.pi)) + rng.gauss(0, .13)
        u = r * math.cos(theta) + rng.gauss(0, 20)
        v = .58 * r * math.sin(theta) + rng.gauss(0, 17)
        yield round(500 + .883*u + .469*v), round(543 - .469*u + .883*v)


DUST = list(stardust())


def sky(x, y, w, h, seed):
    """Sample a single star field in the coordinate system of each linked SVG."""
    rng = random.Random(f"{seed}/{x}/{y}")
    points = defaultdict(list)
    for _ in range(w * h // 470):
        u, v = rng.randrange(w), rng.randrange(h)
        points[rng.randrange(4)].append(f"M{u} {v}h.1")
    dust = "".join(f"M{u-x} {v-y}h.1" for u, v in DUST if x <= u < x+w and y <= v < y+h)
    # Concentric fragments of the same inclined orbital plane across the tiles.
    tracks = "".join(f'<ellipse rx="{r}" ry="{r * .62:.1f}"/>'
                     for r in (325, 333, 543, 790))
    return (f'<rect width="100%" height="100%" fill="{INK}"/>\n'
            f'<g transform="translate({500-x} {543-y}) rotate(-28)">'
            + glow(0, 0, 525, "#465aac", .22, "nebula")
            + f'<g fill="none" stroke="#7186c5" opacity=".23" stroke-width="1">{tracks}</g></g>\n'
            + f'<path d="{dust}" stroke="#92bbff" stroke-width="1.45" stroke-linecap="round" opacity=".34"/>'
            + "".join(f'<path d="{"".join(ps)}" stroke="#cedeFF" stroke-linecap="round" '
                      f'stroke-width="{[.9,1.3,1.6,2][g]}" opacity="{[.24,.4,.6,.77][g]}"/>'
                      for g, ps in points.items())
            + "".join(f'<path d="M{rng.randint(10,w-10)} {rng.randint(9,h-10)}h10m-5-5v10" '
                      f'stroke="#e6f3ff" opacity=".75"/>' for _ in range(w * h // 30000)))


def globe(r, tint, seed, step=5.1):
    """Shade a sphere on a fixed-width glyph grid with procedural bands and eddies."""
    rng = random.Random(seed)
    tilt = rng.uniform(-.62, .62)
    ct, st = math.cos(tilt), math.sin(tilt)
    phase = rng.random() * 6.28
    freq = rng.choice((8, 13, 24, 35))
    ramp = "  .:,-=+xo*%#@"
    dy = step * 1.48
    rows = []
    for i in range(-int(r / dy), int(r / dy) + 1):
        y = i * dy / r
        count = int(math.sqrt(1 - y * y) * r / step)
        cells = []
        for j in range(-count, count + 1):
            x = j * step / r
            z = math.sqrt(max(0, 1 - x*x - y*y))
            lat = y*ct + x*st
            lon = math.atan2(x*ct - y*st, z)
            swirls = math.sin(4*lon + phase + 1.6*math.cos(9*lat))
            band = math.cos(freq * (lat + .16*z) + phase + .6*swirls)
            sun = max(0, -.62*x - .59*y + .52*z)
            albedo = .88 + .19*band + .15*swirls + rng.uniform(-.15, .16)
            light = .12 + sun * albedo + .28 * (1-z)**3
            cells.append(ramp[min(len(ramp)-1, int(light*len(ramp)))])
        rows.append(f'<text y="{i*dy + step*.52:.1f}" textLength="{len(cells)*step:.1f}" '
                    f'lengthAdjust="spacingAndGlyphs">{"".join(cells)}</text>')
    return (f'<radialGradient id="stone" cx=".23" cy=".2" r=".83">'
            f'<stop stop-color="{tint}" stop-opacity=".28"/><stop offset="1" stop-color="{INK}"/>'
            f'</radialGradient><radialGradient id="light" gradientUnits="userSpaceOnUse" '
            f'cx="{-r*.57:.1f}" cy="{-r*.57:.1f}" r="{r*1.86:.1f}">'
            f'<stop stop-color="#fff"/><stop offset=".39" stop-color="{tint}"/>'
            f'<stop offset="1" stop-color="#43527b"/></radialGradient>'
            f'<circle r="{r}" fill="{INK}"/><circle r="{r}" fill="url(#stone)" '
            f'stroke="{tint}" stroke-opacity=".33"/>'
            f'<g fill="url(#light)" font-size="{step*1.75:.1f}" font-weight="bold" '
            f'xml:space="preserve">{"".join(rows)}</g>')


def orbit(tech, tint, a, angle, seed, still):
    """Project a circular orbit into an ellipse. Undo both rotations on the type."""
    rng = random.Random(seed)
    # All labels are outside the silhouette or in front at the still frame.
    phase = (.25 + rng.choice((0, 1, 2)) / 3) if len(tech) == 3 else rng.choice((.02, .48))
    period = round(18 * (a / 105)**1.5, 2)
    squash = .385
    b = round(squash * a, 2)
    moons = []
    for i, lang in enumerate(tech):
        turn = (phase + i / len(tech)) % 1
        if still:
            theta = math.tau * turn
            pose = f'transform="translate({a*math.cos(theta):.3f} {a*math.sin(theta):.3f})"'
        else:
            pose = f'class="moon" style="animation-delay:{-period*turn:.3f}s"'

        sigil = escape(code(lang))
        size = 14 if len(sigil) <= 2 else 13
        moons.append(f'<g {pose}>'
                     f'<g transform="scale(1 {1/squash:.5f}) rotate({-angle})">'
                     f'<circle r="17" fill="#080d19" stroke="{tint}" stroke-width="1.25"/>'
                     f'<text y="4.8" font-size="{size}" font-weight="bold" fill="{tint}">'
                     f'{sigil}</text></g></g>')
    css = "" if still else f"""<style>
@keyframes travel {{
 from {{transform:rotate(0turn) translateX({a}px) rotate(0turn)}}
 to {{transform:rotate(1turn) translateX({a}px) rotate(-1turn)}}
}}
.moon{{animation:travel {period}s linear infinite}}
@media(prefers-reduced-motion:reduce){{.moon{{animation-play-state:paused}}}}
</style>"""
    defs = css + """<defs>
<clipPath id="back"><rect x="-300" y="-240" width="600" height="240"/></clipPath>
<clipPath id="front"><rect x="-300" width="600" height="240"/></clipPath>
</defs>"""
    track = f"""
<ellipse rx="{a}" ry="{b}" fill="none" stroke="{tint}" stroke-width="1.3" opacity=".58"/>
<ellipse rx="{a-5}" ry="{b-2}" fill="none" stroke="{tint}" stroke-dasharray="1 6" opacity=".45"/>
<g transform="scale(1 {squash})">{''.join(moons)}</g>
"""
    def arc(half):
        return f'<g transform="rotate({angle})" clip-path="url(#{half})">{track}</g>'
    return defs + arc("back"), arc("front")


def title_of(repo):
    stack = ", ".join(repo["tech"]) or "No language data"
    unit = "commit" if repo["commits"] == 1 else "commits"
    return f'{repo["name"]} · {repo["commits"]} {unit} in {DAYS} days · {stack}'


def tile(repo, index, x, y, w, h, still=False):
    n = index % len(PALETTE)
    tint = PALETTE[n]
    name = repo["name"]
    activity = math.log1p(repo["commits"])
    radius = min(round(36 + 10 * activity), (h - 70)//2, w//4)
    a = min(round(radius * 1.77 + 7), w//2 - 25)
    angle = (-17, 12, -23, -14, 21, 16, -16, -20, 12, -19, 17, -11, 21)[n]
    bounds = math.hypot(math.sin(math.radians(angle)), .385 * math.cos(math.radians(angle)))
    a = min(a, int((h/2 - 43) / bounds))
    margin = max(radius + 4, math.ceil(bounds*a) + 19)
    cx = round(w/2 + (.65 * math.sin(index*2.7 + 1)) * (w//2 - a - 22))
    if w == 1000 or n == 6:
        cx = w//2
    cy = round(h/2 - 19 + .81 * math.sin(index*3.8) * (h/2 - 24 - margin))
    if n == 6:
        cy = h//2 - 15
    aura = min(round(radius * 1.47), cy-2, w-cx-1, cx-1)
    back, front = orbit(repo["tech"], tint, a, angle, name, still)
    name_text = escape(label(name))
    active = repo['commits']
    count = f'  +{active}' if active else ''
    normal = min(20, int((w-10) / (.63 * (len(name_text) + len(count)))))
    small = min(32, int((w-10) / (.63 * len(name_text))))
    padding = int(max(small*len(name_text), normal*(len(name_text)+len(count))) * .31 + 4)
    tx = max(padding, min(w-padding, cx))
    ty = cy + margin + 26
    return svg(w, h, title_of(repo),
               sky(x, y, w, h, repo["fork"])
               + f'\n<g transform="translate({cx} {cy})">'
               + glow(0, 0, aura, tint, round(min(.76, .2+.1*activity), 2), "aura")
               + back + globe(radius, tint, name, 5.6 if radius > 75 else 5.0) + front + '</g>\n'
               + f'<style>@media(max-width:{round(w*.55)}px){{.number{{display:none}}'
                 f'.label{{font-size:{small}px}}}}</style>\n'
               + f'<text x="{tx}" y="{ty}" class="label" font-size="{normal}" fill="#f3f6ff" '
                 f'font-weight="bold" stroke="{INK}" stroke-width="5" paint-order="stroke">'
                 f'{name_text}<tspan class="number" fill="{tint}" xml:space="preserve">{count}</tspan></text>')


def rows(repos):
    """Use asymmetric rows for the first thirteen objects, then extend the sky."""
    bands = [(202, [32, 36, 32]), (230, [53, 47]), (286, [29, 42, 29]),
             (215, [45, 55]), (208, [32, 36, 32])]
    if len(repos) == 14:
        bands[3] = (215, [34, 32, 34])
    index = 0
    y = 0
    while index < len(repos):
        h, widths = bands.pop(0) if bands else (220, [33, 34, 33])
        remaining = len(repos) - index
        if remaining < len(widths):
            widths = [100] if remaining == 1 else [50, 50]
        row = []
        x = 0
        for pct in widths:
            row.append((repos[index], index, x, y, pct*10, h))
            x += pct*10
            index += 1
        yield row
        y += h


def ordered(repos, forks):
    def rank(r):
        name = r["name"]
        return (ORDER.index(name) if name in ORDER else len(ORDER), name.lower())
    return sorted((r for r in repos if r["fork"] == forks), key=rank)


def cover(originals, forks, mobile):
    """The closed control is deliberately motionless alongside the main portrait."""
    w, h = (630, 178) if mobile else (1000, 164)
    cx, cy = (520, 99) if mobile else (750, 94)
    radius, span = (89, 169) if mobile else (121, 251)
    tilt = -18
    halo = round(radius*1.72)
    belt = "".join(
        f'<ellipse rx="{span-n}" ry="{(span-n)*.23:.1f}" fill="none" stroke="{color}" '
        f'stroke-width="{weight}" opacity="{strength}" stroke-dasharray="{dash}"/>'
        for n, weight, strength, dash, color in [
            (0, 1, .6, "none", "#ccdeff"), (6, 2, .8, "2 4", "#fcfff0"),
            (11, 3, 1, "none", LIME), (16, 1, .75, "none", "#ccdeff"),
            (22, 7, .45, "1 3", LIME), (30, 2, .6, "none", "#ffffff")])
    count = f"{originals} PROJECTS  /  {forks} FORKS"
    return svg(w, h, "Explore the project galaxy",
               sky(0, 0, w, h, "cover")
               + f'<g transform="translate({cx} {cy})">'
               + glow(0, 0, halo, LIME, .55, "halo")
               + f'<g transform="rotate({tilt})">{belt}</g>'
               + globe(radius, LIME, "rings", 6.25)
               + f'<g transform="rotate({tilt})"><clipPath id="cut">'
                 f'<rect x="-300" width="600" height="130"/></clipPath>'
                 f'<g clip-path="url(#cut)">{belt}</g></g></g>'
               + f'<g text-anchor="start" font-weight="bold">'
                 f'<text x="36" y="{h//2-18}" fill="{LIME}" font-size="{21 if mobile else 18}" '
                 f'letter-spacing="1.45" xml:space="preserve">{count}</text>'
                 f'<text x="34" y="{h//2+37}" fill="#f3f6ff" font-size="39" '
                 f'letter-spacing="-1.2">Open star map <tspan fill="{LIME}">_</tspan></text></g>')


def chart(repos, files):
    # No whitespace between inline links. Each row is exactly 100% wide.
    lines = []
    for row in rows(repos):
        links = []
        for repo, i, x, y, w, h in row:
            name = repo["name"]
            fn = f"planet-{name}.svg"
            files[fn] = tile(repo, i, x, y, w, h)
            # An SVG fragment can be lost when GitHub redirects the raw asset.
            fixed = f"still-{name}.svg"
            files[fixed] = tile(repo, i, x, y, w, h, still=True)
            title = escape(title_of(repo))
            links.append(f'<a href="https://github.com/{OWNER}/{name}"><picture>'
                         f'<source media="(prefers-reduced-motion: reduce)" srcset="./galaxy/{fixed}">'
                         f'<img src="./galaxy/{fn}" width="{w//10}%" align="middle" '
                         f'alt="{title}" title="{title}"></picture></a>')
        lines.append("".join(links))
    return "<p>" + "<br>\n".join(lines) + "</p>"


def log(repos):
    table = ["| Planet | Satellites |", "| :--- | :--- |"]
    for repo in repos:
        name = repo["name"]
        stack = " · ".join(f"<code>{escape(code(t))}</code> {escape(t)}" for t in repo["tech"])
        unit = "commit" if repo["commits"] == 1 else "commits"
        table.append(f'| [{label(name)}](https://github.com/{OWNER}/{name})<br>'
                     f'{repo["commits"]} {unit} | {stack or "—"} |')
    return "\n".join(table)


def render(repos):
    projects, forks = ordered(repos, False), ordered(repos, True)
    files = {"cover.svg": cover(len(projects), len(forks), False),
             "cover-small.svg": cover(len(projects), len(forks), True)}
    text = f"""<details>
<summary><picture><source media="(max-width: 640px)" srcset="./galaxy/cover-small.svg"><img src="./galaxy/cover.svg" width="93%" align="middle" alt="Open the star map with {len(projects)} projects and {len(forks)} forks"></picture></summary>

**Select a planet to open its repository.** My commits over the last {DAYS} days determine its size and glow. Satellites show the tech stack.

{chart(projects, files)}

<details>
<summary>Flight log · commits and satellites</summary>

The [daily refresh](./.github/workflows/galaxy.yml) counts my commits on each default branch. Each orbit shows up to three languages, ranked by bytes of code. For this profile, the satellites represent the README, the artwork and the generator.

{log(projects)}

</details>"""
    if forks:
        text += f"""

<details>
<summary>Outer orbit · {len(forks)} forks</summary>

{chart(forks, files)}

{log(forks)}

</details>"""
    text += "\n\n</details>"
    for src in files.values():
        ET.fromstring(src)
    return text, files


START = "<!-- galaxy:start -->"
END = "<!-- galaxy:end -->"


def update(repos):
    page = ROOT / "README.md"
    current = page.read_text(encoding="utf-8")
    if current.count(START) != 1 or current.count(END) != 1 or current.index(START) > current.index(END):
        raise RuntimeError("The README must have one marked galaxy section")
    block, files = render(repos)
    before = current.split(START)[0]
    after = current.split(END)[1]
    result = f"{before}{START}\n{block}\n{END}{after}"
    out = ROOT / "galaxy"
    out.mkdir(exist_ok=True)
    for name, content in files.items():
        (out / name).write_text(content, encoding="utf-8")
    previous = current.split(START)[1].split(END)[0]
    old = re.findall(r'src(?:set)?="[.]/galaxy/((?:planet|still)-[a-zA-Z0-9._-]+[.]svg)"', previous)
    for name in set(old) - files.keys():
        (out / name).unlink(missing_ok=True)
    if current != result:
        page.write_text(result, encoding="utf-8")
    print(f"Rendered {len(repos)} public repositories, {sum(r['commits'] for r in repos)} commits.")


if __name__ == "__main__":
    update(survey())
