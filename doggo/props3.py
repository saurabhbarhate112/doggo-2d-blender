"""Detailed hero props (detail standard: base colour + shadow shape + highlight + texture marks), v2 pilot rework.
Re-exported by props2.  Origins noted per prop."""
import math
import random
from .core import *
from .hosts import blob, tube

INK = "#111111"
WHITE = "#ffffff"


def G(parent, x, y, s=1.0, rot=0, name=None):
    return group(parent, x, y, rot=rot, s=s, name=name)


def _mirror(pts, sd):
    return [(sd * p[0], p[1]) + tuple(p[2:]) for p in pts]


# ------------------------------------------------------------------ moth  (wingspan ~360 at s=1, origin = body centre)
def moth(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot, name="moth")
    frames = []
    for up in (True, False):
        w = group(g)
        for sd in (-1, 1):
            if up:
                fore = [(8, -14), (60, -96), (150, -124), (186, -70), (150, -20), (60, 6)]
                hind = [(8, 4), (90, 20), (126, 70), (90, 110), (30, 70)]
                spot = (112, -64)
            else:
                fore = [(8, -6), (100, -40), (182, -10), (170, 50), (100, 50), (40, 26)]
                hind = [(8, 10), (70, 50), (90, 104), (50, 120), (18, 70)]
                spot = (120, 6)
            shape(smooth(_mirror(hind, sd)), "#c4ac80", INK, 6, w)
            shape(smooth(_mirror([(p[0] * 0.7 + 6, p[1] * 0.7 + 10) for p in hind], sd)), "#d6c19a", None, 0, w)
            shape(smooth(_mirror(fore, sd)), "#d9c7a0", INK, 6, w)
            shape(smooth(_mirror([(p[0] * 0.78 + 8, p[1] * 0.78) for p in fore], sd)), "#c2a978", None, 0, w)
            shape(smooth(_mirror([(p[0] * 0.5 + 10, p[1] * 0.5) for p in fore], sd)), "#e8dbbd", None, 0, w)
            shape(circle(sd * spot[0], spot[1], 22), "#6b5232", None, 0, w)
            shape(circle(sd * spot[0], spot[1], 12), "#f1e6cc", None, 0, w)
            for k in range(4):
                px_ = fore[2][0] + (fore[3][0] - fore[2][0]) * k / 4
                py_ = fore[2][1] + (fore[3][1] - fore[2][1]) * k / 4
                shape(circle(sd * px_, py_ + 8, 5), "#8a7350", None, 0, w)
        frames.append(w)
    shape(ellipse(0, 40, 22, 56), "#8c7b5c", INK, 6, g)
    for k in range(3):
        stroke(smooth([(-18, 30 + k * 20), (0, 36 + k * 20), (18, 30 + k * 20)], closed=False), "#a8956f", 5, g)
    shape(circle(0, -14, 30), "#b8a47c", INK, 6, g)
    for k in range(8):
        a = math.radians(k * 45)
        shape(circle(math.cos(a) * 24, -14 + math.sin(a) * 24, 9), "#c9b58c", None, 0, g)
    shape(circle(0, -44, 22), "#8c7b5c", INK, 5, g)
    for sd in (-1, 1):
        shape(circle(sd * 12, -48, 9), INK, None, 0, g)
        shape(circle(sd * 12 - 3, -51, 3), WHITE, None, 0, g)
        stroke(smooth([(sd * 8, -62), (sd * 26, -96), (sd * 50, -112)], closed=False), INK, 4, g)
        for k in range(5):
            bx, by = sd * (14 + k * 8), -72 - k * 9
            stroke(line((bx, by), (bx + sd * 10, by - 4)), INK, 3, g)
    return g, frames


