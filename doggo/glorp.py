"""Alien-host props: the Glorpulon audience, the LIVE transmission overlay, the UFO + tractor beam, the big red remote,
the alien maths board, rating stars and a translator-glitch overlay."""
import math
import random
from .core import *

INK = "#111111"
WHITE = "#ffffff"
SKINS = ["#8fdc5a", "#5fd0d8", "#b78cf0", "#ffb35c", "#ff8fb1"]


def _mini_alien(g, x, y, s, col, reaction, rnd):
    a = group(g, x, y, s=s)
    for sd in (-1, 1):
        stroke(smooth([(sd * 30, -150), (sd * 50, -200), (sd * 64, -230)], closed=False), INK, 9, a)
        shape(circle(sd * 64, -232, 13), "#ffe066", INK, 5, a)
    shape(smooth([(-95, 0), (-100, -90), (-60, -165), (0, -180), (60, -165), (100, -90), (95, 0)]), col, INK, 9, a)
    shape(ellipse(-30, -140, 26, 14, rot=-20), mix(col, WHITE, 0.5), None, 0, a)
    ey = -95
    if reaction == "gasp":
        for sd in (-1, 1):
            shape(ellipse(sd * 34, ey, 24, 30), WHITE, INK, 6, a)
            shape(circle(sd * 34, ey, 6), INK, None, 0, a)
        shape(ellipse(0, -35, 14, 20), "#3a1020", INK, 5, a)
        for sd in (-1, 1):
            stroke(line((sd * 50, -150), (sd * 18, -138)), INK, 6, a)
    elif reaction == "laugh":
        for sd in (-1, 1):
            stroke(smooth([(sd * 34 - 18, ey + 4), (sd * 34, ey - 12), (sd * 34 + 18, ey + 4)], closed=False), INK, 8, a)
        shape(path("M-34,-50 L34,-50 A34,34 0 0 1 -34,-50 Z"), "#3a1020", INK, 5, a)
    else:   # cheer
        for sd in (-1, 1):
            shape(ellipse(sd * 32, ey, 18, 24), "#141428", INK, 5, a)
            shape(circle(sd * 32 - 5, ey - 8, 6), WHITE, None, 0, a)
        shape(path("M-30,-50 L30,-50 A30,30 0 0 1 -30,-50 Z"), "#3a1020", INK, 5, a)
        for sd in (-1, 1):
            stroke(smooth([(sd * 90, -40), (sd * 130, -110), (sd * 140, -170)], closed=False), INK, 18, a)
            stroke(smooth([(sd * 90, -40), (sd * 130, -110), (sd * 140, -170)], closed=False), col, 10, a)
    return a


def alien_crowd(parent=None, reaction="gasp", seed=3):
    """the audience on Glorpulon watching the transmission (full frame). returns the group"""
    rnd = random.Random(seed)
    g = group(parent, name="crowd")
    shape(rect(-300, -300, 2520, 1700), Grad([(0, "#2a1450"), (1, "#5a2a8a")], (0, -100), (0, 900)), None, 0, g)
    for k in range(40):
        shape(circle(rnd.uniform(0, 1920), rnd.uniform(0, 500), rnd.uniform(2, 5)), WHITE, None, 0, g, alpha=0.8)
    shape(circle(1600, 160, 110), "#ff9fd8", INK, 8, g)
    shape(ellipse(1600, 160, 190, 24, rot=-12), None, "#ffd6f0", 8, g)
    shape(circle(960, 380, 700), Grad([(0, "#bfe8ff", 0.35), (1, "#bfe8ff", 0.0)], (960, 380), radial=True, r=700), None, 0, g)
    rows = [(760, 0.55, 9), (900, 0.72, 7), (1080, 0.95, 5)]
    for (y, s, n) in rows:
        for i in range(n):
            x = (i + 0.5) * 1920 / n + rnd.uniform(-30, 30)
            _mini_alien(g, x, y + rnd.uniform(-10, 10), s, rnd.choice(SKINS), reaction, rnd)
        shape(rect(-300, y - 10, 2520, 30), "#3a1d66", INK, 6, g)
    return g


def hud(parent=None, label="LIVE FROM EARTH"):
    """transmission overlay: corner brackets + blinking-free REC dot + label"""
    g = group(parent, name="hud")
    for (x, y, sx, sy) in ((60, 60, 1, 1), (1860, 60, -1, 1), (60, 1020, 1, -1), (1860, 1020, -1, -1)):
        stroke(line((x, y + sy * 90), (x, y), (x + sx * 90, y)), WHITE, 16, g)
        stroke(line((x, y + sy * 90), (x, y), (x + sx * 90, y)), "#ff4a6a", 8, g)
    shape(circle(118, 118, 16), "#ff3a3a", WHITE, 5, g)
    text(label, 150, 118, 44, FONT_TITLE, WHITE, INK, 5, g, align="LEFT")
    return g


