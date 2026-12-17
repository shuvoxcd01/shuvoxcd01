#!/usr/bin/env python3
"""Generate the retro arcade SVGs used by the profile README.

Run from the repository root:

    python3 tools/make_svgs.py

Everything is drawn from hand-made pixel grids, so the art is original and
needs no external fonts or images. Edit the CONFIG block and re-run to update.
"""

import random
from html import escape
from pathlib import Path

# ---------------------------------------------------------------- PALETTE ---
# Three accents, each with one job, plus two status colours and neutrals.
# Keep new art inside this list so the page reads as one system.
BG = "#0d1117"        # matches GitHub's dark theme, so the images sit flush
PANEL = "#120a33"     # card interiors
TRACK = "#1d1440"     # empty bar segments
FRAME = "#7b5cff"     # borders and decoration only, never text
TEXT = "#c9c2ff"      # body text
DIM = "#a08cff"       # small print (6.9:1 on BG)
WHITE = "#ffffff"
MAGENTA = "#ff2bd6"   # brand: headings and the hero
CYAN = "#00e5ff"      # information: labels, certifications, skill bars
YELLOW = "#ffd400"    # rewards: scores, levels, honors
GREEN = "#39ff14"     # status: unlocked / done
RED = "#ff3355"       # status: danger (bugs, the sleep bar)

# ----------------------------------------------------------------- CONFIG ---
YEARS_OF_XP = "7"  # years of professional experience (since Aug 2019)
STATS = [  # (label, value out of 100, bar colour)
    ("REINFORCEMENT LEARNING", 99, CYAN),
    ("CHESS ENGINE TINKERING", 90, CYAN),
    ("LLM WHISPERING", 86, CYAN),
    ("BUG SQUASHING", 78, CYAN),
    ("PATIENCE FOR TRAINING RUNS", 64, CYAN),
    ("SLEEP SCHEDULE", 9, RED),
]
KIND_COLOURS = {"CERTIFICATION": CYAN, "HONOR": YELLOW, "VOLUNTEERING": MAGENTA}
ACHIEVEMENTS = [  # (title lines, issuer, kind, icon); colour comes from kind
    (["FUNDAMENTALS OF", "REINFORCEMENT LEARNING"], "COURSERA · U. OF ALBERTA", "CERTIFICATION", "trophy"),
    (["PREDICTION AND CONTROL WITH", "FUNCTION APPROXIMATION"], "COURSERA · U. OF ALBERTA", "CERTIFICATION", "trophy"),
    (["A COMPLETE REINFORCEMENT", "LEARNING SYSTEM (CAPSTONE)"], "COURSERA · U. OF ALBERTA", "CERTIFICATION", "trophy"),
    (["HUGGING FACE DEEP", "REINFORCEMENT LEARNING", "COURSE"], "HUGGING FACE", "CERTIFICATION", "trophy"),
    (["CODE IN PLACE", "SECTION LEADER"], "STANFORD CODE IN PLACE", "VOLUNTEERING", "star"),
    (["DEAN'S LIST HONORS"], "ACADEMIC AWARD", "HONOR", "star"),
]
SPECIAL_MOVES = [
    "POLICY GRADIENT PUNCH",
    "TEMPORAL-DIFFERENCE TELEPORT",
    "MONTE CARLO TREE SMASH",
    "PROMPT-FU",
]
# ---------------------------------------------------------------------------

OUT = Path(__file__).resolve().parent.parent / "assets"
# Images in a README cannot load web fonts, so small text uses each OS's
# monospace. Sans monospaces read as "terminal"; Courier read as typewriter.
# Headings are drawn as pixel lettering (pixel_text) and need no font at all.
MONO = "Menlo, Consolas, 'DejaVu Sans Mono', 'Liberation Mono', monospace"

FONT = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "C": ["01111", "10000", "10000", "10000", "10000", "10000", "01111"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "-": ["00000", "00000", "00000", "01110", "00000", "00000", "00000"],
    " ": ["00000"] * 7,
}

# An original "software bug": a spotted beetle, two leg-wiggle frames.
_BEETLE = [
    "...#...#...",
    "....###....",
    "..#######..",
    ".####.####.",
    ".#.##.##.#.",
    ".####.####.",
    "..###.###..",
]


def _legs(rows):
    out = []
    for r, row in enumerate(_BEETLE):
        if r in rows:
            row = "#" + row[1:-1] + "#"
        out.append(row)
    return out