# ------------------------------------------------------------------ bat  (wingspan ~420)
def bat(parent=None, x=0, y=0, s=1.0):
    g = G(parent, x, y, s, name="bat")
    frames = []
    for up in (True, False):
        w = group(g)
        for sd in (-1, 1):
            if up:
                arm = [(sd * 30, -10), (sd * 110, -110), (sd * 200, -90)]
                tips = [(sd * 200, -90), (sd * 190, -30), (sd * 150, -60), (sd * 130, 0), (sd * 96, -36), (sd * 60, 20)]
            else:
                arm = [(sd * 30, 0), (sd * 120, 30), (sd * 210, 70)]
                tips = [(sd * 210, 70), (sd * 160, 110), (sd * 140, 70), (sd * 100, 116), (sd * 80, 66), (sd * 40, 60)]
            mem = [arm[0], arm[1], arm[2]] + tips[1:]
            shape(poly(mem), "#4b3a63", INK, 7, w)
            shape(poly([arm[0], arm[1], tips[2], tips[4]]), "#5e4a7c", None, 0, w)
            stroke(smooth(arm, closed=False), "#2e2340", 8, w)
            for tp in (tips[2], tips[4]):
                stroke(line(arm[1], tp), "#2e2340", 5, w)
        frames.append(w)
    shape(ellipse(0, 10, 46, 56), "#5c4878", INK, 7, g)
    shape(ellipse(0, 24, 28, 34), "#7d68a0", None, 0, g)
    for k in range(6):
        a = math.radians(200 + k * 28)
        stroke(line((math.cos(a) * 40, 10 + math.sin(a) * 50), (math.cos(a) * 52, 10 + math.sin(a) * 62)), "#5c4878", 7, g)
    for sd in (-1, 1):
        shape(poly([(sd * 14, -36), (sd * 40, -96), (sd * 50, -30)]), "#5c4878", INK, 6, g)
        shape(poly([(sd * 22, -40), (sd * 38, -78), (sd * 42, -38)]), "#ff9fb8", None, 0, g)
        shape(circle(sd * 18, -4, 15), "#ffe066", INK, 4, g)
        shape(circle(sd * 18, -4, 6), INK, None, 0, g)
        shape(circle(sd * 15, -8, 3), WHITE, None, 0, g)
        stroke(line((sd * 36, -26), (sd * 6, -16)), INK, 6, g)
    shape(ellipse(0, 16, 8, 6), "#2e2340", None, 0, g)
    for sd in (-1, 1):
        shape(poly([(sd * 4, 30), (sd * 10, 46), (sd * 15, 30)]), WHITE, INK, 3, g)
    return g, frames


# ------------------------------------------------------------------ rock niche in a cave wall
def rock_niche(parent=None, x=0, y=0, s=1.0):
    g = G(parent, x, y, s)
    for k, (dx, dy, r, c) in enumerate(((-110, -60, 70, "#8b6a4e"), (100, -80, 64, "#94735a"), (-120, 70, 66, "#7d5d44"),
                                        (110, 80, 70, "#86664b"), (0, -120, 60, "#9b7a5e"), (0, 120, 58, "#7a5a40"))):
        shape(blob(dx, dy, r, seed=k + 3, n=7, jit=0.15), c, INK, 7, g)
        shape(blob(dx - r * 0.25, dy - r * 0.3, r * 0.4, seed=k + 9, n=6, jit=0.1), mix(c, WHITE, 0.25), None, 0, g)
    shape(blob(0, 4, 112, seed=6, n=10, jit=0.1), "#2a1d14", INK, 9, g)
    shape(ellipse(10, 24, 80, 70), "#140d09", None, 0, g)
    shape(smooth([(-96, -30), (-60, -86), (0, -100), (60, -86), (96, -30), (60, -66), (0, -78), (-60, -66)]), "#4a3424", None, 0, g)
    for (a, b) in (((-70, -40), (-20, -20)), ((-70, -40), (-60, 20)), ((-20, -20), (-60, 20))):
        stroke(line(a, b), "#d9d0c4", 2.5, g, alpha=0.7)
    return g