def ufo(parent=None, x=0, y=0, s=1.0):
    """flying saucer, origin = centre of the hull; returns (group, beam_origin_y)"""
    g = group(parent, x, y, s=s, name="ufo")
    shape(ellipse(0, -60, 140, 110), "#bfe8ff", INK, 10, g, alpha=0.85)
    shape(ellipse(-40, -100, 40, 20, rot=-20), WHITE, None, 0, g, alpha=0.7)
    shape(ellipse(0, 0, 330, 80), Grad([(0, "#d7dbe4"), (1, "#8f96a8")], (0, -60), (0, 80)), INK, 12, g)
    shape(ellipse(0, -14, 300, 40), "#eef1f6", None, 0, g)
    for k in range(7):
        x_ = -240 + k * 80
        shape(circle(x_, 22, 16), ["#ff5a4a", "#ffe066", "#5bd36a"][k % 3], INK, 5, g)
    shape(ellipse(0, 56, 110, 26), "#6b7286", INK, 8, g)
    return g, 70


def beam(parent=None, x=0, top=0, bottom=900, half_top=80, half_bot=260, col="#c8ff8a"):
    g = group(parent, name="beam")
    shape(poly([(x - half_top, top), (x + half_top, top), (x + half_bot, bottom), (x - half_bot, bottom)]),
          Grad([(0, col, 0.75), (1, col, 0.35)], (0, top), (0, bottom)), None, 0, g)
    for k in range(5):
        yy = top + (bottom - top) * (k + 0.5) / 5
        hw = half_top + (half_bot - half_top) * (k + 0.5) / 5
        shape(ellipse(x, yy, hw * 0.9, 12), WHITE, None, 0, g, alpha=0.35)
    shape(ellipse(x, bottom, half_bot, 34), col, None, 0, g, alpha=0.6)
    return g


def remote(parent=None, x=0, y=0, s=1.0, rot=0):
    g = group(parent, x, y, rot=rot, s=s, name="remote")
    shape(rrect(-70, -120, 140, 240, 30), "#3a3f5c", INK, 9, g)
    shape(rrect(-50, -96, 100, 40, 12), "#8fdc5a", INK, 5, g)
    shape(circle(0, 20, 46), "#ff3a3a", INK, 8, g)
    shape(ellipse(-12, 6, 16, 9, rot=-25), "#ff9a9a", None, 0, g)
    stroke(line((-40, -140), (-40, -190)), INK, 8, g)
    shape(circle(-40, -196, 12), "#ffe066", INK, 4, g)
    return g


def alien_board(parent=None, x=960, y=500, s=1.0, seed=5):
    """chalkboard covered in alien maths squiggles ending in '= 135'"""
    rnd = random.Random(seed)
    g = group(parent, x, y, s=s, name="board")
    shape(rrect(-520, -300, 1040, 600, 20), "#a86a35", INK, 10, g)
    shape(rect(-490, -270, 980, 540), "#2f4a3e", None, 0, g)
    for row in range(5):
        x0 = -450
        yy = -210 + row * 95
        while x0 < 380:
            kind = rnd.randint(0, 3)
            if kind == 0:
                shape(circle(x0 + 20, yy, 18), None, WHITE, 6, g)
                stroke(line((x0 + 2, yy + 18), (x0 + 38, yy - 18)), WHITE, 6, g)
            elif kind == 1:
                stroke(smooth([(x0, yy + 10), (x0 + 14, yy - 22), (x0 + 28, yy + 16), (x0 + 42, yy - 14)], closed=False), WHITE, 6, g)
            elif kind == 2:
                stroke(poly([(x0, yy + 18), (x0 + 20, yy - 20), (x0 + 40, yy + 18)]), WHITE, 6, g)
            else:
                stroke(line((x0, yy), (x0 + 36, yy)), WHITE, 6, g)
                shape(circle(x0 + 18, yy - 16, 5), WHITE, None, 0, g)
                shape(circle(x0 + 18, yy + 16, 5), WHITE, None, 0, g)
            x0 += rnd.uniform(56, 80)
    text("= 135", 300, 200, 110, FONT_HAND, "#ffe066", parent=g)
    return g


