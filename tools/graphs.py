"""Generates the blocky graphs under the header (original art, no game assets).

gh api graphql -f query='{user(login:"eklavya2201"){contributionsCollection{totalPullRequestContributions totalIssueContributions contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}' > contrib.json
python tools/graphs.py contrib.json  ->  assets/world.svg, assets/results.svg
"""
import json
import pathlib
import sys

from voxel import FONT, cloud, pixel_text, shade, text_width

FONT.update({
    "3": ["####.", "....#", "....#", ".###.", "....#", "....#", "####."],
    "4": ["#..#.", "#..#.", "#..#.", "#####", "...#.", "...#.", "...#."],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": [".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", "..#..", "..#..", "..#.."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."],
    "J": ["..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "%": ["##..#", "##..#", "...#.", "..#..", ".#...", "#..##", "#..##"],
    ":": [".", ".", "#", ".", "#", ".", "."],
})
W = 1200
INK, CREAM = "#1d3b5c", "#fffaf0"


def frame(H, label, body, bg):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{label}">'
        "<style>.drift{animation:drift linear infinite}"
        f"@keyframes drift{{from{{transform:translateX(-260px)}}to{{transform:translateX({W + 40}px)}}}}"
        "@media (prefers-reduced-motion:reduce){.drift{animation:none}}</style>"
        f'<defs><clipPath id="r"><rect width="{W}" height="{H}" rx="10"/></clipPath></defs>'
        f'<g clip-path="url(#r)"><rect width="{W}" height="{H}" fill="{bg}"/>{body}</g></svg>'
    )


def text(s, x, y, px, col=INK, bold=False):
    return pixel_text(s, x, y, px, col, col, 0, bold=bold)


def world(data):
    c = data["data"]["user"]["contributionsCollection"]
    cal = c["contributionCalendar"]
    weeks = [w["contributionDays"] for w in cal["weeks"]]
    days = [d for w in weeks for d in w]
    best = max(days, key=lambda d: d["contributionCount"])
    H, ox, oy, slab = 480, 88, 208, 24
    scale = 130 / best["contributionCount"]  # linear: height is the day's count

    def p(x, y, z):
        return f"{ox + x * 20 - y * 10:.1f},{oy + x * 3 + y * 7 - z:.1f}"

    def poly(col, *pts):
        return f'<polygon points="{" ".join(p(*q) for q in pts)}" fill="{col}"/>'

    out = [cloud(0, 30, 11, 90, 45), cloud(0, 70, 8, 120, 95)]
    cells = sorted(((x, y, d) for x, w in enumerate(weeks) for y, d in enumerate(w)), key=lambda t: (t[0] + t[1], t[0]))
    for x, y, d in cells:
        n = d["contributionCount"]
        h = n * scale + 3 if n else 0
        top = ("#5cc24a" if (x + y) % 2 else "#52b443") if n else ("#3d9be9" if (x + y) % 2 else "#4aa5ee")
        side = "#b9784a" if n else "#2f83cb"
        for z0, z1, col in ((-slab, 0, "#8a8f98" if n else "#2f83cb"), (0, h - min(h, 6), side), (h - min(h, 6), h, top)):
            if z1 > z0:
                out.append(poly(shade(col, .82), (x, y + 1, z0), (x + 1, y + 1, z0), (x + 1, y + 1, z1), (x, y + 1, z1)))
                out.append(poly(shade(col, .64), (x + 1, y, z0), (x + 1, y + 1, z0), (x + 1, y + 1, z1), (x + 1, y, z1)))
        out.append(poly(top, (x, y, h), (x + 1, y, h), (x + 1, y + 1, h), (x, y + 1, h)))
        if d is best:
            flag = (ox + (x + .5) * 20 - (y + .5) * 10, oy + (x + .5) * 3 + (y + .5) * 7 - h)
    # flag on the busiest day
    fx, fy = flag
    tag = f'BEST DAY: {best["contributionCount"]}'
    out.append(f'<rect x="{fx - 2:.1f}" y="{fy - 34:.1f}" width="4" height="34" fill="#8a5a35"/>'
               f'<rect x="{fx + 2:.1f}" y="{fy - 34:.1f}" width="20" height="13" fill="#e03131"/>')
    out.append(text(tag, fx - text_width(tag, 2.6) / 2, fy - 60, 2.6))
    # months along the front edge
    seen = None
    for x, w in enumerate(weeks):
        m = w[0]["date"][5:7]
        if m != seen and x and x < len(weeks) - 1:
            name = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()[int(m) - 1]
            out.append(text(name, ox + x * 20 - 66, oy + x * 3 + 49 + slab + 14, 2.4))
        seen = m if x else seen
    total = f'{cal["totalContributions"]:,}'
    active = sum(d["contributionCount"] > 0 for d in days)
    out.append(pixel_text(total, 40, 34, 7, CREAM, "#3b2a20", 5, bold=True))
    out.append(text("CONTRIBUTIONS IN 12 MONTHS", 42, 104, 3, bold=True))
    out.append(text(f'{active} ACTIVE DAYS  {c["totalPullRequestContributions"]} PULL REQUESTS  {c["totalIssueContributions"]} ISSUES', 42, 138, 2.4))
    out.append(text("EACH BLOCK IS A DAY. TALLER MEANS MORE. WATER MEANS NONE.", 40, H - 30, 2.4))
    span = f'{days[0]["date"]} to {days[-1]["date"]}'
    return frame(H, f"{total} GitHub contributions, {span}, drawn as a block world: {active} active days, busiest day {best['contributionCount']}", "".join(out), "#a9d8ff")