# ------------------------------------------------------------------ "vine" that is a snake
def hanging_snake(parent=None, x=0, top=0, length=420, s=1.0):
    g = G(parent, x, top, s, name="hsnake")
    pts = [(0, -60), (-16, length * 0.25), (14, length * 0.55), (-6, length * 0.8), (0, length)]
    tube(pts, "#4f9a3a", 40, g, lw=7)
    stroke(smooth([(9, -40), (-6, length * 0.25), (24, length * 0.55), (4, length * 0.8), (8, length - 10)], closed=False),
           "#3a7a2a", 12, g)
    stroke(smooth([(-8, -40), (-24, length * 0.25), (6, length * 0.55), (-14, length * 0.8), (-6, length - 10)], closed=False),
           "#8fcf66", 6, g)
    for k in range(8):
        u = (k + 0.5) / 8
        yy = length * u
        xx = -16 * math.sin(u * math.pi * 2.2)
        shape(poly([(xx - 9, yy), (xx, yy - 12), (xx + 9, yy), (xx, yy + 12)]), "#2f6a24", None, 0, g)
    for (yy, sd) in ((length * 0.18, -1), (length * 0.46, 1), (length * 0.72, -1)):
        lf = G(g, sd * 20, yy, 1, sd * 40)
        shape(smooth([(0, 0), (sd * 30, -20), (sd * 60, 0), (sd * 30, 16)]), "#6cc04a", INK, 4, lf)
    shape(poly([(-12, length - 6), (12, length - 6), (0, length + 46)]), "#4f9a3a", INK, 6, g)
    head = G(g, 0, -80)
    shape(smooth([(-70, -10), (-50, -52), (0, -66), (50, -52), (70, -10), (52, 30), (0, 44), (-52, 30)]), "#5fae3c", INK, 8, head)
    shape(smooth([(-40, -36), (0, -50), (40, -36), (0, -24)]), "#3f8a2a", None, 0, head)
    shape(smooth([(-46, 14), (0, 30), (46, 14), (0, 40)]), "#d8f0a8", None, 0, head)
    for sd in (-1, 1):
        shape(circle(sd * 30, -14, 17), "#ffe066", INK, 5, head)
        shape(ellipse(sd * 30, -14, 4, 13), INK, None, 0, head)
        shape(circle(sd * 26, -20, 4), WHITE, None, 0, head)
        stroke(line((sd * 52, -38), (sd * 14, -26)), INK, 8, head)
        shape(circle(sd * 10, 22, 3), INK, None, 0, head)
    stroke(smooth([(0, 40), (2, 78), (-12, 96)], closed=False), "#e8302a", 6, head)
    stroke(line((2, 78), (16, 96)), "#e8302a", 6, head)
    return g, head


# ------------------------------------------------------------------ door in a frame, standing in the snow
def lone_door(parent=None, x=0, y=0, s=1.0):
    """returns (group, panel); the panel pivots at its bottom-right corner (rot +90 = falls flat to the right)"""
    g = G(parent, x, y, s, name="door")
    WOOD, WOOD_D, WOOD_L = "#a86a35", "#8a5528", "#c4844a"
    for sd in (-1, 1):
        shape(rect(sd * 140 - 22, -560, 44, 560), "#7a4a22", INK, 9, g)
        stroke(line((sd * 140 - 6, -540), (sd * 140 - 10, -20)), "#5e3818", 4, g)
    shape(rect(-170, -600, 340, 50), "#7a4a22", INK, 9, g)
    shape(smooth([(-180, -600), (-120, -632), (0, -640), (120, -632), (180, -600), (0, -606)]), WHITE, INK, 6, g)
    shape(rect(-118, -550, 236, 550), "#1f1612", None, 0, g)
    panel = G(g, 118, 0)
    shape(rect(-236, -550, 236, 550), WOOD, INK, 9, panel)
    for k in range(1, 5):
        xx = -236 + k * 47
        stroke(line((xx, -546), (xx, -4)), WOOD_D, 5, panel)
    for k in range(5):
        xx = -236 + k * 47 + 10
        stroke(smooth([(xx, -480), (xx + 8, -400), (xx + 2, -320)], closed=False), WOOD_L, 4, panel)
        stroke(smooth([(xx + 14, -200), (xx + 6, -120), (xx + 14, -60)], closed=False), WOOD_L, 4, panel)
    for yy in (-470, -110):
        shape(rrect(-236, yy - 18, 150, 36, 8), "#3a3a44", INK, 5, panel)
        for k in range(3):
            shape(circle(-216 + k * 50, yy, 6), "#8a8a96", None, 0, panel)
    shape(circle(-40, -270, 26), None, "#3a3a44", 9, panel)
    shape(circle(-40, -296, 9), "#3a3a44", INK, 3, panel)
    shape(smooth([(-240, -552), (-120, -580), (4, -552), (-120, -560)]), WHITE, INK, 5, panel)
    return g, panel


