#!/usr/bin/env python3
"""Evening workshop pixel banner for Awesome Craft HomeRobot. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


F = {
    "A": ["010", "101", "111", "101", "101"],
    "C": ["011", "100", "100", "100", "011"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "H": ["101", "101", "111", "101", "101"],
    "M": ["101", "111", "111", "101", "101"],
    "O": ["111", "101", "101", "101", "111"],
    "R": ["110", "101", "110", "101", "101"],
    "T": ["111", "010", "010", "010", "010"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
.spin{animation:spin 2.2s steps(4) infinite}
@keyframes spin{0%,100%{opacity:1}50%{opacity:.45}}
</style>
"""


def glyph(ch, x, y, col="#e8f0e8"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


# Cool evening workshop, wooden floor, no brand marks
sky = ["#10141c", "#141820", "#1a2030", "#222838", "#2a3040", "#323848", "#3a404c"]
for i, c in enumerate(sky):
    r(0, i * 3, W, 3, c)
# window-light band
r(0, 20, W, 2, "#5a7a6a")
r(0, 22, W, 2, "#3a5044")
# floor
r(0, 24, W, 10, "#2a2018")
r(0, 24, W, 1, "#4a3828")
for x in range(0, W, 8):
    r(x, 25, 1, 9, "#231610")

title = "CRAFT HOME"
tx, ty = 30, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#e8f0e8")

# Large workshop window
r(6, 8, 16, 12, "#1c2228")
r(7, 9, 14, 10, "#7ec8c0", "glow")
r(13, 9, 1, 10, "#1c2228")
r(7, 13, 14, 1, "#1c2228")

# Small house model on a crate (left)
r(8, 20, 8, 4, "#6a4630")
r(9, 16, 6, 4, "#d8c4a0")
r(8, 15, 8, 1, "#8a4a30")
r(9, 14, 6, 1, "#9a5438")
r(10, 13, 4, 1, "#aa5e40")
r(11, 17, 2, 3, "#5a3020")
r(12, 18, 1, 1, "#e0a84a", "led")
r(14, 17, 1, 1, "#7ec8c4", "glow2")

# Workbench on the right
r(62, 21, 32, 2, "#6a4630")
r(63, 23, 2, 7, "#4a3020")
r(90, 23, 2, 7, "#4a3020")
r(62, 21, 32, 1, "#8a6240")

# Simple 3D-printer-like frame on the bench (no brand)
r(66, 13, 10, 1, "#4a5560")
r(66, 13, 1, 8, "#4a5560")
r(75, 13, 1, 8, "#4a5560")
r(67, 16, 8, 1, "#6a7a84")
r(69, 17, 4, 4, "#c8b090")
r(70, 14, 2, 2, "#7ec8c0", "glow3")

# Desk lamp
r(82, 14, 3, 1, "#d8c4a0")
r(83, 11, 1, 3, "#5a4030")
r(82, 10, 3, 1, "#f0d080", "glow3")
r(81, 11, 5, 2, "#f4e0a0", "glow")

# Tiny robot arm silhouette on the bench
r(88, 16, 1, 5, "#6a7a84")
r(88, 16, 4, 1, "#8a9aa4")
r(91, 16, 1, 3, "#6a7a84")
r(90, 18, 3, 1, "#c8d0d4")

# Plant
r(95, 20, 1, 4, "#4a3020")
r(94, 18, 3, 2, "#3d6a38", "glow2")
r(95, 17, 1, 1, "#4a7a40")

# Round robot vacuum on the floor (centre-left), with lidar turret
# body
r(28, 26, 16, 5, "#c8d0d4")
r(27, 27, 18, 3, "#b8c0c4")
r(29, 25, 14, 1, "#d8e0e4")
r(30, 31, 12, 1, "#a8b0b4")
# bumper stripe
r(27, 28, 1, 2, "#3a4048")
r(44, 28, 1, 2, "#3a4048")
r(29, 26, 14, 1, "#4a5560")
# lidar turret
r(34, 23, 4, 3, "#4a5560")
r(35, 22, 2, 1, "#6a7a84")
r(35, 23, 2, 2, "#7ec8c0", "spin")
# status LED
r(31, 28, 1, 1, "#5ae07a", "led")
r(40, 28, 1, 1, "#5ae07a", "led2")
# caster hint
r(31, 30, 2, 1, "#2a2018")
r(39, 30, 2, 1, "#2a2018")

# Smaller second vacuum further right, mid-clean path
r(48, 28, 10, 4, "#a8b8b0")
r(49, 27, 8, 1, "#b8c8c0")
r(51, 25, 4, 2, "#4a5560")
r(52, 25, 2, 2, "#e8c84a", "spin")
r(50, 29, 1, 1, "#5ae07a", "led3")

# Dust-bin workshop crate
r(18, 27, 6, 5, "#6a4630")
r(19, 26, 4, 1, "#8a6240")
r(20, 28, 2, 2, "#3a3028")

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    f"{style}{''.join(out)}</svg>\n"
)
dest = Path(__file__).resolve().parent / "assets" / "craft-homerobot.svg"
dest.parent.mkdir(exist_ok=True)
dest.write_text(svg)
print("wrote", dest, "rects", len(out))
