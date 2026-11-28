#!/usr/bin/env python3
"""Generate assets/img/hashboard.svg: a simplified technical line drawing of the
Bitmain Antminer Z15 Pro hashboard (marking BEZ36501_3x2_HashBoard_V2.0).

Sourced facts (see docs/hashboard-sources.md):
  - 6 x BM1746AA ASICs per board, "3x2" layout, two power groups of three ASICs
  - one temperature sensor per ASIC (board + on-die), exhaust row / intake row
  - a board voltage regulator with its own temperature reading
  - six heatsinks per board (copper base, heat pipes, aluminium fins, spring screws)
  - power-management IC, MOSFET and capacitor power stage; signal/interface connector
Placement of the power stage, connectors and test points is simplified/schematic.

Run: python3 scripts/build_hashboard_svg.py
"""
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "img" / "hashboard.svg"
G, GB, GD = "#C4A35A", "#E8C97A", "#8A7040"   # gold, bright gold, dim gold (site palette)
BG = "#0B0B0F"
FONT = "IBM Plex Mono, JetBrains Mono, ui-monospace, monospace"
o = []
def add(s): o.append(s)

def text(x, y, s, size=11, fill=GD, anchor="start", weight=500, extra=""):
    add(f'<text x="{x}" y="{y}" fill="{fill}" font-family="{FONT}" font-size="{size}" '
        f'text-anchor="{anchor}" font-weight="{weight}" letter-spacing=".06em" {extra}>{s}</text>')