BUG_A = _legs({3, 5})
BUG_B = _legs({2, 4, 6})

# The hero: a little RL agent robot.
ROBOT = [
    "....#....",
    "....#....",
    ".#######.",
    ".#.#.#.#.",
    ".#######.",
    "...###...",
    "#########",
    "#.#####.#",
    "..#...#..",
    ".##...##.",
]

# A bigger robot portrait for the player card. Letters pick colours.
PORTRAIT = [
    ".......y.......",
    ".......y.......",
    "......yyy......",
    "..ccccccccccc..",
    ".cc.........cc.",
    ".c..ggg.ggg..c.",
    ".c..gwg.gwg..c.",
    ".c..ggg.ggg..c.",
    ".c...........c.",
    ".c...mmmmm...c.",
    ".cc.........cc.",
    "..ccccccccccc..",
    ".....ccccc.....",
    "..ppppppppppp..",
    ".pp.ppppppp.pp.",
    "pp..pyyyyyp..pp",
    "pp..pyyyyyp..pp",
    "....ppppppp....",
    "....pp...pp....",
    "...ppp...ppp...",
]
PORTRAIT_COLOURS = {
    "y": YELLOW, "c": CYAN, "g": GREEN,
    "w": WHITE, "m": MAGENTA, "p": FRAME,
}


TROPHY = [
    "..#######..",
    "###########",
    "#.#######.#",
    "#.#######.#",
    ".#.#####.#.",
    "...#####...",
    "....###....",
    ".....#.....",
    "....###....",
    "...#####...",
]
STAR = [
    ".....#.....",
    "....###....",
    "....###....",
    "###########",
    ".#########.",
    "..#######..",
    "..#######..",
    ".####.####.",
    ".##.....##.",
    "##.......##",
]


def pixels(grid, x, y, size, fill=None, colours=None):
    """Return <rect> tags for a pixel grid. '.', '0' and ' ' are empty."""
    out = []
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch in ".0 ":
                continue
            colour = colours[ch] if colours else fill
            out.append(
                f'<rect x="{x + c * size}" y="{y + r * size}" '
                f'width="{size}" height="{size}" fill="{colour}"/>'
            )
    return "".join(out)


def pixel_text(text, x, y, size, fill):
    out = []
    for i, ch in enumerate(text):
        out.append(pixels(FONT[ch], x + i * 6 * size, y, size, fill))
    return "".join(out)


def pixel_text_width(text, size):
    return len(text) * 6 * size - size


def scanlines_defs(w, h):
    return (
        '<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">'
        '<rect width="4" height="2" fill="#000" opacity="0.2"/></pattern>'
        '<radialGradient id="vignette" cx="50%" cy="50%" r="75%">'
        '<stop offset="60%" stop-color="#000" stop-opacity="0"/>'
        '<stop offset="100%" stop-color="#000" stop-opacity="0.5"/></radialGradient>'
    )


def crt_overlay(w, h):
    return (
        f'<rect width="{w}" height="{h}" fill="url(#scan)" class="flicker"/>'
        f'<rect width="{w}" height="{h}" fill="url(#vignette)"/>'
    )


def title_screen():
    w, h = 840, 370
    rnd = random.Random(1987)
    stars = []
    for _ in range(70):
        sx, sy = rnd.randrange(0, w), rnd.randrange(30, h - 10)
        s = rnd.choice([2, 2, 2, 3])
        col = rnd.choice([WHITE, CYAN, MAGENTA, YELLOW])
        dur = rnd.choice([1.2, 1.8, 2.4, 3.0])
        delay = round(rnd.random() * 3, 2)
        stars.append(
            f'<rect x="{sx}" y="{sy}" width="{s}" height="{s}" fill="{col}" '
            f'class="twinkle" style="animation-duration:{dur}s;'
            f'animation-delay:-{delay}s"/>'
        )

    size = 13
    title = "SHUVO"
    tw = pixel_text_width(title, size)
    tx, ty = (w - tw) // 2, 62

    bug_size = 4
    bugs = []
    for i in range(5):
        bx = i * 70
        bugs.append(
            f'<g class="frameA">{pixels(BUG_A, bx, 0, bug_size, RED)}</g>'
            f'<g class="frameB">{pixels(BUG_B, bx, 0, bug_size, RED)}</g>'
        )

    ps = "PRESS START"
    ps_size = 3
    psw = pixel_text_width(ps, ps_size)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Arcade title screen: SHUVO, Falguni Das Shuvo, press start">