# ------------------------------------------------------------------ squirrel (origin = feet; ~330 tall at s=1, faces right)
def squirrel(parent=None, x=0, y=0, s=1.0, mood="angry", flip=False):
    g = G(parent, x, y, (-s if flip else s, s), name="squirrel")
    C, C2, C3 = "#c2702f", "#e39a52", "#f4cf9a"
    tail = [(-30, -40), (-110, -60), (-170, -140), (-160, -250), (-100, -320), (-40, -300), (-60, -250), (-100, -230),
            (-110, -170), (-80, -110), (-30, -90)]
    shape(smooth(tail), C, INK, 8, g)
    shape(smooth([(-60, -70), (-130, -110), (-140, -200), (-110, -270), (-80, -280), (-110, -220), (-120, -160), (-80, -100)]),
          C2, None, 0, g)
    for k in range(9):
        a = math.radians(150 + k * 20)
        px_, py_ = -110 + math.cos(a) * 90, -190 + math.sin(a) * 120
        shape(poly([(px_, py_), (px_ + math.cos(a) * 26, py_ + math.sin(a) * 26), (px_ + math.cos(a + 0.4) * 10,
                                                                                 py_ + math.sin(a + 0.4) * 10)]), C, None, 0, g)
    shape(smooth([(-40, 0), (-50, -80), (-20, -140), (40, -150), (70, -90), (60, 0)]), C, INK, 8, g)
    shape(smooth([(0, -10), (-6, -80), (20, -120), (48, -90), (44, -10)]), C3, None, 0, g)
    shape(circle(36, -190, 62), C, INK, 8, g)
    shape(ellipse(70, -168, 40, 30), C3, INK, 5, g)
    shape(poly([(4, -236), (14, -296), (44, -244)]), C, INK, 6, g)
    shape(poly([(14, -246), (18, -282), (36, -248)]), "#ff9fb8", None, 0, g)
    shape(circle(48, -204, 20), WHITE, INK, 5, g)
    shape(circle(54, -202, 9), INK, None, 0, g)
    shape(circle(50, -208, 4), WHITE, None, 0, g)
    shape(ellipse(106, -176, 11, 8), "#3b2416", None, 0, g)
    for k in (-1, 1):
        stroke(line((92, -168 + k * 6), (130, -170 + k * 16)), "#3b2416", 3, g)
    if mood == "angry":
        stroke(line((24, -236), (66, -222)), INK, 8, g)
        shape(rrect(80, -152, 24, 22, 4), WHITE, INK, 4, g)
        stroke(line((92, -152), (92, -130)), INK, 3, g)
    for (px_, py_) in ((60, -100), (30, -96)):
        shape(ellipse(px_, py_, 16, 12), "#9a5422", INK, 5, g)
    for sd in (-30, 30):
        shape(ellipse(sd + 6, 0, 30, 12), "#9a5422", INK, 6, g)
    return g


# ------------------------------------------------------------------ ice block
def ice_block(parent=None, x=0, y=0, w=320, h=560, s=1.0):
    g = G(parent, x, y, s, name="ice")
    shape(rrect(-w / 2, -h, w, h, 26), "#a9e2ff", INK, 10, g, alpha=0.5)
    shape(poly([(-w / 2 + 14, -h + 30), (-w / 2 + 60, -h + 14), (-w * 0.05, -h * 0.55), (-w / 2 + 14, -h * 0.4)]), WHITE, None, 0,
          g, alpha=0.35)
    shape(poly([(w / 2 - 14, -h * 0.5), (w / 2 - 14, -30), (w * 0.1, -14), (w * 0.2, -h * 0.25)]), "#6cc8f5", None, 0, g, alpha=0.3)
    for (a, b) in (((w * 0.18, -h * 0.82), (w * 0.34, -h * 0.62)), ((-w * 0.32, -h * 0.25), (-w * 0.1, -h * 0.12)),
                   ((w * 0.24, -h * 0.3), (w * 0.36, -h * 0.22))):
        stroke(line(a, b), WHITE, 8, g, alpha=0.9)
    rnd = random.Random(4)
    for k in range(7):
        shape(circle(rnd.uniform(-w * 0.4, w * 0.4), rnd.uniform(-h * 0.9, -h * 0.1), rnd.uniform(4, 9)), WHITE, None, 0, g,
              alpha=0.7)
    shape(smooth([(-w / 2 - 10, -h + 12), (-w / 4, -h - 28), (w / 4, -h - 22), (w / 2 + 10, -h + 12), (0, -h + 2)]), WHITE, INK, 6,
          g)
    for k in range(5):
        xx = -w / 2 + 30 + k * (w - 60) / 4
        shape(poly([(xx - 10, -h + 6), (xx + 10, -h + 6), (xx, -h + 40 + (k % 2) * 18)]), "#d8f3ff", INK, 3, g)
    return g