def rect(x, y, w, h, stroke=G, sw=1.2, fill="none", rx=0, dash=None, op=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = f' opacity="{op}"' if op else ""
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}{p}/>')
def circle(x, y, r, stroke=G, sw=1.2, fill="none"):
    add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def line(x1, y1, x2, y2, stroke=G, sw=1, dash=None, op=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = f' opacity="{op}"' if op else ""
    add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{d}{p}/>')

def callout(label, tx, ty, px, py, anchor="start", sub=None):
    """Label at (tx,ty); thin leader to the part at (px,py)."""
    lx = tx + (0 if anchor == "start" else -0)
    text(tx, ty, label, 14, GB, anchor, 600)
    if sub:
        text(tx, ty + 18, sub, 11, GD, anchor, 500)
    # leader starts just above/below the text
    sy = ty + (6 + (18 if sub else 0)) if py > ty else ty - 18
    sx = tx + 10
    line(sx, sy, px, py, GB, 0.8, op=0.8)
    circle(px, py, 2.6, GB, 1, GB)

W, H = 2000, 720
add('<?xml version="1.0" encoding="UTF-8"?>')
add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" fill="none" role="img" aria-labelledby="title desc">')
add('<title>Antminer Z15 Pro hashboard (illustration)</title>')
add('<desc>Simplified technical line drawing of the Bitmain Antminer Z15 Pro hashboard (board marking BEZ36501_3x2_HashBoard_V2.0): six BM1746AA Equihash ASICs in a 3 by 2 layout, two power groups of three, a temperature sensor beside each ASIC, one heatsink per ASIC, a power stage, a DC power input and a signal connector. Drawn from published repair documentation; component placement is simplified and not to scale. Not affiliated with Bitmain.</desc>')
add('<defs>'
    '<pattern id="bp-grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M 40 0 L 0 0 0 40" fill="none" stroke="#8A7040" stroke-width="0.4" opacity="0.35"/></pattern>'
    '<pattern id="bp-grid-fine" width="8" height="8" patternUnits="userSpaceOnUse"><path d="M 8 0 L 0 0 0 8" fill="none" stroke="#8A7040" stroke-width="0.3" opacity="0.18"/></pattern>'
    '<marker id="arr" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 9 L5 0 L10 9" fill="none" stroke="#8A7040" stroke-width="1.2"/></marker>'
    '</defs>')
add(f'<rect width="{W}" height="{H}" fill="url(#bp-grid-fine)"/>')
add(f'<rect width="{W}" height="{H}" fill="url(#bp-grid)"/>')

# sheet header
text(40, 36, "MINEZCASH  /  FIELD GUIDE", 12, GD, "start", 600)
text(40, 58, "SHEET  01  OF  01", 11)
text(1960, 36, "REV B", 11, GD, "end")

# board outline
BX, BY, BW, BH = 90, 170, 1820, 370
rect(BX, BY, BW, BH, G, 2, "rgba(196,163,90,0.03)", 6)
rect(BX + 10, BY + 10, BW - 20, BH - 20, GD, 0.6, rx=3)
for (x, y) in [(BX + 24, BY + 24), (BX + BW - 24, BY + 24), (BX + 24, BY + BH - 24),
               (BX + BW - 24, BY + BH - 24), (640, BY + 24), (640, BY + BH - 24),
               (1840, BY + 24), (1840, BY + BH - 24)]:
    circle(x, y, 6); circle(x, y, 2.2, G, .8, G)

# --- DC power input (left edge) + bus bars ---
for (y, sym) in [(250, "+"), (320, "−")]:
    circle(152, y, 22, G, 1.8); circle(152, y, 11, GB, 1.1)
    text(152, y + 4, sym, 14, GB, "middle", 700)
rect(214, 196, 10, 316, G, 1.2, "rgba(232,201,122,0.12)")   # bus bar +
rect(232, 196, 10, 316, G, 1.2, "rgba(196,163,90,0.08)")    # bus bar -
line(174, 250, 214, 250, GB, 2.2); line(174, 320, 232, 320, G, 2.2)
for y0 in (232, 392):
    line(224, y0, 262, y0, GB, 1.4); line(242, y0 + 18, 262, y0 + 18, G, 1.4)

# --- signal connector + test points (left edge, lower) ---
rect(112, 392, 74, 92, G, 1.3, "rgba(196,163,90,0.05)", 2)
for r in range(8):
    for c in range(2):
        circle(130 + c * 38, 404 + r * 10.5, 2.3, GB, .9)
for i in range(4):
    circle(128 + i * 16, 508, 4, G, 1); circle(128 + i * 16, 508, 1.3, GB, .8, GB)

# --- two power groups (power stage): PMIC + MOSFET row + inductors + caps ---
def power_group(y0, n):
    rect(262, y0, 358, 150, GD, 1, "rgba(196,163,90,0.02)", 3, "6 4")
    text(272, y0 + 16, f"POWER GROUP {n}", 11, GD, "start", 600)
    # PMIC
    rect(276, y0 + 34, 46, 46, G, 1.3, "rgba(196,163,90,0.07)", 2)
    line(276, y0 + 42, 322, y0 + 42, GD, .6); line(276, y0 + 72, 322, y0 + 72, GD, .6)
    circle(284, y0 + 46, 2, GB, .8, GB)
    # regulator temp sensor beside PMIC
    rect(330, y0 + 34, 12, 12, GB, 1, "none", 1); circle(336, y0 + 40, 2, GB, .8, GB)
    # MOSFET row
    for i in range(6):
        rect(352 + i * 24, y0 + 54, 16, 26, G, 1.1, "rgba(196,163,90,0.06)", 1)
        line(352 + i * 24, y0 + 62, 368 + i * 24, y0 + 62, GD, .6)
    # inductors
    for i in range(2):
        rect(500 + i * 60, y0 + 30, 50, 34, G, 1.2, "rgba(232,201,122,0.06)", 5)
        path = f"M{508+i*60} {y0+47} q6 -10 11 0 t11 0 t11 0"
        add(f'<path d="{path}" fill="none" stroke="{GB}" stroke-width="1"/>')
    # electrolytic cap bank
    for i in range(8):
        cx = 292 + i * 40
        circle(cx, y0 + 118, 14, G, 1.3); circle(cx, y0 + 118, 8, GD, .7)
        line(cx - 5, y0 + 118, cx + 5, y0 + 118, GB, 1)
    # small ceramic caps
    for i in range(10):
        rect(296 + i * 28, y0 + 92, 10, 5, GD, .9)
power_group(196, 1)
power_group(362, 2)

# --- 6 ASIC sites, 3 columns x 2 rows (exhaust row on top) ---
COLX = [660, 1060, 1460]; ROWY = [200, 360]; FW, FH = 340, 150
# ASIC index -> (col,row) : 0 (0,0) 1 (0,1) 2 (1,1) 3 (1,0) 4 (2,0) 5 (2,1)
SITES = {0: (0, 0), 1: (0, 1), 2: (1, 1), 3: (1, 0), 4: (2, 0), 5: (2, 1)}
def center(i):
    c, r = SITES[i]; return COLX[c] + FW / 2, ROWY[r] + FH / 2
# serial chain route, drawn first (under the dies)
pts = " ".join(f"{center(i)[0]},{center(i)[1]}" for i in range(6))
add(f'<polyline points="{pts}" fill="none" stroke="{GD}" stroke-width="1.2" stroke-dasharray="3 5"/>')
for i, (c, r) in SITES.items():
    fx, fy = COLX[c], ROWY[r]; cx, cy = fx + FW / 2, fy + FH / 2
    # heatsink footprint with fins (aluminium stack), spring screws at corners
    rect(fx, fy, FW, FH, GD, 1.1, "rgba(196,163,90,0.025)", 4, "7 4")
    for k in range(1, 28):
        x = fx + 14 + k * ((FW - 28) / 28)
        line(x, fy + 12, x, fy + FH - 12, GD, .5, op=.45)
    for (sx, sy) in [(fx + 8, fy + 8), (fx + FW - 8, fy + 8), (fx + 8, fy + FH - 8), (fx + FW - 8, fy + FH - 8)]:
        circle(sx, sy, 4.5, G, 1); line(sx - 2.6, sy, sx + 2.6, sy, GB, .8)
    # die package (BM1746AA)
    rect(cx - 52, cy - 52, 104, 104, G, 1.6, BG, 3)
    rect(cx - 44, cy - 44, 88, 88, GD, .7, "rgba(196,163,90,0.06)", 2)
    for k in range(9):
        line(cx - 36 + k * 9, cy - 36, cx - 36 + k * 9, cy + 36, GB if k % 2 == 0 else G, .9, op=.8)
    add(f'<path d="M{cx-48} {cy-38} V{cy-48} H{cx-38}" fill="none" stroke="{GB}" stroke-width="1"/>')
    text(cx, cy + 68, f"ASIC {i}", 12, GD, "middle", 600)
    # temperature sensor beside the ASIC (board + on-die reading)
    sxs, sys_ = cx + 70, cy - 38
    rect(sxs - 7, sys_ - 7, 14, 14, GB, 1.1, BG, 1); circle(sxs, sys_, 2.4, GB, .8, GB)
    # copper heat-pipe hint on heatsink
    add(f'<path d="M{fx+30} {fy+FH-20} H{fx+FW-30}" stroke="{GD}" stroke-width=".8" stroke-dasharray="2 4"/>')

# board marking silkscreen + row labels + airflow
text(660, 531, "BEZ36501_3x2_HashBoard_V2.0", 12, GD, "start", 600)
text(1905, 215, "EXHAUST", 9, GD, "end", 600)
text(1905, 513, "INTAKE", 9, GD, "end", 600)
line(1868, 490, 1868, 248, GD, 1.2, "4 4"); 
add(f'<path d="M1868 248 l-5 10 M1868 248 l5 10" stroke="{GD}" stroke-width="1.2" fill="none"/>')
text(1850, 372, "AIRFLOW", 9, GD, "middle", 600, 'transform="rotate(-90 1850 372)"')

# --- callouts ---
callout("EQUIHASH ASIC", 960, 112, 1268, 252, "start", "BM1746AA · 6 PER BOARD")
callout("HEATSINK", 1420, 112, 1792, 204, "start", "ONE PER ASIC")
callout("TEMP SENSOR", 1660, 150, 1700, 237, "start", "BESIDE EACH ASIC")
callout("POWER INPUT", 112, 112, 152, 228, "start", "DC · +  /  −")
callout("VOLTAGE DOMAIN", 312, 112, 440, 200, "start", "POWER GROUP · 3 ASICs")
callout("PMIC + MOSFETS", 540, 140, 460, 262, "start")
callout("REGULATOR TEMP", 330, 585, 336, 402, "start")
callout("SIGNAL CONNECTOR", 112, 585, 148, 488, "start", "+ TEST POINTS")
callout("BULK CAPACITORS", 640, 585, 530, 478, "start")
callout("SERIAL CHAIN", 910, 585, 1030, 435, "start", "ASIC 0 → 5")

# title block (bottom right)
rect(1500, 566, 460, 128, G, 1.4, "rgba(196,163,90,0.04)")
line(1500, 604, 1960, 604, G, .8); line(1500, 644, 1960, 644, G, .8)
text(1514, 592, "ILLUSTRATION", 11, GB, "start", 600)
text(1514, 630, "ANTMINER Z15 PRO HASHBOARD", 13, G, "start", 600)
text(1514, 656, "BEZ36501  ·  6 × BM1746AA  ·  2 POWER GROUPS × 3 ASICs", 10.5, GD)
text(1514, 676, "SIMPLIFIED PLACEMENT · NOT TO SCALE · NOT AFFILIATED WITH BITMAIN", 9.5, GD)

add('</svg>')
OUT.write_text("\n".join(o) + "\n", encoding="utf-8")
print("wrote", OUT, OUT.stat().st_size, "bytes")