<defs>
{scanlines_defs(w, h)}
<linearGradient id="sunset" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="{YELLOW}"/><stop offset="100%" stop-color="{MAGENTA}"/>
</linearGradient>
<filter id="glow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<style>
.twinkle{{animation:tw 2s steps(2) infinite}}
@keyframes tw{{0%{{opacity:1}}100%{{opacity:.15}}}}
.blink{{animation:bl 1.1s steps(1) infinite}}
@keyframes bl{{50%{{opacity:0}}}}
.march{{animation:mv 6s steps(12) infinite alternate}}
@keyframes mv{{from{{transform:translate(70px,0)}}to{{transform:translate(380px,0)}}}}
.frameA{{animation:fa .8s steps(1) infinite}}
.frameB{{animation:fa .8s steps(1) infinite;animation-delay:-.4s}}
@keyframes fa{{50%{{opacity:0}}}}
.hero{{animation:hv 4s steps(16) infinite alternate}}
@keyframes hv{{from{{transform:translate(110px,0)}}to{{transform:translate(690px,0)}}}}
.zap{{animation:zp .5s steps(1) infinite}}
@keyframes zp{{50%{{opacity:0}}}}
.flicker{{animation:fl 0.15s infinite alternate}}
@keyframes fl{{from{{opacity:.9}}to{{opacity:1}}}}
text{{font-family:{MONO};font-weight:bold}}
</style>
<rect width="{w}" height="{h}" fill="{BG}"/>
{''.join(stars)}
<text x="24" y="26" fill="{MAGENTA}" font-size="15">1UP</text>
<text x="24" y="44" fill="{WHITE}" font-size="15">000042</text>
<text x="{w // 2}" y="26" fill="{MAGENTA}" font-size="15" text-anchor="middle">HI-SCORE</text>
<text x="{w // 2}" y="44" fill="{WHITE}" font-size="15" text-anchor="middle">999999</text>
<text x="{w - 24}" y="26" fill="{MAGENTA}" font-size="15" text-anchor="end">2UP</text>
<text x="{w - 24}" y="44" fill="{WHITE}" font-size="15" text-anchor="end">000000</text>
<g opacity="0.9">{pixel_text(title, tx + 6, ty + 6, size, CYAN)}</g>
<g filter="url(#glow)">{pixel_text(title, tx, ty, size, "url(#sunset)")}</g>
<text x="{w // 2}" y="{ty + 7 * size + 34}" fill="{CYAN}" font-size="20" text-anchor="middle" letter-spacing="3">FALGUNI DAS SHUVO</text>
<text x="{w // 2}" y="{ty + 7 * size + 56}" fill="{TEXT}" font-size="13" text-anchor="middle" letter-spacing="2">ML ENGINEER · RL WIZARD · CHESS GOBLIN · ATARI WHISPERER</text>
<g transform="translate(0,{ty + 7 * size + 74})"><g class="march">{''.join(bugs)}</g></g>
<g class="blink">{pixel_text(ps, (w - psw) // 2, h - 100, ps_size, WHITE)}</g>
<g transform="translate(0,{h - 62})"><g class="hero">
<rect x="16" y="-22" width="3" height="18" fill="{MAGENTA}" class="zap"/>
{pixels(ROBOT, 0, 0, 4, MAGENTA)}
</g></g>
<text x="24" y="{h - 8}" fill="{DIM}" font-size="12">© 1995–2026 SHUVO-SOFT</text>
<text x="{w - 24}" y="{h - 8}" fill="{DIM}" font-size="12" text-anchor="end">CREDIT 01</text>
{crt_overlay(w, h)}
</svg>
"""


def player_card():
    w, h = 840, 380
    psize = 9
    pw = len(PORTRAIT[0]) * psize
    px, py = 46, 96

    heading = "- PLAYER SELECT -"
    rows = []
    bx, by = 330, 120
    seg_w, seg_gap, segs = 14, 3, 20
    for i, (label, val, col) in enumerate(STATS):
        y = by + i * 36
        filled = round(val / 100 * segs)
        boxes = []
        for s in range(segs):
            on = s < filled
            boxes.append(
                f'<rect x="{bx + s * (seg_w + seg_gap)}" y="{y + 8}" width="{seg_w}" '
                f'height="12" fill="{col if on else TRACK}"'
                + (f' class="seg" style="animation-delay:{0.06 * s + 0.15 * i:.2f}s"' if on else "")
                + "/>"
            )
        rows.append(
            f'<text x="{bx}" y="{y}" fill="{TEXT}" font-size="12" letter-spacing="1">{label}</text>'
            f'<text x="{bx + segs * (seg_w + seg_gap) + 10}" y="{y + 19}" fill="{col}" font-size="14">{val:>3}</text>'
            + "".join(boxes)
        )

    moves = "".join(
        f'<text x="40" y="{py + len(PORTRAIT) * psize + 60 + i * 18}" fill="{TEXT}" font-size="12">▸ {m}</text>'
        for i, m in enumerate(SPECIAL_MOVES)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h + 80}" viewBox="0 0 {w} {h + 80}" role="img" aria-label="Player select card for Shuvo, class RL Mage, with stat bars">
<defs>{scanlines_defs(w, h)}</defs>
<style>
text{{font-family:{MONO};font-weight:bold}}
.seg{{animation:on .01s backwards}}
@keyframes on{{from{{opacity:0}}to{{opacity:0}}}}
.blink{{animation:bl 1s steps(1) infinite}}
@keyframes bl{{50%{{opacity:0}}}}
.bob{{animation:bob 1.2s steps(2) infinite}}
@keyframes bob{{50%{{transform:translateY(-6px)}}}}
.flicker{{animation:fl .15s infinite alternate}}
@keyframes fl{{from{{opacity:.9}}to{{opacity:1}}}}
</style>
<rect width="{w}" height="{h + 80}" fill="{BG}"/>
<rect x="8" y="8" width="{w - 16}" height="{h + 64}" fill="none" stroke="{FRAME}" stroke-width="4"/>
<rect x="16" y="16" width="{w - 32}" height="{h + 48}" fill="none" stroke="{FRAME}" stroke-opacity="0.6" stroke-width="2" stroke-dasharray="6 6"/>
{pixel_text(heading, (w - pixel_text_width(heading, 3)) // 2, 34, 3, MAGENTA)}
<rect x="{px - 14}" y="{py - 14}" width="{pw + 28}" height="{len(PORTRAIT) * psize + 28}" fill="{PANEL}" stroke="{FRAME}" stroke-width="3"/>
<g class="bob">{pixels(PORTRAIT, px, py, psize, colours=PORTRAIT_COLOURS)}</g>
<text x="40" y="{py + len(PORTRAIT) * psize + 40}" fill="{MAGENTA}" font-size="13">SPECIAL MOVES</text>
{moves}
<text x="{bx}" y="92" fill="{WHITE}" font-size="15">P1: SHUVO</text>
<text x="{bx + 150}" y="92" fill="{CYAN}" font-size="15">CLASS: RL MAGE</text>
<text x="{bx + 340}" y="92" fill="{YELLOW}" font-size="15">LVL {YEARS_OF_XP}</text>
<text x="{bx + 340}" y="108" fill="{YELLOW}" font-size="10">({YEARS_OF_XP}+ YRS XP)</text>
{''.join(rows)}
<text x="{bx}" y="{by + len(STATS) * 36 + 16}" fill="{TEXT}" font-size="12">HOME BASE: DHAKA, BANGLADESH</text>
<text x="{bx}" y="{by + len(STATS) * 36 + 36}" fill="{TEXT}" font-size="12">LANGUAGES: BENGALI (NATIVE) · ENGLISH · PYTHON</text>
<text x="{bx}" y="{by + len(STATS) * 36 + 56}" fill="{TEXT}" font-size="12">ALIGNMENT: CHAOTIC CURIOUS</text>
<g class="blink"><text x="{w - 40}" y="{h + 56}" fill="{WHITE}" font-size="14" text-anchor="end">▶ READY? (Y/N)</text></g>
{crt_overlay(w, h + 80)}
</svg>
"""


def divider():
    w, h = 840, 36
    # The divider has no background, so it must read on GitHub's light and dark
    # themes: violet pellets hold 4.3:1 against both, yellow only 1.4:1 on white.
    bug = pixels(BUG_A, 0, 0, 3, RED)
    robot = pixels(ROBOT, 0, 0, 3, MAGENTA)
    # Each pellet vanishes when the robot (running 20px -> 800px in 3s) reaches it.
    dots, frames = [], []
    for i, x in enumerate(range(70, 780, 24)):
        pct = round((x - 34) / 780 * 100, 1)
        frames.append(f"@keyframes e{i}{{0%,{pct}%{{opacity:1}}{pct + 0.1}%,100%{{opacity:0}}}}")
        dots.append(
            f'<rect x="{x}" y="16" width="5" height="5" fill="{FRAME}" '
            f'style="animation:e{i} 3s linear infinite"/>'
        )
    dots, frames = "".join(dots), "".join(frames)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="divider">
<style>
{frames}
.run{{animation:run 3s linear infinite}}
@keyframes run{{from{{transform:translate(20px,4px)}}to{{transform:translate(800px,4px)}}}}
</style>
{dots}
<g class="run">{robot}</g>
<g transform="translate(800,6)">{bug}</g>
</svg>
"""


def achievements():
    w = 840
    cols, gap, top = 3, 18, 64
    cw = (w - 2 * 24 - (cols - 1) * gap) // cols
    ch = 162
    rows_n = (len(ACHIEVEMENTS) + cols - 1) // cols
    h = top + rows_n * (ch + gap) + 30
    cards = []
    for i, (title, issuer, kind, icon) in enumerate(ACHIEVEMENTS):
        col = KIND_COLOURS[kind]
        x = 24 + (i % cols) * (cw + gap)
        y = top + (i // cols) * (ch + gap)
        delay = 0.5 + i * 0.6
        grid = TROPHY if icon == "trophy" else STAR
        title_lines = "".join(
            f'<text x="{x + 16}" y="{y + 88 + j * 17}" fill="{WHITE}" font-size="13">{escape(line)}</text>'
            for j, line in enumerate(title)
        )
        cards.append(f"""<g class="card" style="animation-delay:{delay:.1f}s">
<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{PANEL}" stroke="{col}" stroke-width="3"/>
<rect x="{x + 12}" y="{y + 12}" width="56" height="52" fill="{BG}"/>
<g class="shine" style="animation-delay:{delay + 0.3:.1f}s">{pixels(grid, x + 18, y + 16, 4, col)}</g>
<text x="{x + 80}" y="{y + 32}" fill="{col}" font-size="12" letter-spacing="1">{kind}</text>
<text x="{x + 80}" y="{y + 52}" fill="{TEXT}" font-size="10">{escape(issuer)}</text>
{title_lines}
<text x="{x + 16}" y="{y + ch - 12}" fill="{GREEN}" font-size="11">✔ UNLOCKED</text>
</g>""")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Achievements: four reinforcement learning certifications, Dean's List honors, and volunteer teaching as a Code in Place section leader">
<defs>{scanlines_defs(w, h)}</defs>
<style>
text{{font-family:{MONO};font-weight:bold}}
.card{{animation:pop .25s steps(3) backwards}}
@keyframes pop{{0%{{opacity:0}}100%{{opacity:1}}}}
.shine{{animation:sh 2.4s steps(1) infinite}}
@keyframes sh{{0%,85%{{opacity:1}}90%{{opacity:.3}}95%{{opacity:1}}}}
.blink{{animation:bl 1s steps(1) infinite}}
@keyframes bl{{50%{{opacity:0}}}}
.flicker{{animation:fl .15s infinite alternate}}
@keyframes fl{{from{{opacity:.9}}to{{opacity:1}}}}
</style>
<rect width="{w}" height="{h}" fill="{BG}"/>
{pixel_text("ACHIEVEMENTS", 24, 22, 3, MAGENTA)}
<text x="{w - 24}" y="40" fill="{GREEN}" font-size="16" text-anchor="end">{len(ACHIEVEMENTS)}/{len(ACHIEVEMENTS)} UNLOCKED</text>
{''.join(cards)}
<g class="blink"><text x="{w // 2}" y="{h - 12}" fill="{YELLOW}" font-size="12" text-anchor="middle">★ 100% COMPLETION ★</text></g>
{crt_overlay(w, h)}
</svg>
"""


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "title-screen.svg").write_text(title_screen())
    (OUT / "player-card.svg").write_text(player_card())
    (OUT / "divider.svg").write_text(divider())
    (OUT / "achievements.svg").write_text(achievements())
    print("wrote", ", ".join(p.name for p in sorted(OUT.glob("*.svg"))))


if __name__ == "__main__":
    main()