# ------------------------------------------------------------------ wiping menu items (hero size, origin = centre)
def leaf2(parent=None, x=0, y=0, s=1.0, rot=0, base="#5fb444", light="#7fd35c", vein="#3f8a2a", stem="#7a5a2a"):
    g = G(parent, x, y, s, rot)
    outline = [(0, -170), (40, -140), (70, -90), (86, -30), (80, 30), (56, 90), (20, 140), (0, 160), (-20, 140), (-56, 90),
               (-80, 30), (-86, -30), (-70, -90), (-40, -140)]
    shape(smooth(outline), base, INK, 8, g)
    shape(smooth([(0, -160), (-36, -136), (-64, -88), (-78, -30), (-72, 30), (-50, 88), (-18, 136), (0, 150)]), light, None, 0, g)
    stroke(line((0, -150), (0, 200)), "#d9f2b0", 7, g)
    stroke(line((0, 160), (0, 210)), stem, 10, g)
    for k in range(6):
        yy = -110 + k * 42
        for sd in (-1, 1):
            stroke(smooth([(0, yy + 20), (sd * 34, yy), (sd * 60, yy - 8)], closed=False), vein, 5, g)
    stroke(smooth([(-46, -110), (-60, -60), (-62, 0)], closed=False), WHITE, 8, g, alpha=0.5)
    return g


def grass2(parent=None, x=0, y=0, s=1.0):
    g = G(parent, x, y, s)
    rnd = random.Random(7)
    cols = ["#4f9a2f", "#6cbd45", "#8fd35a"]
    for k in range(16):
        bx = rnd.uniform(-70, 70)
        h = rnd.uniform(140, 240)
        lean = rnd.uniform(-60, 60)
        shape(smooth([(bx - 10, 60, "k"), (bx + lean * 0.5, 60 - h * 0.5), (bx + lean, 60 - h, "k"), (bx + lean * 0.45, 60 - h * 0.45),
                      (bx + 10, 60, "k")]), cols[k % 3], INK, 4, g)
    shape(smooth([(-90, 60), (-60, 40), (0, 34), (60, 40), (90, 60), (60, 80), (-60, 80)]), "#7a5a3a", INK, 6, g)
    for k in range(5):
        shape(circle(rnd.uniform(-70, 70), rnd.uniform(50, 72), 5), "#5c4228", None, 0, g)
    return g


def moss2(parent=None, x=0, y=0, s=1.0):
    g = G(parent, x, y, s)
    rnd = random.Random(3)
    shape(blob(0, 10, 130, seed=2, n=12, jit=0.12), "#3f8a3a", INK, 8, g)
    for k in range(16):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(0, 95)
        shape(blob(math.cos(a) * r, 10 + math.sin(a) * r * 0.8, rnd.uniform(18, 34), seed=k, n=6, jit=0.2),
              rnd.choice(["#5bab4c", "#6fc25a", "#4a9a40"]), None, 0, g)
    for k in range(7):
        xx = rnd.uniform(-80, 80)
        yy = rnd.uniform(-60, 0)
        stroke(smooth([(xx, yy), (xx + 4, yy - 40), (xx - 2, yy - 66)], closed=False), "#b5843a", 4, g)
        shape(ellipse(xx - 2, yy - 70, 6, 9), "#d89a3a", INK, 3, g)
    for k in range(4):
        shape(circle(rnd.uniform(-80, 80), rnd.uniform(-20, 60), 7), "#c9f2ff", INK, 2, g)
    return g


