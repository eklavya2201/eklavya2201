"""Generates assets/pipeline.svg, assets/skills.svg and assets/breakinggood.svg (original art, no game assets).

python tools/mine.py
"""
import pathlib
import random

from graphs import INK, W, block, frame, text
from voxel import cloud, hills, pixel_text, shade, text_width

DARK, PAPER, WOOD = "#3b2a20", "#f4ead2", "#8a5a35"


def centred(s, cx, y, px, col, bold=False):
    return text(s, cx - text_width(s, px, bold) / 2, y, px, col, bold)


def rail(x0, x1, y):
    ties = "".join(f'<rect x="{x}" y="{y}" width="8" height="10" fill="#5c3d24"/>' for x in range(x0, x1, 20))
    return ties + f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="4" fill="#c9ced6"/>'


def pipeline():
    H, top, low = 412, 262, 372  # canvas, main rail, fix tunnel rail
    rnd = random.Random(5)
    out = [cloud(0, 16, 8, 100, 40), cloud(0, 34, 6, 130, 110)]
    # ground: grass, dirt, stone, one square block at a time
    s = 30
    for r in range(12):
        for c in range(W // s):
            y = 92 + r * s
            base = "#5cb85c" if r == 0 else "#a86f45" if r < 3 else "#7d828b"
            out.append(f'<rect x="{c * s}" y="{y}" width="{s}" height="{s}" fill="{shade(base, rnd.choice((.94, .97, 1, 1.03)))}"/>')
    for x, y, col in ((60, 332, "#3dc9c0"), (180, 392, "#ffd43b"), (330, 362, "#e8590c"), (1080, 332, "#ffd43b"), (1140, 392, "#3dc9c0"), (960, 392, "#e8590c")):
        for dx, dy in ((4, 6), (16, 3), (10, 16), (21, 19)):
            out.append(f'<rect x="{x + dx}" y="{y + dy}" width="6" height="6" fill="{col}"/>')
    # tunnels
    cave = "#33373e"
    out.append(f'<rect x="0" y="212" width="{W}" height="60" fill="{cave}"/>')
    out.append(f'<rect x="570" y="322" width="300" height="60" fill="{cave}"/>')
    out.append(f'<rect x="570" y="262" width="60" height="70" fill="{cave}"/><rect x="810" y="262" width="60" height="70" fill="{cave}"/>')
    out.append(rail(0, W, top) + rail(570, 870, low))
    for x in (582, 612, 822, 852):  # ladder rails of the two shafts
        out.append(f'<rect x="{x}" y="272" width="4" height="100" fill="#c9ced6"/>')
    out.append(centred("FIX LOOP", 720, 288, 2.8, "#fffaf0", True))
    # signs
    signs = [("PROMPT", "PLAIN WORDS"), ("PLAN", "LLM PROPOSES"), ("BUILD", "3D AND PCB"), ("CHECK", "100+ RULES"), ("FILES", "READY TO MAKE")]
    for i, (a, b) in enumerate(signs):
        cx = 120 + i * 240
        out.append(f'<rect x="{cx - 5}" y="190" width="10" height="24" fill="#5c3d24"/>'
                   f'<rect x="{cx - 98}" y="112" width="196" height="80" fill="{WOOD}"/><rect x="{cx - 92}" y="118" width="184" height="68" fill="{PAPER}"/>')
        out.append(centred(a, cx, 126, 3.4, DARK, True) + centred(b, cx, 160, 2.2, "#5c4636"))
    # the cart: runs the line, fails its first check, goes round the fix loop once
    stops = [(0, -60, top), (8, 120, top), (12, 120, top), (20, 360, top), (24, 360, top), (32, 600, top), (36, 600, top),
             (44, 840, top), (48, 840, top), (53, 840, low), (61, 600, low), (66, 600, top), (74, 840, top), (78, 840, top),
             (86, 1080, top), (91, 1080, top), (96, 1270, top), (100, 1270, top)]
    keys = "".join(f"{p}%{{transform:translate({x}px,{y}px)}}" for p, x, y in stops)
    cart = (block(-9, -42, 18, "#e8590c") + '<rect x="-24" y="-28" width="48" height="20" fill="#9aa1ab"/>'
            '<rect x="-24" y="-28" width="48" height="4" fill="#c9ced6"/><rect x="-24" y="-12" width="48" height="4" fill="#6b717a"/>'
            '<rect x="-18" y="-9" width="10" height="9" fill="#1a1d22"/><rect x="8" y="-9" width="10" height="9" fill="#1a1d22"/>')
    good = block(-9, -42, 18, "#2f9e44")
    out.append(f"<style>.cart{{transform:translate(360px,{top}px);animation:run 16s linear infinite}}@keyframes run{{{keys}}}"
               ".ok{opacity:0;animation:ok 16s steps(1) infinite}@keyframes ok{0%{opacity:0}76%{opacity:1}100%{opacity:1}}"
               "@media (prefers-reduced-motion:reduce){.cart,.ok{animation:none}}</style>"
               f'<g class="cart">{cart}<g class="ok">{good}</g></g>')
    label = "How ANTIHORIZN runs: prompt, plan, build, check against 100+ rules, a fix loop from check back to build, then files ready to make"
    head = text("HOW ANTIHORIZN RUNS", 34, 36, 4, INK, True)
    return frame(H, label, "".join(out) + head, "#a9d8ff")


ROWS = [
    ("AI", "#2f9e44", ["AGENTS", "RAG", "MCP", "VOICE AI", "VISION", "OCR", "EVALS"]),
    ("MODELS", "#e8590c", ["LORA", "QLORA", "PEFT", "VLLM", "AWQ", "SYNTH DATA", "BENCHMARKS"]),
    ("CODE", "#3d8bd9", ["PYTHON", "TYPESCRIPT", "REACT", "NEXT.JS", "NODE.JS", "FASTAPI", ".NET"]),
    ("CLOUD", "#d9a514", ["POSTGRES", "REDIS", "QDRANT", "PINECONE", "GCP", "AWS", "DOCKER"]),
]


def cube(cx, y, col, r=17):
    h = r / 2
    return (f'<polygon points="{cx},{y} {cx + r},{y + h} {cx},{y + r} {cx - r},{y + h}" fill="{shade(col, 1.2)}"/>'
            f'<polygon points="{cx - r},{y + h} {cx},{y + r} {cx},{y + r * 2} {cx - r},{y + h + r}" fill="{shade(col, .9)}"/>'
            f'<polygon points="{cx + r},{y + h} {cx},{y + r} {cx},{y + r * 2} {cx + r},{y + h + r}" fill="{shade(col, .68)}"/>')


def skills():
    H = 464
    out = [f'<rect x="16" y="16" width="{W - 32}" height="{H - 32}" fill="{WOOD}"/><rect x="24" y="24" width="{W - 48}" height="{H - 48}" fill="#dccfb4"/>',
           text("INVENTORY", 44, 42, 3.6, DARK, True)]
    for r, (name, col, items) in enumerate(ROWS):
        y = 84 + r * 88
        out.append(text(name, 44, y + 29, 2.8, DARK, True))
        for c, item in enumerate(items):
            x = 182 + c * 140
            out.append(f'<rect x="{x}" y="{y}" width="134" height="80" fill="#a8987a"/><rect x="{x + 4}" y="{y + 4}" width="130" height="76" fill="#fbf5e6"/>'
                       f'<rect x="{x + 4}" y="{y + 4}" width="126" height="72" fill="{PAPER}"/>')
            out.append(cube(x + 67, y + 12, col) + centred(item, x + 67, y + 55, 2, DARK))
    label = "Skills. " + ". ".join(f"{n}: {', '.join(i)}" for n, _, i in ROWS)
    return frame(H, label, "".join(out), "#5cb85c")


def breakinggood():
    H = 340
    out = [cloud(0, 22, 9, 95, 50), cloud(0, 48, 6, 125, 100), hills(W, 262, ["#8fd18a", "#5cb85c", "#3f9e4a"])]
    # terminal
    out.append('<rect x="40" y="104" width="472" height="180" fill="#1a1d22"/><rect x="48" y="112" width="456" height="164" fill="#2b2f36"/>'
               '<rect x="60" y="124" width="432" height="140" fill="#0e1a12"/><rect x="246" y="284" width="60" height="22" fill="#1a1d22"/>'
               '<rect x="196" y="304" width="160" height="12" fill="#2b2f36"/>')
    out.append(text("> NPX BREAKINGGOOD <URL>", 76, 142, 2.8, "#69db7c"))
    out.append(text("> READING IT FIRST...", 76, 180, 2.8, "#c9ced6"))
    out.append(text("> RUNNING", 76, 218, 2.8, "#c9ced6"))
    out.append(f'<rect class="blink" x="{76 + text_width("> RUNNING", 2.8) + 10:.0f}" y="232" width="12" height="5" fill="#69db7c"/>'
               "<style>.blink{animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}"
               "@media (prefers-reduced-motion:reduce){.blink{animation:none}}</style>")
    # what goes in, what comes out
    for y, a, b, c, col in ((104, "GITHUB LINK", "RISKS CHECKED", "THEN RUNNING", "#2f9e44"), (200, "ANY WEBSITE", "REBUILT IN REACT", "WITH A MOCK API", "#3d8bd9")):
        for x, w in ((552, 226), (864, 296)):
            out.append(f'<rect x="{x}" y="{y}" width="{w}" height="84" fill="{WOOD}"/><rect x="{x + 6}" y="{y + 6}" width="{w - 12}" height="72" fill="{PAPER}"/>')
        out.append(centred(a, 665, y + 32, 2.8, DARK, True))
        out.append(centred(b, 1012, y + 17, 2.6, DARK, True) + centred(c, 1012, y + 47, 2.6, "#5c4636"))
        for k in range(3):
            out.append(block(792 + k * 22, y + 33, 18, col))
    out.append(pixel_text("BREAKINGGOOD", 40, 30, 5, "#fffaf0", DARK, 4, bold=True))
    out.append(text("ONE COMMAND, ANY URL", 552, 44, 3, INK, True))
    return frame(H, "breakinggood: one command, any URL. A GitHub link is checked for risks, then run. Any website is rebuilt in React with a mock API.", "".join(out), "#a9d8ff")


if __name__ == "__main__":
    assets = pathlib.Path(__file__).resolve().parent.parent / "assets"
    (assets / "pipeline.svg").write_text(pipeline(), encoding="utf-8")
    (assets / "skills.svg").write_text(skills(), encoding="utf-8")
    (assets / "breakinggood.svg").write_text(breakinggood(), encoding="utf-8")
