#!/usr/bin/env python3
"""Build the profile activity log from public GitHub data. Python 3.11+, no packages."""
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


# Lead with the featured repositories. New entries follow the established order.
ORDER = [
    "advanced-voice-agents-SDK", "vo-ip-agent-conversationnel", "vision-lab",
    "agent_loop", "intention1.0", "thalamus-usecase-ssa-",
    "golddy", "tacosGPU", OWNER,
    "echotrack-frontend", "echo-track-backend",
    "agent-classifier", "zoo-arcadia-app2",
]
LABELS = {
    "advanced-voice-agents-SDK": "Voice Agent SDK", "vo-ip-agent-conversationnel": "VoIP",
    "vision-lab": "PerceptionLab", "thalamus-usecase-ssa-": "Thalamus",
    "agent-classifier": "Classifier", "echotrack-frontend": "Echo / UI",
    "echo-track-backend": "Echo / API", "zoo-arcadia-app2": "Arcadia",
    "intention1.0": "Intention", OWNER: "Profile", "agent_loop": "Agent Loop",
    "self-operating-computer": "Self Operating", "UI-TARS-matformer": "UI-TARS",
    "AI-Scientist-v2": "AI Scientist",
}


def ordered(repos, forks):
    def rank(r):
        name = r["name"]
        return (ORDER.index(name) if name in ORDER else len(ORDER), name.lower())
    return sorted((r for r in repos if r["fork"] == forks), key=rank)


def cover(projects, forks, mobile):
    """Keep the disclosure still until the reader opens the animation."""
    w, h = (630, 154) if mobile else (1000, 156)
    cx, cy, radius = (516, 78, 42) if mobile else (760, 79, 49)
    label = f"{projects} PROJECTS  /  {forks} FORKS"
    # Project the two rims of the disk onto fixed-width type.
    rows = []
    rng = random.Random("eclipse")
    step = 3.5
    start = 415 if mobile else 484
    for line in range(3, h, 5):
        row = []
        for j in range(int((w-start)/step)):
            x, y = (start + j*step - cx)/radius, (line - cy)/radius
            y += .135*x
            d = math.hypot(x, y)
            if d < 1:
                row.append("\u00a0")
                continue
            t = (1.55 if y < 0 else 1.10) - x*x
            curve = math.sqrt((t + math.hypot(t, .36))/2)
            band = math.exp(-((abs(y)-curve)/(.18 if y < 0 else .10))**2)
            value = (band + .9*math.exp(-((d-1)/.065)**2)) * (.4 + rng.random()) * min(1, j/14)
            row.append("\u00a0.:-=+*#@"[min(8, int(value*9))])
        rows.append(f'<text x="{start}" y="{line}" textLength="{len(row)*step:.1f}" '
                    f'lengthAdjust="spacingAndGlyphs">{"".join(row)}</text>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<title>Eclipse and black hole · {label}</title>
<defs>
<linearGradient id="disk"><stop stop-color="#f08340"/><stop offset=".42" stop-color="#fff3d4"/><stop offset="1" stop-color="#f69c4c"/></linearGradient>
<radialGradient id="light"><stop stop-color="#ffac46" stop-opacity=".55"/><stop offset="1" stop-color="#ffac46" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{w}" height="{h}" fill="#06080b"/>
<ellipse cx="{cx-20}" cy="{cy}" rx="{radius*3}" ry="{radius*1.72}" fill="url(#light)"/>
<circle cx="{cx}" cy="{cy}" r="{radius}" fill="#010204" stroke="url(#disk)" stroke-width=".8"/>
<g font-family="DejaVu Sans Mono, Liberation Mono, monospace" font-weight="bold">
<g fill="url(#disk)" font-size="6.1" xml:space="preserve">{"".join(rows)}</g>
<path fill="#ffdda1" d="M27 81v26l21-13Z"/>
<text x="27" y="52" font-size="{19 if mobile else 18}" fill="#ffca86" letter-spacing="1.6">{label}</text>
<text x="62" y="105" font-size="{28 if mobile else 35}" fill="#fff8e4" letter-spacing="-1">Eclipse &amp; black hole</text>
</g>
</svg>
"""


def log(repos):
    table = ["| Repository | Main languages |", "| :--- | :--- |"]
    for repo in repos:
        name = repo["name"]
        label = LABELS.get(name, name)
        stack = " · ".join(escape(t) for t in repo["tech"])
        unit = "commit" if repo["commits"] == 1 else "commits"
        table.append(f'| [{label}](https://github.com/{OWNER}/{name})<br>'
                     f'{repo["commits"]} {unit} | {stack or "—"} |')
    return "\n".join(table)


def render(repos):
    projects = ordered(repos, False)
    forks = ordered(repos, True)
    files = {"cover.svg": cover(len(projects), len(forks), False),
             "cover-small.svg": cover(len(projects), len(forks), True)}
    text = f"""<details>
<summary>Flight log · {len(projects)} projects</summary>

The [daily refresh](./.github/workflows/galaxy.yml) counts my commits on each default branch over the past {DAYS} days. Languages are ranked by code size. The profile entry lists the tools used to build this README.

{log(projects)}

</details>"""
    if forks:
        text += f"""

<details>
<summary>Outer orbit · {len(forks)} forks</summary>

{log(forks)}

</details>"""
    for src in files.values():
        ET.fromstring(src)
    return text, files


START = "<!-- galaxy:start -->"
END = "<!-- galaxy:end -->"


def update(repos):
    """Refresh only the index and its two covers. Keep the approved WebP files intact."""
    page = ROOT / "README.md"
    current = page.read_bytes().decode("utf-8")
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
    if current != result:
        page.write_bytes(result.encode("utf-8"))
    print(f"Indexed {len(repos)} public repositories, {sum(r['commits'] for r in repos)} commits.")


if __name__ == "__main__":
    update(survey())