def pebble2(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot)
    shape(ellipse(0, 0, 130, 90), Grad([(0, "#c9ced8"), (1, "#8a93a6")], (-60, -60), (60, 80)), INK, 9, g)
    shape(smooth([(-110, 30), (-40, 76), (60, 70), (118, 20), (60, 56), (-40, 60)]), "#7a8296", None, 0, g)
    shape(ellipse(-40, -38, 52, 22, rot=-12), WHITE, None, 0, g, alpha=0.55)
    rnd = random.Random(5)
    for k in range(12):
        shape(circle(rnd.uniform(-90, 90), rnd.uniform(-50, 50), rnd.uniform(2, 4)), "#6b7286", None, 0, g)
    return g


# ------------------------------------------------------------------ the wall hole Grug smashes
def wall_hole(parent=None, x=0, y=0, s=1.0, seed=3):
    rnd = random.Random(seed)
    g = G(parent, x, y, s, name="hole")
    pts = []
    n = 18
    for k in range(n):
        a = 2 * math.pi * k / n
        r = rnd.uniform(250, 300) if k % 2 == 0 else rnd.uniform(205, 235)
        pts.append((math.cos(a) * r * 0.82, math.sin(a) * r, "k"))
    shape(smooth(pts), "#5a4636", INK, 12, g)
    shape(smooth([(p[0] * 0.86, p[1] * 0.86 + 10, "k") for p in pts]), Grad([(0, "#3a2b20"), (1, "#1a120c")], (0, -200), (0, 200)),
          None, 0, g)
    shape(blob(-60, 120, 90, seed=4, n=8, jit=0.15), "#6b5642", None, 0, g)
    shape(blob(80, 150, 70, seed=5, n=8, jit=0.15), "#7a6450", None, 0, g)
    for k in range(10):
        a = 2 * math.pi * (k + 0.5) / 10
        r = 262
        cx, cy = math.cos(a) * r * 0.82, math.sin(a) * r
        sh = G(g, cx, cy, 1, math.degrees(a))
        shape(poly([(-22, -20), (24, -16), (18, 22), (-26, 18)]), "#cdeee6", INK, 5, sh)
    for k in range(5):
        a = rnd.uniform(0, 2 * math.pi)
        r0 = 290
        stroke(smooth([(math.cos(a) * r0 * 0.82, math.sin(a) * r0), (math.cos(a + 0.06) * (r0 + 40) * 0.82,
                                                                      math.sin(a + 0.06) * (r0 + 40))], closed=False), INK, 5, g)
    return g