def star(parent=None, x=0, y=0, r=60, col="#ffd23a"):
    g = group(parent, x, y)
    pts = []
    for k in range(10):
        a = math.radians(-90 + k * 36)
        rr = r if k % 2 == 0 else r * 0.45
        pts.append((math.cos(a) * rr, math.sin(a) * rr))
    shape(poly(pts), col, INK, 7, g)
    shape(poly([(p[0] * 0.5 - r * 0.12, p[1] * 0.5 - r * 0.12) for p in pts[:5]] + [(0, 0)]), "#fff3a6", None, 0, g, alpha=0.6)
    return g


def glitch_bars(parent=None, seed=2, n=7):
    """translator glitch: coloured offset bars + noise stripes (show for a few frames)"""
    rnd = random.Random(seed)
    g = group(parent, name="glitch")
    for k in range(n):
        y = rnd.uniform(0, 1080)
        h = rnd.uniform(14, 60)
        shape(rect(-300, y, 2520, h), rnd.choice(["#ff2a6a", "#2affd0", "#ffffff", "#000000"]), None, 0, g, alpha=rnd.uniform(0.35, 0.7))
    return g


def clipboard2(parent=None, x=0, y=0, s=1.0, rot=0):
    g = group(parent, x, y, rot=rot, s=s)
    shape(rrect(-110, -150, 220, 300, 16), "#a86a35", INK, 8, g)
    shape(rect(-90, -120, 180, 250), WHITE, INK, 5, g)
    shape(rrect(-50, -168, 100, 40, 10), "#aab2bd", INK, 6, g)
    for k in range(5):
        stroke(line((-70, -80 + k * 44), (60 - (k % 2) * 30, -80 + k * 44)), "#7a8aa0", 6, g)
    return g


def bubble(parent=None, x=0, y=0, txt="I'M FINE :)", w=420, h=150, tail=(-1, 1), size=70, fill=WHITE, tcol=INK):
    """speech bubble with a tail pointing toward tail=(dx, dy) (signs); origin = bubble centre"""
    g = group(parent, x, y, name="bubble")
    tx, ty = tail
    base = [(tx * w * 0.12 - 30, h / 2 - 8), (tx * w * 0.12 + 30, h / 2 - 8), (tx * w * 0.3, h / 2 + 70)]
    shape(poly(base), fill, INK, 8, g)
    shape(rrect(-w / 2, -h / 2, w, h, h * 0.45), fill, INK, 9, g)
    shape(poly([(base[0][0] + 6, base[0][1] - 10), (base[1][0] - 6, base[1][1] - 10), (base[2][0], base[2][1] - 14)]), fill, None, 0, g)
    text(txt, 0, 4, size, FONT_TITLE, tcol, parent=g)
    return g


def house(parent=None, x=0, y=0, s=1.0):
    """little house (origin = ground centre); returns group"""
    g = group(parent, x, y, s=s, name="house")
    shape(rect(-190, -300, 380, 300), "#ffd9a0", INK, 10, g)
    shape(rect(-180, -296, 120, 290), "#ffe6bd", None, 0, g)
    shape(poly([(-230, -290), (0, -470), (230, -290)]), "#e8524a", INK, 10, g)
    shape(poly([(-200, -296), (0, -446), (-60, -296)]), "#ff7a6a", None, 0, g)
    shape(rrect(-50, -170, 100, 170, 10), "#8a5528", INK, 8, g)
    shape(circle(30, -84, 8), "#ffd23a", INK, 3, g)
    for sx in (-125, 125):
        shape(rrect(sx - 45, -230, 90, 80, 8), "#9fdcff", INK, 7, g)
        stroke(line((sx, -230), (sx, -150)), INK, 5, g)
    return g


def flames(parent=None, x=0, y=0, s=1.0, seed=1):
    """two flame frames for flicker (returns (group, a, b))"""
    g = group(parent, x, y, s=s)
    out = []
    for k in range(2):
        f = group(g)
        sh = 1 if k == 0 else -1
        shape(smooth([(-120, 0), (-150, -120), (-90, -200), (-70 + sh * 10, -320, "k"), (-20, -200), (20 + sh * 20, -360, "k"), (70, -210),
                      (110 + sh * 8, -300, "k"), (150, -120), (120, 0)]), "#ff6a2a", INK, 9, f)
        shape(smooth([(-70, 0), (-90, -90), (-40, -150), (-20 + sh * 8, -230, "k"), (20, -140), (50 + sh * 10, -220, "k"), (80, -100),
                      (70, 0)]), "#ffc23a", None, 0, f)
        shape(smooth([(-30, 0), (-34, -60), (0 + sh * 6, -120, "k"), (30, -60), (26, 0)]), "#fff3a6", None, 0, f)
        out.append(f)
    return g, out[0], out[1]