def block(x, y, s, col):
    e = s / 6
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{s}" height="{s}" fill="{col}"/>'
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{s}" height="{e:.1f}" fill="{shade(col, 1.18)}"/>'
            f'<rect x="{x:.1f}" y="{y + s - e:.1f}" width="{s}" height="{e:.1f}" fill="{shade(col, .75)}"/>')


OURS, OTHER, EMPTY = "#2f9e44", "#7a7f88", "#dccfb4"


def results():
    H, PW, out = 400, 368, []
    panels = [("CAD BENCHMARK", "TASKS PASSED OF 48"), ("VOICE AGENT", "SECONDS TO REPLY"), ("LLM ROUTER", "COST, 15 PROMPTS")]
    for i, (title, sub) in enumerate(panels):
        x = 24 + i * (PW + 24)
        out.append(f'<rect x="{x}" y="24" width="{PW}" height="{H - 48}" fill="#8a5a35"/>'
                   f'<rect x="{x + 8}" y="32" width="{PW - 16}" height="{H - 64}" fill="#f4ead2"/>')
        out.append(text(title, x + 26, 52, 3.2, "#3b2a20", True) + text(sub, x + 26, 86, 2.4, "#5c4636"))
    s, g = 23, 2  # block and gap: 12 blocks span 298 px

    def row(x, y, label, value, col):
        return (text(label, x, y, 2.4, "#3b2a20") +
                text(value, x + 298 - text_width(value, 3, True), y - 3, 3, "#3b2a20", True))

    # 1: one block per task, 4 rows of 12
    x = 24 + 26
    small = 18
    for y, label, n, col in ((124, "OUR 14B MODEL", 42, OURS), (244, "GPT-5.1", 35, OTHER)):
        out.append(row(x, y, label, f"{n}/48", col))
        for k in range(48):
            out.append(block(x + (k % 12) * (s + g), y + 26 + (k // 12) * (small + 2), small, col if k < n else EMPTY))
    # 2: range bars on a 0 to 3.5 s scale
    x += PW + 24
    k = 298 / 3.5
    for y, label, a, b, val, col in ((124, "BEFORE", 2.3, 3.4, "2.3-3.4", OTHER), (218, "AFTER", .85, 1.5, "0.85-1.5", OURS)):
        out.append(row(x, y, label, val, col) + f'<rect x="{x}" y="{y + 28}" width="298" height="34" fill="{EMPTY}"/>')
        out.append(f'<rect x="{x + a * k:.1f}" y="{y + 28}" width="{(b - a) * k:.1f}" height="34" fill="{col}"/>'
                   f'<rect x="{x + a * k:.1f}" y="{y + 28}" width="{(b - a) * k:.1f}" height="6" fill="{shade(col, 1.18)}"/>'
                   f'<rect x="{x + a * k:.1f}" y="{y + 56}" width="{(b - a) * k:.1f}" height="6" fill="{shade(col, .75)}"/>')
    for t in range(4):
        out.append(f'<rect x="{x + t * k - (t > 0):.1f}" y="284" width="2" height="8" fill="#5c4636"/>' + text(f"{t}", x + t * k - (5 if t else 0), 298, 2.4, "#5c4636"))
    # 3: plain bars from zero
    x += PW + 24
    for y, label, v, val, col in ((124, "WITHOUT ROUTER", 100, "100%", OTHER), (218, "TOKENMETER", 72.5, "72.5%", OURS)):
        w = 298 * v / 100
        out.append(row(x, y, label, val, col) + f'<rect x="{x}" y="{y + 28}" width="298" height="34" fill="{EMPTY}"/>'
                   f'<rect x="{x}" y="{y + 28}" width="{w:.1f}" height="34" fill="{col}"/>'
                   f'<rect x="{x}" y="{y + 28}" width="{w:.1f}" height="6" fill="{shade(col, 1.18)}"/>'
                   f'<rect x="{x}" y="{y + 56}" width="{w:.1f}" height="6" fill="{shade(col, .75)}"/>')
    out.append(text("27.5% CHEAPER", x, 298, 3, "#3b2a20", True))
    return frame(H, "Measured results. CAD benchmark: our 14B model 42 of 48, GPT-5.1 35 of 48. Voice agent reply time: 2.3 to 3.4 seconds before, 0.85 to 1.5 after. TokenMeter: 27.5% cheaper on 15 prompts.", "".join(out), "#5cb85c")


if __name__ == "__main__":
    assets = pathlib.Path(__file__).resolve().parent.parent / "assets"
    data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    (assets / "world.svg").write_text(world(data), encoding="utf-8")
    (assets / "results.svg").write_text(results(), encoding="utf-8")