# ------------------------------------------------------------------ dig site (pit floor y=900 between x 640..1280)
def dig_site(parent=None):
    g = G(parent, 0, 0, name="dig")
    shape(rect(-600, -600, 3120, 1100), Grad([(0, "#86c3ee"), (1, "#e6f4fb")], (0, -200), (0, 500)), None, 0, g)
    shape(smooth([(-600, 470), (0, 400), (500, 440), (1100, 380), (1700, 430), (2600, 400), (2600, 600), (-600, 600)]), "#e6f0f8",
          "#a7bdd2", 5, g)
    from .sets2 import pine2
    rnd = random.Random(5)
    for k in range(9):
        x = rnd.uniform(-200, 2200)
        if 500 < x < 1400:
            continue
        pine2(g, x, rnd.uniform(470, 500), rnd.uniform(0.4, 0.6), col="#78a3a6", ink="#7f9db3", lw=4)
    layers = [(500, "#f7fbff", "#dbe8f3"), (556, "#9a6b43", "#a87a50"), (680, "#87593a", "#94664a"), (800, "#734a30", "#80563a"),
              (930, "#5f3c27", "#6c4730")]
    for i, (yy, c, c2) in enumerate(layers):
        shape(smooth([(-600, yy), (300, yy + (i % 2) * 14 - 7), (1000, yy - 10), (1800, yy + 8), (2600, yy - 4), (2600, 1800),
                      (-600, 1800)]), c, INK if i < 2 else None, 8, g)
        for k in range(30):
            shape(blob(rnd.uniform(-500, 2500), yy + rnd.uniform(18, 110), rnd.uniform(6, 16), seed=k + i * 40, n=6, jit=0.2), c2,
                  None, 0, g)
    for k in range(8):
        x0 = rnd.uniform(-400, 2400)
        stroke(smooth([(x0, 560), (x0 + 10, 600), (x0 - 6, 640), (x0 + 8, 690)], closed=False), "#5a3a22", 5, g)
    shape(smooth([(620, 520, "k"), (1300, 520, "k"), (1280, 900, "k"), (640, 900, "k")]), Grad([(0, "#5a3a26"), (1, "#3e281a")],
                                                                                              (0, 520), (0, 900)), INK, 9, g)
    for yy in (620, 740, 850):
        stroke(line((650, yy), (1270, yy + 6)), "#4a3020", 5, g)
    shape(rect(640, 900, 640, 30), "#6b4a33", None, 0, g)
    # ladder
    for sd in (0, 70):
        stroke(line((1180 + sd, 900), (1220 + sd, 470)), "#a86a35", 14, g)
    for k in range(6):
        y_ = 860 - k * 70
        stroke(line((1184 + k * 3.5, y_), (1254 + k * 3.5, y_)), "#a86a35", 10, g)
    # spoil heap + shovel + bucket
    shape(smooth([(1360, 520), (1480, 420), (1620, 400), (1760, 470), (1840, 520)]), "#9a6b43", INK, 8, g)
    stroke(line((1560, 260), (1600, 470)), "#a86a35", 14, g)
    shape(smooth([(1570, 440, "k"), (1640, 430, "k"), (1650, 520), (1610, 556), (1580, 520)]), "#aab2bd", INK, 6, g)
    shape(smooth([(240, 520, "k"), (360, 520, "k"), (344, 420, "k"), (256, 420, "k")]), "#e8302a", INK, 7, g)
    stroke(smooth([(250, 420), (300, 370), (350, 420)], closed=False), INK, 5, g)
    # finds in the strata
    from .hosts import bone
    bone(g, (300, 760), (440, 790), r=16, w=20, lw=6, color="#efe4c8")
    am = G(g, 1600, 840)
    shape(circle(0, 0, 50), "#d9c49a", INK, 6, am)
    stroke(smooth([(math.cos(a / 4) * a * 1.4, math.sin(a / 4) * a * 1.4) for a in range(2, 34)], closed=False), "#a88a5a", 5, am)
    # string grid + stakes
    for px_ in (560, 1340):
        stroke(line((px_, 470), (px_, 540)), "#7a4721", 10, g)
    stroke(line((560, 482), (1340, 482)), "#ffd23a", 6, g)
    return g


# ------------------------------------------------------------------ news desk
def news_desk(parent=None, x=960, y=1080, s=1.0, title="CAVE NEWS"):
    g = G(parent, x, y, s, name="desk")
    shape(smooth([(-600, 0, "k"), (-560, -320, "k"), (560, -320, "k"), (600, 0, "k")]), "#8f92a2", INK, 12, g)
    for row in range(3):
        yy = -300 + row * 100
        off = 0 if row % 2 == 0 else 90
        for k in range(-7, 7):
            bx = k * 180 + off
            if -570 < bx < 560:
                shape(rrect(bx + 6, yy + 6, 168, 88, 12), "#9a9dad", "#757889", 4, g)
    shape(rect(-600, -350, 1200, 46), "#b9bcc8", INK, 10, g)
    stroke(line((-560, -340), (560, -340)), WHITE, 6, g, alpha=0.6)
    pl = G(g, 0, -170)
    shape(rrect(-280, -66, 560, 132, 20), "#3e2a20", INK, 8, pl)
    text(title, 3, 5, 84, FONT_TITLE, "#2a1a12", parent=pl)
    text(title, 0, 0, 84, FONT_TITLE, "#e8a64a", parent=pl)
    # bone microphone
    mic = G(g, 330, -350)
    stroke(line((0, 0), (0, -110)), "#efe4c8", 16, mic)
    shape(circle(0, -130, 34), "#8a8d99", INK, 6, mic)
    shape(circle(-10, -140, 10), "#b5b8c2", None, 0, mic)
    shape(ellipse(0, 6, 46, 12), "#6b6e7a", INK, 5, mic)
    for k in range(3):
        lf = G(g, -360 + k * 6, -356 - k * 9, 1, -86 + k * 3)
        shape(smooth([(-70, 0), (-30, -26), (40, -20), (76, 0), (40, 20), (-30, 24)]), ["#5fb444", "#6cbd45", "#7fd35c"][k], INK, 5,
              lf)
        stroke(line((-60, 0), (66, 0)), "#3f8a2a", 4, lf)
    return g
